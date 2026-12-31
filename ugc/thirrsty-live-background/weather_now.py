"""Proof of the rule: real NWS conditions + real sun times -> which scene each city gets right now."""
import json,urllib.request,datetime as D,math,re
from zoneinfo import ZoneInfo as Z
C=[("New York",40.71,-74.01,"America/New_York"),("Chicago",41.88,-87.63,"America/Chicago"),("Los Angeles",34.05,-118.24,"America/Los_Angeles"),("San Francisco",37.77,-122.42,"America/Los_Angeles"),("Miami",25.76,-80.19,"America/New_York"),("Philadelphia",39.95,-75.17,"America/New_York"),("Denver",39.74,-104.99,"America/Denver"),("Seattle",47.61,-122.33,"America/Los_Angeles")]
def g(u):return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"weather-background-test","Accept":"application/geo+json"}),timeout=30))
def elev(lat,lon,t):
    d=(t-D.datetime(2000,1,1,12,tzinfo=D.timezone.utc)).total_seconds()/86400
    L=math.radians((280.46+.9856474*d)%360);a=math.radians((357.528+.9856003*d)%360)
    l=L+math.radians(1.915*math.sin(a)+.02*math.sin(2*a));e=math.radians(23.439)
    ra=math.atan2(math.cos(e)*math.sin(l),math.cos(l));dec=math.asin(math.sin(e)*math.sin(l))
    h=math.radians((280.46061837+360.98564736629*d+lon)%360)-ra;p=math.radians(lat)
    return math.degrees(math.asin(math.sin(p)*math.sin(dec)+math.cos(p)*math.cos(dec)*math.cos(h)))
def moon_up(lat,lon,t):
    """Moon above 5 degrees and at least 10% lit (low-precision lunar position, good to about 1 degree)."""
    d=(t-D.datetime(2000,1,1,12,tzinfo=D.timezone.utc)).total_seconds()/86400;R=math.radians
    M=R(134.963+13.064993*d);Fm=R(93.272+13.229350*d);l=R(218.316+13.176396*d)+R(6.289)*math.sin(M);b=R(5.128)*math.sin(Fm);e=R(23.439)
    ra=math.atan2(math.sin(l)*math.cos(e)-math.tan(b)*math.sin(e),math.cos(l));dec=math.asin(math.sin(b)*math.cos(e)+math.cos(b)*math.sin(e)*math.sin(l))
    h=R((280.46061837+360.98564736629*d+lon)%360)-ra;p=R(lat);el=math.degrees(math.asin(math.sin(p)*math.sin(dec)+math.cos(p)*math.cos(dec)*math.cos(h)))
    sun=R((280.46+.9856474*d)%360);return el>5 and (1-math.cos(l-sun))/2>.02
def scene(txt,lat,lon,t):
    now=elev(lat,lon,t);later=elev(lat,lon,t+D.timedelta(minutes=10));pm=later<now;w=txt.lower()
    dark=now<-4;tod="night" if dark else "sunset" if now<6 else "afternoon" if pm and now<18 else "day"
    if "thunder" in w:s="storm" if dark else "rainday"
    elif re.search("snow|flurr|sleet|ice|wintry|blizzard",w):s="snownight" if dark else "snowday"
    elif re.search("rain|shower|drizzle",w):s="rainnight" if dark else "rainday"
    elif re.search("fog|mist|haze|smoke",w):s="cloudynight" if dark else "fog"
    elif re.search("overcast|mostly cloudy|^cloudy",w):s="cloudynight" if dark else "cloudy"
    else:s={"night":"moon" if moon_up(lat,lon,t) else "night","sunset":"sunset","afternoon":"afternoon","day":"sunny"}[tod]
    return tod,s,round(now,1)
if __name__=="__main__":
    t=D.datetime.now(D.timezone.utc);o=[]
    for n,la,lo,z in C:
        p=g(f"https://api.weather.gov/points/{la},{lo}")["properties"];txt=None
        for st in g(p["observationStations"])["features"][:4]:
            q=g(st["id"]+"/observations/latest")["properties"]
            if q["textDescription"]:txt=q["textDescription"];c=q["temperature"]["value"];obs=q["timestamp"];break
        a=scene(txt,la,lo,t);l=t.astimezone(Z(z)).strftime("%-I:%M %p")
        o.append(dict(city=n,time=l,weather=txt,f=None if c is None else round(c*9/5+32),scene=a[1],tod=a[0],observed=obs));print(o[-1])
    json.dump(dict(at=t.isoformat(),cities=o),open("cities_now.json","w"),indent=1)
