import json
from txt import VID
css='''@import url("https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400..800&family=Instrument+Sans:wght@500;600;700&display=swap");
*{box-sizing:border-box;margin:0}html,body{background:transparent;width:1080px;height:1920px;overflow:hidden;color:#1F2A55}
.k{position:absolute;left:64px;top:290px;display:flex;gap:16px;font:700 40px "Instrument Sans"}.k span{border-radius:99px;padding:12px 30px;background:#2C4BC4;color:#fff}.k .v{background:#fff;color:#1F2A55}
.c{position:absolute;left:64px;top:390px;font:600 35px "Instrument Sans";opacity:.75;white-space:nowrap}
.bd{position:absolute;left:0;right:0;top:1465px;bottom:0;background:#2C4BC4;border-top:12px solid #1F2A55}
.b{position:absolute;left:350px;top:1515px;font:800 118px/1 "Bricolage Grotesque";letter-spacing:-.03em;color:#fff}.b em{font-style:normal;color:#FFD866}
u{position:absolute;left:56px;top:1405px;width:240px;height:275px;border-radius:120px 120px 0 0;padding-top:110px;background:#FFD866;border:12px solid #1F2A55;color:#1F2A55;font:800 98px/1 "Bricolage Grotesque";text-align:center;text-decoration:none}
.x{position:absolute;left:64px;right:64px;top:470px;height:900px;display:flex;flex-direction:column;justify-content:center;font:500 76px/1.12 "Bricolage Grotesque";letter-spacing:-.02em}
.x.im{justify-content:flex-start;top:480px}.x b{font-weight:800}.x p,.x small,.x>div{text-wrap:balance}
.xl{font-size:118px;line-height:1.04}.m.q{font-size:64px}small{display:block;font:600 56px/1.22 "Instrument Sans";letter-spacing:-.01em;margin-top:44px}.im small{font-size:50px;margin-top:24px}
.big{font-size:270px;line-height:.95;color:#2C4BC4;letter-spacing:-.04em;white-space:nowrap}.r.m .big{font-size:170px}.r.w .big{font-size:140px}.r p{font:600 62px/1.2 "Instrument Sans";margin-top:44px}
.n{font:800 150px/1 "Bricolage Grotesque";color:#D9432F;font-style:normal;margin-bottom:36px}.s p{font-size:80px}
.j p{font-size:72px;font-weight:700}.f p{font-size:86px;font-weight:700}.f em{align-self:flex-start;margin-top:56px;font:700 46px "Instrument Sans";letter-spacing:0;background:#FFD866;border-radius:99px;padding:18px 40px}
.q0 .f em{background:#fff}.d{position:absolute;right:64px;top:270px;width:130px;height:130px;border-radius:50%;background:#D9432F;color:#fff;font:800 84px/126px "Bricolage Grotesque";text-align:center}'''
P=[]
W=lambda b:f'<!doctype html><meta charset=utf-8><style>{css}</style>{b}'
for k,(f,c,L) in VID.items():
    n='?&ensp;Quiz' if f=='q' else '✓&ensp;Conseil'
    P.append((k+'_b',W(f'<div class=k><span>{n}</span><span class=v>▶&ensp;Vidéo</span></div><div class=c>{c}</div><div class=bd></div><div class=b>salle<em>204</em>.fr</div><u>204</u>')))
    for i,(cl,h,im) in enumerate(L): P.append((f'{k}_{i}',W(f'<div class="x {cl} {"im" if im else ""}"><div>{h}</div></div>' if cl[0] not in 'rf' else f'<div class="x {cl}">{h}</div>')))
for n in '321': P.append(('d'+n,W(f'<div class=d>{n}</div>')))
json.dump(P,open('P.json','w'))
