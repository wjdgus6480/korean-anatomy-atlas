# 구조물 표면 점(4.0 좌표). 3.0 근육은 warp로 옮긴 값. 결과는 lm.npz에 저장
import json,sys,numpy as np
from pathlib import Path
sys.path.insert(0,'map');import warp,organs as og
G=json.load(open('map/groups.json',encoding='utf-8'));out={}
H=json.load(open('map/heart.json'))
for g in G:
    if g['side']=='L': continue
    vs=[]
    for p in g['files']:
        v,f=og.load(p)
        if 'bp3d30' in p: v=(v@np.array(H['r']).T+H['d']) if 'heart' in g['items'] else warp.warp(v)
        vs.append(v)
    for i in g['items']: out.setdefault(i,[]).append(np.vstack(vs))
np.savez_compressed('lm.npz',**{k:np.vstack(v).astype('f4') for k,v in out.items()})
