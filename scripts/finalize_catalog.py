import csv, collections
from pathlib import Path
p=Path('/mnt/data/local_ai_models_2026-12-05.csv')
with p.open(encoding='utf-8-sig',newline='') as f: rd=csv.reader(f); headers=next(rd); rows=list(rd)
by={r[6]:r for r in rows}
# Correct observed card-level metadata and status. No claims that candidate links were all opened.
for r in rows:
 if r[2]=='openai' and r[3].startswith('whisper-'):
  r[5]='HF 카드 Apache-2.0 / 원본 Whisper MIT (개별 확인)'; r[4]='B'
  if r[3]=='whisper-tiny': r[10]='공식 카드/파일 확인';r[11]=r[7]
 if r[6]=='Qwen/Qwen4-35B-A3B-FP8': r[10]='공식 목록 확인';r[11]='https://huggingface.co/Qwen/models'
 if r[6]=='openai/gpt-oss-20b': r[10]='공식 카드/파일 확인';r[11]=r[7]
 if r[6]=='allenai/olmicro-275m-base': r[10]='공식 카드/파일 확인';r[11]=r[7]
 if r[6]=='LGAI-EXAONE/EXAONE-4.0-1.2B-GGUF': r[4]='C/D 조건 확인';r[5]='EXAONE 자체 약관';r[10]='공식 카드/파일 확인';r[11]=r[7]
 if r[6]=='LGAI-EXAONE/EXAONE-4.5-33B': r[10]='공식 카드/파일 확인';r[11]=r[8]
 if r[6]=='Qwen/Qwen3.8-27B' or r[6]=='Qwen/Qwen3.8-27B-FP8': r[5]='Apache-2.0 (FP8 개별 확인)';r[4]='B'
 # Correct reference URL to the publisher model list, unless separately sourced.
 if r[10]=='참고 모델·개별 재확인 필요': r[12]+=(' / ' if r[12] else '')+'ID·접근권한·현재 배포 상태 미확인; 파일 URL은 규칙에 따라 구성'
# Add a verified community quantization, and additional current index hits separately.
def extra(cat,region,org,name,grade,license,status,source,note):
 id=org+'/'+name; base='https://huggingface.co/'+id
 if id in by: return
 rows.append([cat,region,org,name,grade,license,id,base+'/tree/main',base,'hf download '+id+' --local-dir ./models/'+name,status,source,note]);by[id]=rows[-1]
extra('멀티모달','국제','unsloth','Qwen4-35B-A3B-GGUF','B','Apache-2.0','공식 카드/파일 확인','https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main','제3자 변환본; 필요한 GGUF 양자화만 선택')
extra('언어·추론','독일','black-forest-labs','flung-8b','확인 필요','개별 LICENSE 확인','공식 목록 확인','https://huggingface.co/black-forest-labs/models','')
extra('멀티모달','중국','baidu','Unlimited-SVG','확인 필요','개별 LICENSE 확인','공식 목록 확인','https://huggingface.co/models','SVG 생성')
extra('이미지 생성','러시아','kandinskylab','Kandinsky-ImageSR-2.0','확인 필요','개별 LICENSE 확인','공식 목록 확인','https://huggingface.co/models','초해상도')
extra('영상 생성','이스라엘','Lightricks','LTX-2.5','C','LTX 자체 약관','공식 목록 확인','https://huggingface.co/models','') if 'Lightricks/LTX-2.5' not in by else None
r=by['Lightricks/LTX-2.5'];r[10]='공식 목록 확인';r[11]='https://huggingface.co/models'
# Direct file examples: filenames observed in sources, numbered shards only where pattern was observed.
direct=[]
def file(repo,path,size='',note='파일명 확인'):
 direct.append([repo,path,size,'https://huggingface.co/'+repo+'/resolve/main/'+path,'https://huggingface.co/'+repo+'/tree/main',note])
file('allenai/olmicro-275m-base','model.safetensors','551 MB')
file('openai/whisper-tiny','model.safetensors','151 MB')
for name,size in [('BF16','2.56 GB'),('IQ4_XS','754 MB'),('Q4_K_M','812 MB'),('Q5_K_M','930 MB'),('Q6_K','1.05 GB'),('Q8_0','1.36 GB')]:
 file('LGAI-EXAONE/EXAONE-4.0-1.2B-GGUF','EXAONE-4.0-1.2B-'+name+'.gguf',size,'제작사 GGUF; 하나의 양자화 선택')
for i,size in [(0,'4.79 GB'),(1,'4.8 GB'),(2,'4.17 GB')]: file('openai/gpt-oss-20b',f'model-{i:05d}-of-00002.safetensors',size,'세 조각 모두 필요; 공식 목록 파일명 확인')
for repo,n,total in [('Qwen/Qwen4-35B-A3B',33,'114 GB'),('deepseek-ai/DeepSeek-V4.1-Flash',48,'510 GB'),('deepseek-ai/DeepSeek-V4.1-Flash-1017',48,'510 GB'),('upstage/Solar-Open2-250B',94,'501 GB')]:
 for i in range(1,n+1): file(repo,f'model-{i:05d}-of-{n:05d}.safetensors','',f'공식 파일 목록의 번호 규칙 기반 URL; 개별 응답 미검증; 저장소 전체 {total}')
with p.open('w',encoding='utf-8-sig',newline='') as f: w=csv.writer(f);w.writerow(headers);w.writerows(rows)
with open('/mnt/data/local_ai_direct_weight_files.csv','w',encoding='utf-8-sig',newline='') as f: w=csv.writer(f);w.writerow(['모델 ID','파일명','파일 용량','직접 다운로드 URL','출처 파일 목록','검증 비고']);w.writerows(direct)
print(len(rows),len({r[2] for r in rows}),collections.Counter(r[10] for r in rows),len(direct))
