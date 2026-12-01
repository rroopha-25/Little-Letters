import math, json
def circle():  # start top, counter-clockwise
    return [[50+34*math.sin(-2*math.pi*i/60), 50-34*math.cos(2*math.pi*i/60)] for i in range(61)]
def oval(): return [[50+40*math.sin(-2*math.pi*i/60), 50-26*math.cos(2*math.pi*i/60)] for i in range(61)]
def poly(pts):
    out=[]
    for a,b in zip(pts,pts[1:]):
        n=max(2,int(math.hypot(b[0]-a[0],b[1]-a[1])/3))
        for i in range(n): out.append([a[0]+(b[0]-a[0])*i/n, a[1]+(b[1]-a[1])*i/n])
    out.append(pts[-1]); return [[round(x,1),round(y,1)] for x,y in out]
def heart():
    pts=[]
    for i in range(0,101):
        t=2*math.pi*i/100
        x=16*math.sin(t)**3; y=13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t)
        pts.append([50+x*2.15, 46-y*2.15])
    return pts
def star():
    c=[(50+36*math.sin(2*math.pi*k/5), 52-36*math.cos(2*math.pi*k/5)) for k in range(5)]
    order=[0,2,4,1,3,0]; return poly([c[k] for k in order])
D={
 'circle':circle(),'oval':oval(),
 'square':poly([[22,22],[78,22],[78,78],[22,78],[22,22]]),
 'rectangle':poly([[14,30],[86,30],[86,70],[14,70],[14,30]]),
 'triangle':poly([[50,18],[18,78],[82,78],[50,18]]),
 'diamond':poly([[50,14],[20,50],[50,86],[80,50],[50,14]]),
 'star':star(),'heart':heart(),
 'down':poly([[50,15],[50,85]]),'across':poly([[15,50],[85,50]]),
 'slant':poly([[22,20],[78,80]]),'zigzag':poly([[12,70],[32,28],[50,70],[68,28],[88,70]]),
 'wave':[[round(10+i*80/60,1), round(50-18*math.sin(i*2*math.pi*2/60),1)] for i in range(61)],
 'loop':[[round(50+30*math.sin(2*math.pi*i/60)*(1+0*i),1), round(50-30*math.cos(2*math.pi*i/60),1)] for i in range(61)],
 'spiral':[[round(50+(4+30*i/90)*math.sin(-2*math.pi*2*i/90),1), round(50-(4+30*i/90)*math.cos(2*math.pi*2*i/90),1)] for i in range(91)],
}
D['loop']=D['circle']
del D['loop']
json.dump(D,open('play.json','w'))
print(list(D))
