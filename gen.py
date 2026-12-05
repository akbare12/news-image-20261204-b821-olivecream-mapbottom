from PIL import Image, ImageDraw, ImageFont
import math, os
W=H=1024
CREAM=(243,234,211); PAPER=(250,245,228); OLIVE=(63,74,31); OLIVE2=(96,110,52)
SAGE=(168,178,128); RUST=(166,72,38); INK=(38,36,28); MUT=(105,100,82)
GOLD=(198,154,54); TEAL=(38,96,94); SKY=(174,196,178); RED=(158,44,34)
FB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FS="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
def f(p,s): return ImageFont.truetype(p,s)
img=Image.new("RGB",(W,H),CREAM); d=ImageDraw.Draw(img)
def rr(box,r,fill,outline=None,width=1): d.rounded_rectangle(box,r,fill=fill,outline=outline,width=width)
def wrap(text,font,maxw):
    words=text.split(); lines=[]; cur=""
    for w in words:
        t=(cur+" "+w).strip()
        if d.textlength(t,font=font)<=maxw: cur=t
        else:
            if cur: lines.append(cur)
            cur=w
    if cur: lines.append(cur)
    return lines
def text(x,y,s,font,fill=INK,lh=None,maxw=None,maxlines=9):
    lines=wrap(s,font,maxw) if maxw else s.split("\n")
    lh=lh or int(font.size*1.18)
    for ln in lines[:maxlines]:
        d.text((x,y),ln,font=font,fill=fill); y+=lh
    return y
def tag(x,y,s,fill):
    fo=f(FB,10); w=d.textlength(s,font=fo)+12
    rr([x,y,x+w,y+16],3,fill); d.text((x+6,y+2),s,font=fo,fill=PAPER); return x+w
# masthead: dark olive band (macro contrast vs cream body)
d.rectangle([0,0,W,84],fill=OLIVE)
d.rectangle([0,84,W,88],fill=GOLD)
text(18,8,"FRIDAY 4 DECEMBER 2026",f(FS,40),CREAM)
text(20,56,"THE WORLD IN ONE DAY  ·  13 LEAD STORIES + 17 ALSO  ·  EVERY DATE CHECKED",f(FB,13),SAGE)
rr([884,14,1006,70],6,RUST)
text(900,20,"30",f(FB,30),PAPER); text(946,28,"STORIES",f(FB,15),PAPER)
text(900,54,"6 CONTINENTS",f(FB,10),(246,214,190))
# ticker
d.rectangle([0,88,W,112],fill=(52,44,30))
text(16,94,"PAPUA TOLL 64  •  HORMUZ 3-TANKER CLAIM  •  US PAYROLLS -6,000  •  RBI +50bp TO 6.00%  •  BITCOIN TESTS $50,000",f(FB,12.5),CREAM)
# ---- scenes (simple vector pictograms, drawn fresh for this entry) ----
def scene(kind,x,y,w,h):
    d.rectangle([x,y,x+w,y+h],fill=SKY)
    if kind=="papua":
        d.polygon([(x,y+h),(x+w*.3,y+h*.25),(x+w*.55,y+h)],fill=OLIVE2)
        d.polygon([(x+w*.4,y+h),(x+w*.72,y+h*.12),(x+w,y+h)],fill=OLIVE)
        d.ellipse([x+w*.78,y+8,x+w*.78+26,y+34],fill=GOLD)
        for i in range(5):
            hx=x+18+i*(w-40)/4; hy=y+h-26-(i%2)*8
            d.rectangle([hx,hy,hx+22,hy+16],fill=PAPER); d.polygon([(hx-3,hy),(hx+11,hy-12),(hx+25,hy)],fill=RUST)
        d.line([x+8,y+h-6,x+w-8,y+h-6],fill=INK,width=3)
    elif kind=="tanker":
        d.rectangle([x,y+h*.62,x+w,y+h],fill=TEAL)
        for i in range(6): d.arc([x+8+i*w/6,y+h*.66,x+38+i*w/6,y+h*.8],0,180,fill=PAPER,width=2)
        bx=x+w*.16; by=y+h*.52
        d.polygon([(bx,by),(bx+w*.62,by),(bx+w*.55,by+18),(bx+14,by+18)],fill=INK)
        d.rectangle([bx+w*.42,by-24,bx+w*.54,by],fill=PAPER)
        for i in range(3): d.rectangle([bx+16+i*34,by-14,bx+42+i*34,by],fill=RUST)
        for i,(fx,fy,fr) in enumerate([(0.3,0.42,14),(0.45,0.36,18),(0.58,0.44,12)]):
            cx,cy=x+w*fx,y+h*fy
            d.polygon([(cx-fr,cy+fr),(cx,cy-fr*1.5),(cx+fr,cy+fr)],fill=(232,116,40))
            d.polygon([(cx-fr*.5,cy+fr),(cx,cy-fr*.6),(cx+fr*.5,cy+fr)],fill=GOLD)
        mx,my=x+w*.86,y+h*.78
        d.ellipse([mx-11,my-11,mx+11,my+11],fill=INK)
        for a in range(0,360,45):
            d.line([mx,my,mx+17*math.cos(math.radians(a)),my+17*math.sin(math.radians(a))],fill=INK,width=3)
    elif kind=="jobs":
        d.rectangle([x,y,x+w,y+h],fill=(238,230,205))
        for i in range(4): d.line([x+14,y+14+i*(h-28)/3,x+w-14,y+14+i*(h-28)/3],fill=SAGE,width=1)
        pts=[(x+24,y+h*.58),(x+w*.34,y+h*.66),(x+w*.58,y+h*.6),(x+w*.82,y+h*.86)]
        d.line(pts,fill=RED,width=5)
        for px,py in pts: d.ellipse([px-6,py-6,px+6,py+6],fill=RED)
        d.polygon([(x+w*.82,y+h*.86),(x+w*.76,y+h*.68),(x+w*.9,y+h*.7)],fill=RED)
        text(x+52,y+6,"-6,000",f(FB,24),RED); text(x+w-118,y+12,"forecast +90,000",f(FB,11),MUT)
    else:
        icons={"blast":RED,"drone":OLIVE,"tent":TEAL,"doc":GOLD,"rate":RUST,"btc":GOLD,
               "chip":TEAL,"court":OLIVE,"sub":INK,"missile":RED}
        c=icons.get(kind,OLIVE); cx,cy=x+w/2,y+h/2
        if kind=="blast":
            for a in range(0,360,30):
                d.line([cx,cy,cx+24*math.cos(math.radians(a)),cy+24*math.sin(math.radians(a))],fill=c,width=4)
            d.ellipse([cx-13,cy-13,cx+13,cy+13],fill=(232,116,40))
        elif kind=="drone":
            d.rectangle([cx-10,cy-6,cx+10,cy+6],fill=c)
            for sx,sy in [(-26,-16),(26,-16),(-26,16),(26,16)]:
                d.line([cx,cy,cx+sx,cy+sy],fill=c,width=3); d.ellipse([cx+sx-8,cy+sy-3,cx+sx+8,cy+sy+3],outline=c,width=2)
        elif kind=="tent":
            d.polygon([(cx-28,cy+18),(cx,cy-22),(cx+28,cy+18)],fill=c)
            d.polygon([(cx-9,cy+18),(cx,cy-4),(cx+9,cy+18)],fill=PAPER)
            d.rectangle([x+4,cy+18,x+w-4,y+h-4],fill=TEAL)
        elif kind=="doc":
            d.rectangle([cx-18,cy-24,cx+18,cy+24],fill=PAPER,outline=c,width=3)
            for i in range(4): d.line([cx-11,cy-13+i*10,cx+11,cy-13+i*10],fill=MUT,width=3)
            d.line([cx-12,cy+16,cx+12,cy-16],fill=RED,width=4)
        elif kind=="rate":
            for i,hh in enumerate([14,24,38]):
                d.rectangle([cx-30+i*22,cy+22-hh,cx-14+i*22,cy+22],fill=c)
            d.line([cx-32,cy+2,cx+30,cy-24],fill=INK,width=4)
        elif kind=="btc":
            d.ellipse([cx-24,cy-24,cx+24,cy+24],fill=c,outline=RUST,width=3)
            text(cx-9,cy-16,"B",f(FB,30),PAPER)
        elif kind=="chip":
            d.rectangle([cx-18,cy-18,cx+18,cy+18],fill=c)
            d.rectangle([cx-8,cy-8,cx+8,cy+8],fill=PAPER)
            for i in range(-1,2):
                d.line([cx+i*12,cy-18,cx+i*12,cy-28],fill=c,width=3); d.line([cx+i*12,cy+18,cx+i*12,cy+28],fill=c,width=3)
                d.line([cx-18,cy+i*12,cx-28,cy+i*12],fill=c,width=3); d.line([cx+18,cy+i*12,cx+28,cy+i*12],fill=c,width=3)
        elif kind=="court":
            d.polygon([(cx-30,cy-14),(cx,cy-28),(cx+30,cy-14)],fill=c)
            for i in range(4): d.rectangle([cx-26+i*15,cy-10,cx-18+i*15,cy+18],fill=c)
            d.rectangle([cx-32,cy+18,cx+32,cy+24],fill=c)
        elif kind=="sub":
            d.rounded_rectangle([cx-34,cy-4,cx+34,cy+16],10,fill=c)
            d.rectangle([cx-6,cy-18,cx+12,cy-2],fill=c); d.line([cx+2,cy-18,cx+2,cy-26],fill=c,width=3)
            for i in range(4): d.ellipse([cx-24+i*14,cy+4,cx-16+i*14,cy+12],fill=GOLD)
            d.rectangle([x+2,cy+20,x+w-2,y+h-3],fill=TEAL)
        elif kind=="missile":
            d.line([cx-28,cy+22,cx+16,cy-18],fill=c,width=6)
            d.polygon([(cx+16,cy-18),(cx+30,cy-26),(cx+24,cy-8)],fill=INK)
            d.ellipse([cx+14,cy-30,cx+34,cy-10],outline=GOLD,width=4)
            d.arc([cx-34,cy-6,cx+6,cy+30],200,340,fill=TEAL,width=3)
HERO=[
 ("1","INDONESIA · PAPUA","OFFICIAL",OLIVE,"papua","62 dead in Papua, 2 in Kendari",
  "Police Fri: unrest toll 64, 69 injured, 11,111 displaced; Wamena 39 dead. Main unrest 1–2 Dec.","Reuters · AP"),
 ("5","IRAN · HORMUZ","CLAIM",RED,"tanker","IRGC claims 3 tankers hit mines",
  "Ablaze overnight: 2 N of Khasab, 1 near Musandam. No names given; NOT verified independently.","AP · Arab News"),
 ("7","UNITED STATES · JOBS","OFFICIAL",OLIVE,"jobs","Payrolls fall 6,000 in November",
  "Vs Reuters forecast +90,000. Jobless 4.1% to 4.0% as workforce shrank; Oct revised +144,000.","Reuters · BLS"),
]
for i,(num,kick,st,sc,kind,head,deck,src) in enumerate(HERO):
    x=16+i*336; y=118; w=320; h=186
    dark=(i==1)
    rr([x,y,x+w,y+h],8,OLIVE if dark else PAPER,OLIVE2,2)
    scene(kind,x+6,y+6,w-12,70)
    d.ellipse([x+10,y+10,x+38,y+38],fill=RUST); text(x+19,y+14,num,f(FB,15),PAPER)
    yy=text(x+12,y+82,kick,f(FB,11),GOLD if dark else RUST)
    tag(x+w-12-d.textlength(st,font=f(FB,10))-12,y+80,st,sc)
    yy=text(x+12,yy+1,head,f(FB,18),CREAM if dark else INK,20,w-24,2)
    yy=text(x+12,yy+1,deck,f(FR,11),CREAM if dark else INK,13.5,w-24,3)
    text(x+12,y+h-17,src,f(FB,10),SAGE if dark else MUT)
CARDS=[
 ("2","RUSSIA · NUCLEAR · OFFICIAL","blast","5 dead at Sarov centre","Thu-night blast disclosed Fri; gunpowder, radiation normal. Reuters · AP"),
 ("3","UKRAINE · WAR","drone","Kyiv: explosives plant hit","Sverdlov plant overnight to Fri; 2 sites damaged — governor. Reuters"),
 ("4","GAZA · AID","tent","Sites are 'disaster zones'","Committee Fri urges higher ground; 22,500 tents was Thu. Anadolu · ANTARA"),
 ("6","RUSSIA · UK / FRANCE","doc","Transcript row escalates","Casey in Moscow: transcript fake; Paris summons Russian official. Reuters"),
 ("8","INDIA · RATES · OFFICIAL","rate","RBI hikes 50bp to 6.00%","From 5.50%, MPC 5–1; Oct inflation 6.09% above 6% cap. RBI · Reuters"),
 ("9","MARKETS · CRYPTO","btc","Bitcoin tests $50,000","~$51,100 Fri, lowest since Aug 2024; Thu ETF out $715.6m. CoinDesk"),
 ("10","TECH · OPENAI · REPORTED","chip","OpenAI ~$50bn a year","WSJ Fri: flat ~2 months, ~20% below Q4 target. WSJ · Investopedia"),
 ("11","SOUTH KOREA · COURTS","court","Yoon cut 30 to 23 years","Seoul appeal Fri; Kim 23y, Yeo 10y, drone case. Reuters · Yonhap"),
 ("12","NORTH KOREA · SUBMARINE","sub","Nuclear sub near done","S. Korea intel Fri: 8,700t, final stage; reactor unclear. Reuters"),
 ("13","SAUDI ARABIA · HOUTHI","missile","Cruise missile intercepted","Toward Riyadh Fri, 2nd night; 4 hurt by debris was Thu. Al Jazeera"),
]
for i,(num,kick,kind,head,deck) in enumerate(CARDS):
    x=16+(i%2)*340; y=312+(i//2)*62; w=332; h=58
    rr([x,y,x+w,y+h],6,(74,84,44),SAGE,1)
    scene(kind,x+4,y+4,66,h-8)
    d.ellipse([x+72,y+5,x+92,y+25],fill=RUST)
    text(x+72+(20-d.textlength(num,font=f(FB,11)))/2,y+8,num,f(FB,11),PAPER)
    text(x+96,y+6,kick,f(FB,9.5),GOLD)
    yy=text(x+96,y+18,head,f(FB,13),CREAM,15,w-104,1)
    text(x+96,yy,deck,f(FR,9.8),(238,232,205),12,w-104,2)
ALSO=[
 "OECD lifts world growth to 3.2% in 2026, 3.3% in 2027–28 — OECD · Reuters",
 "EU duties: China tyres 23.89–24.01%, thermal paper 28.8–70.5%, 5 yrs — Reuters · MLex",
 "Mercosur leaders meet in Montevideo amid Milei–Lula tension — Reuters · CNA",
 "Abby Choi ex-husband + 2 ex-in-laws guilty, life jail, Hong Kong — AP · BBC",
 "Ethiopia parliament: amended constitution effective 8 Dec — Abay Times · Fana",
 "Paris: ~40 nations, France/UK lead on Russia 'shadow fleet' — Reuters · Le Monde",
 "Estonia FM: would close Baltic to Russia if EU/NATO attacked — RND · DW",
 "Kyiv mourning day; power sometimes 700MW of 1,600MW needed — Reuters · SRN",
 "Bodies of 4 Syrian officers reach Damascus; died Thu in Saudi — SANA · MEE",
 "Trump: Putin not expected at Florida G20, 14–15 Dec — AP · NY Post",
 "Bolton sentencing Fri 09:30 EST; prosecutors seek 5y + $2.25m — Reuters · AP",
 "Japan weighs ~¥70tn ($439bn) 5-yr defence budget vs ¥43tn plan — Reuters",
 "France to back EU Tesla assisted-driving authorisation; vote 15 Dec — Reuters",
 "Six EU public banks plan at least €500m defence infrastructure funds — Reuters",
 "Tesla rolls assisted-driving upgrade to some China models Fri — Reuters",
 "Kioxia files US listing draft; buyback up to 25%, ¥2.2tn — Reuters · Morningstar",
 "AirAsia carbon surcharge RM2–RM15 on intl flights from 15 Jan — Reuters · AFP",
]
ax,ay,aw=700,312,308
rr([ax,ay,ax+aw,914],8,OLIVE,OLIVE2,2)
d.rectangle([ax,ay,ax+aw,ay+30],fill=RUST)
text(ax+12,ay+6,"ALSO ON FRIDAY  ·  14–30",f(FB,14),CREAM)
yy=ay+38
for i,s in enumerate(ALSO):
    num=str(14+i)
    d.ellipse([ax+10,yy+1,ax+32,yy+23],fill=RUST if i%3==0 else OLIVE2)
    text(ax+10+(22-d.textlength(num,font=f(FB,10)))/2,yy+5,num,f(FB,10),PAPER)
    yy=text(ax+38,yy,s,f(FR,10.8),CREAM,13,aw-48,3)
    yy+=5
    if i<16: d.line([ax+38,yy-3,ax+aw-12,yy-3],fill=SAGE,width=1)
# ---- world map, bottom-left, numbered pins 1-13 ----
mx,my,mw,mh=16,630,676,284
rr([mx,my,mx+mw,my+mh],8,(222,228,196),OLIVE2,2)
text(mx+12,my+7,"WHERE IT HAPPENED  ·  PINS = STORY NUMBERS 1–13",f(FB,13),OLIVE)
def proj(lon,lat): return (mx+18+(lon+168)/336*(mw-36), my+34+(72-lat)/128*(mh-48))
LAND=[
 [(-168,66),(-140,70),(-125,72),(-110,68),(-95,70),(-85,66),(-80,62),(-78,58),(-65,50),(-60,46),(-70,42),(-74,39),(-76,35),(-80,32),(-81,26),(-84,30),(-90,29),(-97,26),(-97,22),(-94,18),(-87,15),(-83,9),(-79,9),(-83,15),(-90,14),(-95,16),(-105,20),(-110,24),(-114,30),(-120,34),(-124,40),(-124,47),(-132,56),(-150,60),(-162,58)],
 [(-79,9),(-72,12),(-64,10),(-52,5),(-44,-3),(-35,-8),(-39,-15),(-41,-23),(-49,-29),(-57,-35),(-62,-39),(-65,-45),(-69,-52),(-71,-54),(-74,-48),(-73,-40),(-71,-30),(-70,-20),(-75,-15),(-79,-8),(-81,-4),(-80,1)],
 [(-17,15),(-10,31),(0,36),(10,37),(20,32),(32,31),(35,28),(38,22),(43,12),(48,11),(51,12),(48,5),(41,-2),(40,-12),(36,-20),(33,-27),(26,-34),(19,-35),(15,-27),(12,-18),(13,-10),(9,-1),(9,4),(-8,5),(-13,8)],
 [(-9,43),(-2,49),(0,51),(5,53),(8,55),(8,57),(12,56),(18,56),(21,60),(25,66),(30,70),(45,68),(60,69),(75,72),(90,75),(105,77),(120,73),(140,72),(160,70),(178,66),(170,60),(158,52),(142,50),(140,40),(129,38),(122,38),(120,32),(110,20),(108,12),(104,6),(100,8),(98,16),(92,16),(89,22),(80,13),(77,8),(72,20),(66,25),(57,27),(52,26),(48,30),(44,29),(43,12),(39,21),(35,29),(36,36),(30,36),(27,37),(23,36),(19,40),(15,38),(12,44),(7,44),(3,43),(-2,37),(-9,37)],
 [(113,-22),(114,-28),(115,-34),(124,-33),(130,-32),(136,-35),(140,-38),(145,-38),(150,-37),(153,-28),(153,-22),(146,-19),(142,-11),(142,-15),(136,-12),(132,-11),(126,-14),(122,-17),(118,-20)],
]
for poly in LAND:
    pts=[proj(lon,lat) for lon,lat in poly]
    d.polygon(pts,fill=(150,160,105),outline=OLIVE2)
for lon,lat,rx,ry in [(102,0,16,6),(113,-1,13,7),(120,-2,11,6),(131,-3,14,6),(141,-4,20,8),(138,37,7,12)]:
    px,py=proj(lon,lat); d.ellipse([px-rx,py-ry,px+rx,py+ry],fill=(150,160,105),outline=OLIVE2)
PINS=[(1,141,-4),(2,43,55),(3,50,60),(4,34,31),(5,57,26),(6,10,50),(7,-98,39),
      (8,78,21),(9,-38,18),(10,-122,37),(11,127,34),(12,130,42),(13,47,24)]
for num,lon,lat in PINS:
    px,py=proj(lon,lat); s=str(num)
    d.ellipse([px-11,py-11,px+11,py+11],fill=RUST,outline=PAPER,width=2)
    text(px-d.textlength(s,font=f(FB,10.5))/2,py-7,s,f(FB,10.5),PAPER)
text(mx+12,my+mh-20,"6 = Paris/Moscow row  ·  9 = Bitcoin (global market)  ·  2 Sarov / 3 Dzerzhinsk pins offset",f(FB,10),MUT)
# ---- footer DATE CHECK ----
fy=922
rr([16,fy,1008,1008],8,OLIVE)
text(28,fy+7,"DATE CHECK — kept out of Friday's news, or dated as shown:",f(FB,13),GOLD)
text(28,fy+27,"Hormuz Fri 3-tanker CLAIM is not the 1 Dec similar claim nor the 3 Dec one-tanker claim  •  Gaza 22,500 tents Thu; child drowned Wed  •  "
              "Sarov blast Thu night, disclosed Fri  •  Houthi debris injuries Thu  •  Papua unrest mainly 1–2 Dec, toll announced Fri  •  "
              "Every other story happened or was first reported Fri 4 Dec 2026; sources on each card.",f(FR,11.5),CREAM,14.5,952,3)
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"entry.png")
img.save(out,optimize=True)
print(out,os.path.getsize(out))
