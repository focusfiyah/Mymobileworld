import json
S={k:v["label"] for k,v in json.load(open("scenes.json")).items()}
O="sunny cloudy afternoon sunset moon night cloudynight rainday rainnight storm snowday snownight fog".split()
C=json.load(open("cities_now.json"));import datetime as D
from zoneinfo import ZoneInfo as Z
at=D.datetime.fromisoformat(C["at"]).astimezone(Z("America/New_York")).strftime("%b %-d, %-I:%M %p New York time")
h=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Thirrsty live background preview</title>
<meta name="claude:search" content="Preview of the next Thirrsty app background: real city video that follows the local time, weather and moon where each person is. Play the preview video, tap a city or a scene to see it behind the app, then read the build plan. Dark page.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&family=IBM+Plex+Mono&display=swap"><link rel="stylesheet" href="ui.css">
<style>:root{{color-scheme:dark}}*{{box-sizing:border-box;min-width:0}}body{{margin:0;background:#0b0a12;color:#f3f0ea;font:17px/1.55 Inter,system-ui,sans-serif;overflow-x:clip}}
main{{max-width:560px;margin:auto;padding:28px 20px 70px}}h1{{font-size:36px;line-height:1.08;margin:0 0 10px;font-weight:800;text-wrap:balance}}h2{{font-size:25px;line-height:1.15;margin:46px 0 8px}}p{{margin:0 0 14px;color:#d5d0c8}}
video{{display:block;width:100%;background:#000}}.main{{border-radius:18px;aspect-ratio:9/16}}
.phone{{position:relative;width:min(100%,400px);margin:16px auto;aspect-ratio:9/18.5;border-radius:42px;overflow:hidden;border:8px solid #23202e;background:#000}}.phone video{{position:absolute;inset:0;height:100%;object-fit:cover;opacity:0;transition:opacity .6s}}.phone video.on{{opacity:1}}.phone.clean .app{{display:none}}
button{{font:600 15px Inter,system-ui,sans-serif;color:#f3f0ea;background:#1b1826;border:1px solid #3a3450;border-radius:12px;min-height:46px;padding:8px 13px;cursor:pointer}}button[aria-pressed=true]{{background:#e2a743;color:#1c1204;border-color:#e2a743}}button:focus-visible{{outline:3px solid #fff}}
.sky{{position:relative;aspect-ratio:1/1.12;border-radius:18px;overflow:hidden}}.sky video{{position:absolute;top:0;left:0}}.sky img{{position:absolute;left:66%;top:13%;width:15%;transform:translate(-50%,-50%)}}.sky i{{position:absolute;left:66%;top:13%;width:110%;aspect-ratio:1;transform:translate(-50%,-50%);background:radial-gradient(#e8ebff55,#c9d0ff1c 26%,#0000 62%)}}
.chips{{display:flex;flex-wrap:wrap;gap:8px}}.city{{display:grid;grid-template-columns:1fr auto;width:100%;text-align:left;margin-top:8px;gap:0 10px}}.city span{{font-weight:400;font-size:15px;opacity:.85}}.city em{{font-style:normal;text-align:right}}
ul{{padding-left:20px;margin:0 0 14px}}li{{margin:7px 0;color:#d5d0c8}}b{{color:#fff}}.now{{text-align:center;font-weight:600;color:#fff}}.small{{font-size:15px}}a{{color:#f0bb62}}
@media(prefers-reduced-motion:reduce){{.phone video{{transition:none}}}}</style></head><body><main>
<h1>Real city video behind the app, matched to each person's sky</h1>
<p>Thirrsty checks where someone is, then shows the time of day and weather they have right there. This is real footage. The app screen on top is a mock-up.</p>
<video class="main" controls playsinline muted loop preload="metadata" poster="preview.jpg" src="preview.mp4"></video>
<p class="small" style="margin-top:10px">All 13 scenes, 43 seconds, no sound. Each one plays clean first, then with the app on top.</p>
<h2>Try it: same moment, different cities</h2>
<p>Real weather, checked {at}. Tap a city.</p>
<div id="cities"></div>
<div class="phone" id="phone"><video muted loop playsinline></video><video muted loop playsinline></video><div class="app" id="ui"></div></div>
<p class="now" id="now" aria-live="polite"></p>
<p style="text-align:center"><button id="hide" aria-pressed="false">Hide the app, show only the video</button></p>
<h2>Or pick any scene</h2><div class="chips" id="chips"></div>
<h2>Every moon phase</h2><p>The moon changes shape night by night, the same as the real sky. Tap one. Tonight is a waning gibbous.</p>
<div class="sky"><video muted loop autoplay playsinline poster="bg/moonsky.jpg" src="bg/moonsky.mp4"></video><i id="glow"></i><img id="moon" alt=""></div><p class="now" id="mnow" aria-live="polite" style="margin-top:12px"></p><div class="chips" id="moons"></div>
<h2>How it picks the scene</h2>
<ul><li><b>Location:</b> uses the location permission the app already has, rounded to the general area before the weather check.</li>
<li><b>Time of day:</b> follows the real sun where they are, so in New York sunset shows around 4:30 PM in December and 8:30 PM in June.</li>
<li><b>Weather:</b> National Weather Service, free, about every 30 minutes. Rain, snow, storms and fog win over the plain day or night scene.</li>
<li><b>Moon:</b> when the moon is up on a clear night, it shows in its real shape for that date. New moon nights show the clear night city with no moon. If the moon hasn't risen yet, it stays hidden until it does.</li>
<li><b>Outside the US:</b> day, sunset and night still match. The free weather service covers the US only.</li>
<li><b>Location turned off:</b> it follows the phone's clock and skips the weather.</li></ul>
<h2>Keeping the app fast</h2>
<ul><li>Each scene is 0.5 to 1.7 MB. A phone downloads only the one it needs and keeps it. All 13 together are about 15 MB.</li>
<li>A still picture shows first, so nobody waits on a blank screen.</li>
<li>The video pauses when the app is closed or on Low Power Mode, and stays still for people who turned on Reduce Motion.</li></ul>
<h2>What goes in the next build (1.0.18)</h2>
<ul><li><b>This background</b> on Home, Discover, Profile and sign-in, in place of the drawn city.</li>
<li><b>Cody's timeline fix.</b> It is in the code now, titled "Fix Home timeline jumping". Version 1.0.17 was built for both phones on Dec 26, after his change, but it is not in Google's internal testing yet. I start from his code so nothing is lost, and test the timeline on both phones first.</li>
<li><b>Everything in 1.0.16</b> stays. The background files were checked and are intact. The mic and packages get checked before the build.</li></ul>
<h2>Good to know</h2>
<ul><li><b>Cost so far: $0.</b> The footage is free for commercial use from Pexels, the moon is NASA's, and the app already has the video and location tools this needs.</li>
<li>Every city sees the same skylines for now, mostly New York, with Chicago for snow and fog. The time and weather change by location, not the buildings.</li>
<li>The storm clip is a night one, so a daytime storm shows the rainy day scene. A foggy night shows the cloudy night scene.</li>
<li>Snowy night is a real New York night clip with real falling snow layered on top.</li></ul>
</main><script src="ui.js"></script><script>
{{const S={json.dumps(S)},O={json.dumps(O)},C={json.dumps(C["cities"])};const $=i=>document.getElementById(i),V=[...document.querySelectorAll('#phone video')];let cur=0;
function show(k,t){{const n=V[1-cur],o=V[cur];n.poster='bg/'+k+'.jpg';n.src='bg/'+k+'.mp4';n.play().catch(()=>{{}});n.classList.add('on');o.classList.remove('on');setTimeout(()=>o.pause(),700);cur=1-cur;$('ui').innerHTML=appUI(k);$('now').textContent=t||S[k];document.querySelectorAll('[data-k]').forEach(b=>b.setAttribute('aria-pressed',t?b.dataset.t===t:!b.dataset.t&&b.dataset.k===k))}}
const mk=(p,k,h,t,c)=>{{const b=document.createElement('button');b.dataset.k=k;if(t)b.dataset.t=t;if(c)b.className=c;b.innerHTML=h;b.onclick=()=>show(k,t);p.append(b)}};
C.forEach(c=>mk($('cities'),c.scene,`${{c.city}}<em>${{S[c.scene]}}</em><span>${{c.time}}</span><em><span>${{c.weather}}, ${{c.f}}°F</span></em>`,`${{c.city}}, ${{c.time}}: ${{S[c.scene]}}`,'city'));
O.forEach(k=>mk($('chips'),k,S[k]));
$('hide').onclick=e=>{{const c=$('phone').classList.toggle('clean');e.target.setAttribute('aria-pressed',c);e.target.textContent=c?'Show the app on top':'Hide the app, show only the video'}};
const M=[["new","New moon","New moon: no moon in the sky, just the city lights",0],["waxcres","Waxing crescent","Waxing crescent, 15% lit",.15],["first","First half moon","First half moon, right side lit",.5],["waxgib","Waxing gibbous","Waxing gibbous, 85% lit",.8],["full","Full moon","Full moon",1],["wangib","Waning gibbous","Waning gibbous, 85% lit",.8],["last","Last half moon","Last half moon, left side lit",.5],["wancres","Waning crescent","Waning crescent, 15% lit",.15]];
function mo(m){{$('moon').src='bg/m_'+m[0]+'.png';$('glow').style.opacity=m[3];$('mnow').textContent=m[2];document.querySelectorAll('#moons button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.m===m[0]))}}
M.forEach(m=>{{const b=document.createElement('button');b.dataset.m=m[0];b.textContent=m[1];b.onclick=()=>mo(m);$('moons').append(b)}});mo(M[4]);
const a=C[0];show(a.scene,`${{a.city}}, ${{a.time}}: ${{S[a.scene]}}`)}}
</script></body></html>'''
open("page/index.html","w").write(h)
