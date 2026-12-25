#!/usr/bin/env python3
import argparse,json,sys,math
p=argparse.ArgumentParser(description='Check declared element rectangles against canvas and safe zone')
p.add_argument('layout'); a=p.parse_args()
def rect(o):
    v=tuple(o[k] for k in ('x','y','w','h'))
    if any(type(n) not in (int,float) or not math.isfinite(n) for n in v) or min(v[2:])<=0: raise ValueError('invalid rectangle')
    return v
def inside(a,b):
    x,y,w,h=a; X,Y,W,H=b
    return x>=X and y>=Y and x+w<=X+W and y+h<=Y+H
try:
    with open(a.layout) as f: d=json.load(f)
    canvas=rect(dict(x=0,y=0,w=d['width'],h=d['height'])); safe=rect(d['safe_zone'])
    if not inside(safe,canvas): raise ValueError('safe zone outside canvas')
    issues=[]
    if not isinstance(d['elements'],list) or not d['elements']: raise ValueError('elements must be a nonempty list')
    for e in d['elements']:
        b=rect(e); name=e['name']; critical=e.get('critical',True)
        if type(critical) is not bool: raise ValueError('critical must be boolean')
        if critical and not inside(b,safe): issues.append(name+': outside safe zone')
        if not inside(b,canvas): issues.append(name+': outside canvas')
    print(json.dumps({'ok':not issues,'issues':issues,'scope':'declared rectangles only'})); sys.exit(1 if issues else 0)
except (ValueError,KeyError,TypeError,OSError) as e:
    print(json.dumps({'ok':False,'error':str(e)})); sys.exit(2)
