#!/usr/bin/env python3
"""Fresh poster builder: THE WORLD TODAY, Friday 4 December 2026.
All stories/numbers were researched from Reuters/AP/BBC reporting dated
4 Dec 2026 (see README). Drawn entirely with PIL shapes and text.
"""
from PIL import Image, ImageDraw, ImageFont
import textwrap, os

W = H = 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
SERIF = "/usr/share/fonts/truetype/noto/NotoSerifDisplay-Bold.ttf"
SERIF2 = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
SANSB = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"

NAVY=(13,27,48); PAPER=(248,244,234); INK=(22,24,28); RED=(193,39,45)
TEAL=(8,84,92); GOLD=(201,145,32); GREY=(92,96,104); WHITE=(255,255,255)

def F(path,size): return ImageFont.truetype(path,size)
def wrap(draw,text,font,maxw):
    lines=[]; cur=""
    for word in text.split():
        t=(cur+" "+word).strip()
        if draw.textlength(t,font=font)<=maxw: cur=t
        else:
            if cur: lines.append(cur)
            cur=word
    if cur: lines.append(cur)
    return lines
def block(draw,x,y,text,font,maxw,fill,lh=None,maxlines=9):
    lh=lh or int(font.size*1.18)
    for line in wrap(draw,text,font,maxw)[:maxlines]:
        draw.text((x,y),line,font=font,fill=fill); y+=lh
    return y

img=Image.new("RGB",(W,H),PAPER); d=ImageDraw.Draw(img)

# ---- masthead ----
d.rectangle([0,0,W,122],fill=NAVY)
d.rectangle([0,122,W,130],fill=RED)
d.text((32,14),"THE WORLD TODAY",font=F(SERIF,58),fill=WHITE)
d.text((34,82),"Friday, 4 December 2026",font=F(SANSB,24),fill=(255,214,120))
d.text((700,30),"ONE DAY,",font=F(SANSB,22),fill=WHITE)
d.text((700,58),"ONE FRONT PAGE",font=F(SANSB,22),fill=WHITE)
d.ellipse([934,24,978,68],outline=GOLD,width=3)
d.line([956,24,956,68],fill=GOLD,width=2); d.arc([934,24,978,68],90,270,fill=GOLD,width=2)
d.text((908,76),"EST. TODAY",font=F(SANS,13),fill=(200,210,225))

# ---- lead story (left) ----
d.rectangle([32,146,640,452],fill=WHITE,outline=(214,206,188),width=2)
d.rectangle([32,146,640,154],fill=RED)
d.text((52,166),"LEAD  •  INDONESIA",font=F(SANSB,17),fill=RED)
y=block(d,52,192,"Papua riots leave at least 62 dead, police say",F(SERIF2,40),560,INK,lh=44,maxlines=3)
y=block(d,52,y+6,"Indonesia's national police gave the toll on Friday after days of unrest sparked by false reports about Papuan students in Sulawesi. Rights groups called for an independent investigation.",F(SANS,19),560,(52,55,62),lh=25,maxlines=4)
# big number strip inside lead
d.rectangle([52,392,620,438],fill=(250,235,233))
d.text((66,396),"62",font=F(SERIF,34),fill=RED)
d.text((140,408),"dead  •  69 injured  •  11,111 displaced",font=F(SANSB,19),fill=INK)

# ---- numbers panel (right) ----
d.rectangle([656,146,992,452],fill=TEAL)
d.text((676,162),"THE DAY IN NUMBERS",font=F(SANSB,18),fill=(255,214,120))
stats=[("–6,000","U.S. jobs in November"),("4.0%","U.S. unemployment"),
       ("3.2%","OECD 2026 world growth f'cast"),("~34%","renewables' power share")]
yy=190
for num,label in stats:
    d.text((676,yy),num,font=F(SERIF,27),fill=WHITE)
    block(d,796,yy+8,label,F(SANS,16),180,(215,238,240),lh=19,maxlines=2)
    yy+=46
# mini market chart
d.line([676,412,972,412],fill=(140,200,205),width=2)
pts=[(686,398),(736,404),(786,392),(836,406),(886,420),(936,436)]
# keep inside panel: draw above axis instead
pts=[(686,382),(736,388),(786,378),(836,392),(886,400),(936,408)]
d.line(pts,fill=(255,120,120),width=4,joint="curve")
for p in pts: d.ellipse([p[0]-4,p[1]-4,p[0]+4,p[1]+4],fill=WHITE)
d.text((676,418),"NASDAQ  -2.37%   S&P 500  -1.47%",font=F(SANSB,16),fill=WHITE)

# ---- supporting stories: 2 columns x 5 rows ----
stories=[
 ("MIDDLE EAST",RED,"Iran says 3 tankers hit mines in Hormuz","IRGC claim, not independently verified — AP"),
 ("RUSSIA",(120,60,140),"Blast at Sarov nuclear centre kills 5","Officials say no radiation leak — AP / BBC"),
 ("EUROPE",(30,90,160),"~40 nations vow shadow-fleet clampdown","Paris talks; 600+ vessels already sanctioned — AP"),
 ("ECONOMY",(170,110,10),"U.S. employers cut 6,000 jobs","November payrolls missed +90,000 forecast — Reuters"),
 ("TECH",(20,130,110),"Nvidia slides ~7% on filing-delay report","Quarterly 10-Q had been due Friday — Reuters"),
 ("WORLD ECONOMY",(170,110,10),"OECD lifts 2026 growth forecast to 3.2%","Up from 2.9%, despite energy shock — Reuters"),
 ("CLIMATE",(35,140,70),"Renewables pass coal in world power","Nearly 34% vs coal's 33%, Ember via AP"),
 ("UNITED STATES",(30,90,160),"Bolton jailed 6 months over classified files","Ex-adviser also fined $2.25m — AP / BBC"),
 ("CHIPS",(20,130,110),"TSMC breaks ground on Arizona phase 5","Part of $265bn U.S. pledge — Reuters / AP"),
 ("SPORT",(35,140,70),"Bristol stun Bath 38-26 at the Rec","Bears leapfrog Bath into second — BBC Sport"),
]
top=466; rowh=88; colw=464
for i,(cat,color,head,sub) in enumerate(stories):
    col=i%2; row=i//2
    x=32+col*(colw+32); y=top+row*rowh
    d.rectangle([x,y,x+colw,y+rowh-10],fill=WHITE,outline=(220,212,194),width=1)
    d.rectangle([x,y,x+8,y+rowh-10],fill=color)
    d.text((x+20,y+8),cat,font=F(SANSB,13),fill=color)
    block(d,x+20,y+27,head,F(SANSB,19),colw-36,INK,lh=22,maxlines=2)
    d.text((x+20,y+rowh-32),sub,font=F(SANS,14),fill=GREY)

# ---- ticker ----
d.rectangle([0,912,W,1024],fill=NAVY)
d.rectangle([0,912,W,920],fill=GOLD)
d.text((32,930),"ALSO TODAY",font=F(SANSB,16),fill=(255,214,120))
ticker=("Trump signs 63 pardons & commutations  •  Billie Holiday pardoned posthumously (BBC)  •  "
        "Cuba condemns leaflet plane over Havana (BBC)  •  Kim Jong Un arrives in Beijing by armoured train (BBC)")
block(d,32,954,ticker,F(SANS,18),960,WHITE,lh=24,maxlines=3)

img.save(OUT,optimize=True)
print(OUT, img.size, os.path.getsize(OUT))
