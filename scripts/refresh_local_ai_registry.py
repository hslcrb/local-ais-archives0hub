"""Public Hugging Face model metadata/file URL inventory. Does NOT download weights.
Install: python -m pip install -U huggingface_hub
Run: python refresh_local_ai_registry.py --seed local_ai_models_2026-12-05.csv
Optional: --all --limit 1000 (global repo catalog sample), --author Qwen, --files.
--all --limit 0 scans all public listings; expect substantial time/storage. --files adds a per-repository API call; use modest scopes, honor rate limits. No access gates are bypassed.
"""
import argparse, csv, os, time
from pathlib import Path
from urllib.parse import quote
from huggingface_hub import HfApi
from huggingface_hub.errors import HfHubHTTPError

def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--seed',type=Path);p.add_argument('--author',action='append',default=[]);p.add_argument('--all',action='store_true');p.add_argument('--limit',type=int,default=1000);p.add_argument('--files',action='store_true');p.add_argument('--out',type=Path,default=Path('hf_registry'));p.add_argument('--delay',type=float,default=.3)
 a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
 if not a.seed and not a.author and not a.all: p.error('choose --seed, --author or --all')
 if a.limit<0 or a.delay<0: p.error('limit and delay must be non-negative')
 api=HfApi();seen=set();token=os.environ.get('HF_TOKEN') or False
 suffixes=('.safetensors','.gguf','.bin','.pt','.pth','.ckpt','.onnx','.h5','.tflite','.npz','.msgpack','.nemo','.mlx','.pb','.sft','.pdparams')
 def request(fn,*args,**kwargs):
  for attempt in range(5):
   try: return fn(*args,**kwargs)
   except HfHubHTTPError as e:
    code=getattr(getattr(e,'response',None),'status_code',None)
    if code not in (429,500,502,503,504) or attempt==4: raise
    retry=getattr(e.response,'headers',{}).get('Retry-After','')
    time.sleep(max(float(retry) if retry.isdigit() else 0,2**(attempt+1)))
 def inputs():
  if a.seed:
   with a.seed.open(encoding='utf-8-sig',newline='') as f:
    for row in csv.DictReader(f): yield row['HF 모델 ID'],None
  if a.all:
   for info in api.list_models(limit=a.limit or None,cardData=True,token=token): yield info.id,info
  for author in a.author:
   for info in api.list_models(author=author,limit=a.limit or None,cardData=True,token=token): yield info.id,info
 with (a.out/'models.csv').open('w',encoding='utf-8-sig',newline='') as fm,(a.out/'weight_files.csv').open('w',encoding='utf-8-sig',newline='') as ff,(a.out/'errors.csv').open('w',encoding='utf-8-sig',newline='') as fe:
  mw,fw,ew=csv.writer(fm),csv.writer(ff),csv.writer(fe)
  mw.writerow(['id','license_tag','openness_license_hint','pipeline_tag','gated','private','revision','model_card','file_list','file_scan_status','possible_weight_files','downloads'])
  fw.writerow(['id','revision','file','size_bytes','url','gated','file_kind']);ew.writerow(['id','error_type','http_status'])
  for rid,brief in inputs():
   if rid in seen: continue
   seen.add(rid)
   try:
    info=request(api.model_info,rid,files_metadata=True,token=token) if a.files or brief is None else brief
    tags=info.tags or []; license=next((x.split(':',1)[1] for x in tags if x.startswith('license:')),'')
    hint='permissive weight-license candidate' if license in {'apache-2.0','mit','bsd-2-clause','bsd-3-clause','isc','cc0-1.0'} else 'noncommercial candidate' if '-nc' in license else 'review license'; revision=info.sha or 'main'; base='https://huggingface.co/'+quote(rid,safe='/'); gated=getattr(info,'gated',None);private=getattr(info,'private',None)
    candidates=[]
    if a.files:
     for s in info.siblings or []:
      n=s.rfilename; low=n.lower()
      if low.endswith(suffixes): candidates.append(s);fw.writerow([rid,revision,n,getattr(s,'size',None),base+'/resolve/'+quote(revision,safe='')+'/'+quote(n,safe='/'),gated,'possible weight/artifact; verify role'])
    mw.writerow([rid,license,hint,getattr(info,'pipeline_tag',None),gated,private,revision,base,base+'/tree/'+quote(revision,safe=''),'scanned' if a.files else 'not scanned',len(candidates) if a.files else '',getattr(info,'downloads',None)])
   except Exception as e:
    ew.writerow([rid,type(e).__name__,getattr(getattr(e,'response',None),'status_code','')]);fe.flush()
   fm.flush();ff.flush();time.sleep(max(a.delay,0))
 print('Unique repos processed:',len(seen),'Metadata and errors written to',a.out)
if __name__=='__main__':main()
