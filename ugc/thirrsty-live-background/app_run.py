import http.server,threading,functools,datetime as D,json
from playwright.sync_api import sync_playwright
H=type("H",(http.server.SimpleHTTPRequestHandler,),{"log_message":lambda *a:None});s=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(H,directory="dist"));threading.Thread(target=s.serve_forever,daemon=True).start()
U=lambda *a:D.datetime(*a,tzinfo=D.timezone.utc)
NY=(40.7128,-74.0060);CH=(41.88,-87.63);SF=(37.77,-122.42);LON=(51.5,-0.12)
T=[("NY sunny noon",NY,U(2026,12,28,17),"Clear","sunny"),("SF rain same moment",SF,U(2026,12,28,17),"Light Rain","rainday"),("Chicago snow",CH,U(2026,12,28,17),"Light Snow","snowday"),("NY sunset",NY,U(2026,12,28,21,35),"Clear","sunset"),
 ("NY moon gibbous",NY,U(2026,12,29,4),"Clear","moon"),("NY half moon",NY,U(2027,1,15,1),"Clear","moon"),("NY storm night",NY,U(2026,7,2,3),"Thunderstorm","storm"),("London no weather",LON,U(2026,12,28,11,0),None,"sunny"),
 ("weather service down",NY,U(2026,12,28,17),"DOWN","sunny"),("stale report ignored",NY,U(2026,12,28,17),"STALE","sunny"),("no location",None,U(2026,12,28,17),"Light Rain","sunny"),("reduce motion",NY,U(2026,12,28,17),"Clear","sunny")]
bad=0
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/opt/pw-browsers/chromium",args=["--autoplay-policy=no-user-gesture-required"])
    for i,(n,at,t,w,e) in enumerate(T):
        o=dict(viewport=dict(width=390,height=844),timezone_id="America/New_York",reduced_motion="reduce" if n=="reduce motion" else "no-preference")
        if at:o.update(geolocation=dict(latitude=at[0],longitude=at[1]),permissions=["geolocation"])
        c=b.new_context(**o);g=c.new_page();asked=[];er=[]
        g.on("pageerror",lambda x:er.append(str(x)))
        def nws(r):
            u=r.request.url;asked.append(u);h={"access-control-allow-origin":"*","access-control-allow-headers":"*"}
            if w=="DOWN":return r.abort()
            if w is None:return r.fulfill(status=404,headers=h,body="{}")
            if "/points/" in u:j={"properties":{"observationStations":"https://api.weather.gov/st"}}
            elif u.endswith("/st"):j={"features":[{"id":"https://api.weather.gov/stations/A"}]}
            else:j={"properties":{"textDescription":"Light Rain" if w=="STALE" else w,"timestamp":(t-D.timedelta(hours=9 if w=="STALE" else .5)).isoformat()}}
            r.fulfill(status=200,headers=h,content_type="application/json",body=json.dumps(j))
        g.route("https://api.weather.gov/**",nws);g.clock.install(time=t);g.goto(f"http://127.0.0.1:{s.server_port}/")
        for _ in range(12):g.clock.run_for(300);g.wait_for_timeout(120)
        st=g.evaluate("""()=>({v:[...document.querySelectorAll('video')].map(v=>({s:v.currentSrc||v.src,p:v.paused,e:v.error&&v.error.code,m:v.muted,l:v.loop})),i:[...document.querySelectorAll('img')].map(x=>x.src).join(' ')})""")
        shown=[k for k in ("cloudynight","rainnight","snownight","rainday","snowday","afternoon","sunset","cloudy","sunny","storm","night","fog") if f"/{k}." in st["i"]] or (["moon"] if "/moon." in st["i"] else [])
        pts=[u for u in asked if "/points/" in u]
        ok=shown==[e] and not er and all(v["m"] and v["l"] for v in st["v"]) and len(st["v"])==(0 if n=="reduce motion" else 1) and (bool(pts)==bool(at)) and all([float(x) for x in u.split("/")[-1].split(",")]==[round(at[0],1),round(at[1],1)] for u in pts)
        bad+=not ok;print("ok " if ok else "BAD",n,shown,"playing",[not v["p"] for v in st["v"]],[v["e"] for v in st["v"]],pts[:1],er[:1])
        g.screenshot(path=f"s{i:02d}.png");c.close()
    b.close()
print("SKY_APP_OK" if not bad else f"{bad} BAD")
