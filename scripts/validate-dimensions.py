#!/usr/bin/env python3
import argparse, sys, json
from PIL import Image
p=argparse.ArgumentParser(description='Check actual raster dimensions')
p.add_argument('image'); p.add_argument('width',type=int); p.add_argument('height',type=int)
a=p.parse_args()
if min(a.width,a.height)<=0: p.error('dimensions must be positive')
try:
    with Image.open(a.image) as im:
        actual=im.size; im.verify()
    ok=actual==(a.width,a.height)
    print(json.dumps({'ok':ok,'actual':actual,'expected':[a.width,a.height]})); sys.exit(0 if ok else 1)
except Exception as e:
    print(json.dumps({'ok':False,'error':str(e)})); sys.exit(2)
