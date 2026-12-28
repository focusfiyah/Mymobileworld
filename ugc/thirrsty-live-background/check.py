import sys,json,subprocess as S,os,re,datetime as D
from concurrent.futures import ThreadPoolExecutor as P
m=sys.argv[1];K=list(json.load(open("scenes.json")));bad=[]
sh=lambda c:S.run(c,shell=True,capture_output=True,text=True);pr=lambda f,e:sh(f"ffprobe -v error -show_entries {e} -of json {f}").stdout
if m=="loops":
    for k in K:
        j=json.loads(pr(f"loops/{k}.mp4","stream=codec_type,width,height:format=duration"));st=j["streams"]
        if len(st)!=1 or (st[0]["width"],st[0]["height"])!=(1080,1920) or float(j["format"]["duration"])<4:bad.append((k,st))
        if not os.path.exists(f"page/bg/{k}.mp4"):bad.append((k,"no phone copy"))
    if len(K)!=13:bad.append(len(K))
elif m=="seams":
    import numpy as np
    def g(k):
        n=np.frombuffer(S.run(f"ffmpeg -nostdin -v error -i loops/{k}.mp4 -vf scale=270:480 -f rawvideo -pix_fmt gray -",shell=True,capture_output=True).stdout,np.uint8).reshape(-1,480,270).astype(int)
        d=np.abs(np.diff(n,axis=0)).mean((1,2));seam=np.abs(n[-1]-n[0]).mean();return k,seam,np.percentile(d,95),np.median(d)
    with P(4) as p:
        for k,s,q,md in p.map(g,K):
            print(f"{k}: seam {s:.2f} vs normal {md:.2f} (95% {q:.2f})")
            if s>q*1.35+.15:bad.append(k)
elif m=="picker":
    from weather_now import scene,moon_up
    U=lambda *a:D.datetime(*a,tzinfo=D.timezone.utc);NY=(40.71,-74.01);LA=(34.05,-118.24)
    T=[("Clear",NY,U(2026,12,28,17),"sunny"),("Light Rain",LA,U(2026,12,28,20),"rainday"),("Clear",NY,U(2026,12,28,19,45),"afternoon"),("Clear",NY,U(2026,12,28,21,35),"sunset"),("Clear",NY,U(2026,12,29,4),"moon"),("Clear",NY,U(2026,12,28,23,30),"night"),
       ("Rain",NY,U(2026,12,29,3),"rainnight"),("Snow",NY,U(2026,12,29,3),"snownight"),("Light Snow",NY,U(2026,12,28,17),"snowday"),("Overcast",NY,U(2026,12,29,3),"cloudynight"),("Overcast",NY,U(2026,12,28,17),"cloudy"),("Fog",NY,U(2026,12,28,17),"fog"),("Fog",NY,U(2026,12,29,3),"cloudynight"),("Thunderstorm",NY,U(2026,7,2,3),"storm"),("Thunderstorm",NY,U(2026,7,1,18),"rainday"),("Clear",NY,U(2026,7,1,23),"afternoon"),("Clear",NY,U(2026,7,2,0),"sunset"),
       ("Clear",NY,U(2026,12,29,0,30),"night"),("Clear",LA,U(2026,12,29,0,30),"sunset")]
    for w,c,t,e in T:
        r=scene(w,*c,t);
        if r[1]!=e:bad.append((w,str(t),"want",e,"got",r))
    print(len(T),"cases")
elif m=="page":
    from playwright.sync_api import sync_playwright
    import http.server,threading,functools
    H=type("H",(http.server.SimpleHTTPRequestHandler,),{"log_message":lambda *a:None});s=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(H,directory="page"));threading.Thread(target=s.serve_forever,daemon=True).start()
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path="/opt/pw-browsers/chromium");g=b.new_page(viewport=dict(width=390,height=844),color_scheme="light");er=[];g.on("pageerror",lambda e:er.append(str(e)))
        g.goto(f"http://127.0.0.1:{s.server_port}/");g.wait_for_timeout(800)
        c=[int(x) for x in re.findall(r"\d+",g.evaluate("getComputedStyle(document.body).backgroundColor"))[:3]]
        if max(c)>40:bad.append(("light",c))
        if g.evaluate("document.documentElement.scrollWidth")>390:bad.append("sideways scroll")
        g.screenshot(path="work/page.png",full_page=True)
        n=g.locator("#chips button").count()
        for i in range(n):
            g.locator("#chips button").nth(i).click();g.wait_for_timeout(250)
            ok=g.evaluate("(()=>{const v=document.querySelector('#phone video.on');return [v.getAttribute('src'),v.error&&v.error.code]})()")
            if not os.path.exists("page/"+ok[0]):bad.append(ok)
        if n!=13:bad.append(("chips",n))
        for i in range(g.locator("#moons button").count()):
            g.locator("#moons button").nth(i).click();g.wait_for_timeout(200)
            if not g.evaluate("document.getElementById('moon').naturalWidth"):bad.append(("moon",i))
            g.locator(".sky").screenshot(path=f"work/m{i}.png")
        if i!=7:bad.append("moons")
        g.locator("#hide").click()
        if g.locator("#ui").is_visible():bad.append("hide")
        g.locator("#hide").click();g.locator("#cities button").first.click();g.wait_for_timeout(300);g.locator("#phone").screenshot(path="work/phone.png")
        if er:bad.append(er)
        b.close()
elif m=="video":
    j=json.loads(pr("page/preview.mp4","stream=codec_type,width,height,nb_frames:format=duration"));v=j["streams"][0];print(v,j["format"])
    if (v["width"],v["height"])!=(1080,1920) or abs(float(j["format"]["duration"])-42.9)>.5:bad.append("shape")
    e=sh("ffmpeg -nostdin -i page/preview.mp4 -vf scale=360:-2,freezedetect=n=0.0003:d=0.5,blackdetect=d=0.1:pic_th=0.99 -f null - 2>&1").stdout
    bad+=re.findall(r"freeze_start.*|black_start.*",e)
print(bad or m.upper()+"_OK");sys.exit(bool(bad))
