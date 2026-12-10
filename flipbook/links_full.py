import json
f="/tmp/claude-tool-results/5b254a02-498f-5724-8928-1d892ccd0d24/mcp-Canva-read-design-1796912921000-cpf7t5-b3acc459.txt"
d=json.loads(open(f).read()); pages=d['design_content']['pages']
out={}
for i,p in enumerate(pages):
  els=p.get('elements',[])
  shapes=[e for e in els if e['type']=='shape']
  L=[]
  for e in els:
    for r in e.get('textRegions') or []:
      url=r['formatting'].get('link')
      if not url: continue
      cx=e['left']+e['width']/2; cy=e['top']+e['height']/2
      box=None
      for s in shapes:
        if s['left']<=cx<=s['left']+s['width'] and s['top']<=cy<=s['top']+s['height'] and s['width']<1080 and s['height']<400:
          box=(s['left'],s['top'],s['width'],s['height'])
      if not box: box=(e['left'],e['top']-10,e['width'],e['height']+20)
      L.append(dict(box=box,url=url,label=r['characters'].strip()))
      break
  if L: out[i+1]=L
json.dump(out,open('links_full.json','w'),indent=0)
print(len(out), sum(len(v) for v in out.values()))
for k,v in out.items(): print(k,[ (x['label'][:30],[round(t) for t in x['box']]) for x in v])
