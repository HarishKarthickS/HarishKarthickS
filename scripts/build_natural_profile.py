from pathlib import Path
from functools import lru_cache
import math,json,sys
from PIL import Image,ImageDraw,ImageFont

ROOT=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[1]
A=ROOT/'assets'; A.mkdir(parents=True,exist_ok=True)
BG='#FFFDF8'; INK='#252624'; RED='#E87932'; BLUE='#3156DA'

@lru_cache(maxsize=80)
def font(size,hand=False,weight=700):
 f=ImageFont.truetype(str(A/'fonts'/('caveat.ttf' if hand else 'bricolagegrotesque.ttf')),size)
 f.set_variation_by_axes([weight] if hand else [96,weight,100])
 return f
def txt(d,x,y,s,size=30,color=INK,hand=False,weight=700):d.text((x,y),s,font=font(size,hand,weight),fill=color)
def curve(points,n=55):
 out=[]
 for i in range(n+1):
  t=i/n;u=1-t
  out.append(tuple(u**3*points[0][k]+3*u*u*t*points[1][k]+3*u*t*t*points[2][k]+t**3*points[3][k] for k in [0,1]))
 return out
def sun(d,cx,cy,phase=0,scale=1):
 def xy(x,y):return(cx+x*scale,cy+y*scale)
 sway=math.sin(phase*math.tau)*.035
 for i in range(12):
  angle=i*math.tau/12+sway
  start=xy(125*math.cos(angle),125*math.sin(angle))
  end=xy(154*math.cos(angle),154*math.sin(angle))
  d.line([start,end],fill=INK,width=max(2,int(5*scale)))
 box=(*xy(-99,-99),*xy(99,99));d.ellipse(box,fill='#F2B34A',outline=INK,width=max(1,int(3*scale)))
 blink=abs(phase-.57)<.018
 for x in [-21,21]:
  if blink:d.line([xy(x-5,-6),xy(x+5,-6)],fill=INK,width=max(2,int(4*scale)))
  else:d.ellipse((*xy(x-4,-14),*xy(x+4,1)),fill=INK)
 d.arc((*xy(-25,-10),*xy(25,31)),15,165,fill=INK,width=max(2,int(4*scale)))
def star(d,x,y,r=22,color=BLUE,rot=0):
 pts=[]
 for i in range(16):
  a=i*math.pi/8+rot;rr=r if i%2==0 else r*.28
  pts.append((x+rr*math.cos(a),y+rr*math.sin(a)))
 d.polygon(pts,fill=color)
def hero(p=0):
 im=Image.new('RGB',(1600,570),BG);d=ImageDraw.Draw(im)
 txt(d,66,44,"hey, I'm",64,BLUE,True,600)
 txt(d,48,122,'Harish',214,INK,False,800)
 txt(d,704,122,'.',214,RED,False,800)
 txt(d,66,363,'Building things. Figuring things out.',39,INK,False,500)
 txt(d,70,486,'WEB APPS   /   PYTHON   /   EXPERIMENTS',23,'#71736D',False,500)
 # A drawn underline moves gently, without making the text itself jump.
 pts=curve([(74,341),(242,323+math.sin(p*math.tau)*5),(540,352),(745,331)])
 d.line(pts,fill=RED,width=7)
 sun(d,1248+math.sin(p*math.tau)*5,253,p,.88)
 star(d,1022,111,26,BLUE,p*.2)
 star(d,1477,407,15,BLUE,-p*.3)
 txt(d,1040,486,'always curious.',43,BLUE,True,600)
 # Little sketched arrow toward the sun.
 q=curve([(1061,452),(1020,407),(1069,379),(1121,389)])
 d.line(q,fill=BLUE,width=3)
 d.line([(1107,376),(1121,389),(1103,396)],fill=BLUE,width=3)
 return im

colors=['#EDE5D8','#E2E8ED','#E4EBD8','#DDEAFB','#DAEBD9','#E8E2D5']
projects=[('paperpilot','PaperPilot','notes into question papers'),('automiq','Automiq','a home for recurring scripts'),('plately','Plately',"what's for dinner, sorted"),('qubic','Qubic Radar','find the signal'),('geospatial','Geospatial API','give the map some meaning'),('pong','Pong Club','a little friendly rivalry')]
for i,(slug,title,desc) in enumerate(projects):
 im=Image.new('RGB',(1000,350),colors[i]);d=ImageDraw.Draw(im)
 txt(d,42,27,f'0{i+1}',29,INK,True,600)
 txt(d,38,96,title,65 if len(title)<13 else 57,INK,False,800)
 txt(d,43,252,desc,29,INK,False,500)
 if i==0:
  d.polygon([(769,58),(910,76),(890,226),(749,208)],fill=BG,outline=INK,width=3)
  for yy in [109,136,163]:d.line((788,yy,866,yy+10),fill=RED,width=5)
  star(d,932,208,27,RED)
 elif i==1:
  d.ellipse((775,64,928,217),fill='#FFEEA6',outline=INK,width=3)
  d.line((851,94,851,143,889,160),fill=INK,width=5)
  star(d,769,221,21,BLUE)
 elif i==2:
  d.ellipse((770,60,934,224),fill=BG,outline=INK,width=3)
  d.ellipse((792,82,912,202),outline='#7D984B',width=3)
  d.polygon([(816,125),(870,110),(891,158),(851,181),(815,161)],fill=RED)
  d.line((748,68,748,218),fill=INK,width=4)
  d.line((736,68,736,112,759,112,759,68),fill=INK,width=3)
 elif i==3:
  points=[(770,172),(798,172),(820,103),(850,213),(881,139),(902,172),(940,172)]
  d.line(points,fill=BLUE,width=5)
  d.ellipse((922,100,944,122),fill=RED)
 elif i==4:
  pts=[(784,95),(837,62),(904,87),(938,167),(859,218),(779,181)]
  d.polygon(pts,fill='#C5DE91',outline=INK,width=3)
  d.line([pts[0],pts[4],pts[2]],fill=BG,width=4)
  for x,y in pts:d.ellipse((x-6,y-6,x+6,y+6),fill=BLUE)
 else:
  d.rounded_rectangle((767,66,946,220),radius=13,outline=INK,width=3)
  for y in range(75,215,20):d.line((856,y,856,y+9),fill=INK,width=2)
  d.rounded_rectangle((782,93,793,139),radius=5,fill=BLUE)
  d.rounded_rectangle((922,151,933,197),radius=5,fill=RED)
  d.ellipse((872,111,886,125),fill=INK)
 im.save(A/(slug+'.png'),optimize=True)

frames=[hero(i/96) for i in range(96)]
pal=frames[0].quantize(colors=112,method=Image.Quantize.MEDIANCUT)
frames=[f.quantize(palette=pal,dither=Image.Dither.NONE) for f in frames]
frames[0].save(A/'hello-harish.gif',save_all=True,append_images=frames[1:],duration=[80 if i%3==0 else 90 for i in range(96)],loop=0,optimize=True,disposal=1)
hero(.2).save(A/'hello-harish.png',optimize=True)
print(json.dumps({'assets':len(list(A.glob('*.*'))),'gifBytes':(A/'hello-harish.gif').stat().st_size}))
