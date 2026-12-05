import csv, collections, re
from urllib.parse import quote
rows=[]
# Evidence statuses: card/files, publisher index, reference (individual repository not opened).
V='공식 카드/파일 확인'; I='공식 목록 확인'; R='참고 모델·개별 재확인 필요'
def add(cat,org,region,license,grade,ids,source=None,status=I,note=''):
 for id in ids.split():
  repo=org+'/'+id; base='https://huggingface.co/'+repo
  rows.append([cat,region,org,id,grade,license,repo,base+'/tree/main',base,'hf download '+repo+' --local-dir ./models/'+id, status,source or 'https://huggingface.co/'+org+'/models',note])
A='Apache-2.0'; M='MIT'; U='개별 LICENSE 확인'; C='자체 라이선스'; G='확인 필요'; src='https://huggingface.co/'
# Foundation and reasoning
add('언어·추론','Qwen','중국',A,'B','Qwen4-35B-A3B Qwen4-35B-A3B-FP8',src+'Qwen/Qwen4-35B-A3B',V,'FP8는 제작사 변환본; 모델명과 전체 파라미터 수 구분')
add('언어·추론','Qwen','중국',A,'B','Qwen3.8-27B Qwen3.8-27B-FP8 Qwen3.6-27B Qwen3.6-35B-A3B Qwen3.6-35B-A3B-FP8 Qwen3.5-27B Qwen3.5-35B-A3B Qwen3.5-9B Qwen3.5-4B Qwen3.5-0.8B Qwen3-0.6B Qwen3-1.7B Qwen3-8B Qwen3-4B-Instruct-2507')
add('언어·추론','Qwen','중국',C,'C','Qwen3.8-2.4T-A95B Qwen3.8-2.4T-A95B-FP8 Qwen3.8-Flash-Next Qwen3.8-Flash-Next-FP8')
add('언어·추론','Qwen','중국',U,G,'Qwen3-4B Qwen3-14B Qwen3-32B Qwen3-30B-A3B Qwen3-235B-A22B Qwen2.5-0.5B-Instruct Qwen2.5-1.5B-Instruct Qwen2.5-3B-Instruct Qwen2.5-7B-Instruct Qwen2.5-14B-Instruct Qwen2.5-32B-Instruct Qwen2.5-72B-Instruct',status=R,note='Qwen2.5 일부 크기 자체/연구 약관; 동일 계열이라고 일괄 분류 금지')
add('코딩','Qwen','중국',A,'B','Qwen3-Coder-Next Qwen3-Coder-30B-A3B-Instruct Qwen2.5-Coder-7B-Instruct-GGUF Qwen2.5-Coder-1.5B-Instruct-GGUF')
add('코딩','Qwen','중국',U,G,'Qwen3-Coder-480B-A35B-Instruct Qwen2.5-Coder-0.5B-Instruct Qwen2.5-Coder-1.5B-Instruct Qwen2.5-Coder-3B-Instruct Qwen2.5-Coder-7B-Instruct Qwen2.5-Coder-14B-Instruct Qwen2.5-Coder-32B-Instruct',status=R)
add('언어·추론','deepseek-ai','중국',M,'B','DeepSeek-V4.1-Flash DeepSeek-V4.1-Flash-1017',src+'deepseek-ai/DeepSeek-V4.1-Flash/tree/main',V,'510 GB 저장소(각 V4.1 Flash 확인)')
add('언어·추론','deepseek-ai','중국',M,'B','DeepSeek-V4-Pro DeepSeek-V4-Flash DeepSeek-V4-Pro-0813 DeepSeek-V4-Flash-0731 DeepSeek-V3.2 DeepSeek-V3.2-Speciale')
add('언어·추론','deepseek-ai','중국',U,G,'DeepSeek-V4-Flash-Base DeepSeek-V4-Pro-Base DeepSeek-V4-Flash-Vision-Exp DeepSeek-V3.2-Exp DeepSeek-V3.2-Exp-Base DeepSeek-Math-V2')
add('언어·추론','deepseek-ai','중국',M,'B','DeepSeek-R1 DeepSeek-R1-0528 DeepSeek-R1-Zero DeepSeek-R1-Distill-Qwen-1.5B DeepSeek-R1-Distill-Qwen-7B DeepSeek-R1-Distill-Qwen-14B DeepSeek-R1-Distill-Qwen-32B DeepSeek-R1-0528-Qwen3-8B',status=R,note='증류 모델은 기반 모델의 조건도 점검')
add('언어·추론','deepseek-ai','중국',U,G,'DeepSeek-V3 DeepSeek-V3-0324 DeepSeek-R1-Distill-Llama-8B DeepSeek-R1-Distill-Llama-70B DeepSeek-V2 DeepSeek-V2-Lite-Chat',status=R)
add('코딩','deepseek-ai','중국',U,G,'deepseek-coder-6.7b-instruct deepseek-coder-33b-instruct DeepSeek-Coder-V2-Instruct DeepSeek-Coder-V2-Lite-Instruct',status=R)
add('언어·추론','moonshotai','중국',C,'C','Kimi-K3 Kimi-K3.1-Pro Kimi-K2.5 Kimi-K2.6 Kimi-K2.7-Code Kimi-K2-Instruct Kimi-K2-Base Kimi-K2-Instruct-0905 Kimi-K2-Thinking')
add('언어·추론','moonshotai','중국',U,G,'Moonlight-16B-A3B Moonlight-16B-A3B-Instruct Kimi-Linear-48B-A3B-Base Kimi-Linear-48B-A3B-Instruct Kimi-Dev-72B')
add('멀티모달','moonshotai','중국',U,G,'Kimi-VL-A3B-Instruct Kimi-VL-A3B-Thinking Kimi-VL-A3B-Thinking-2506')
add('언어·추론','zai-org','중국',M,'B','GLM-5.3-Flash',src+'zai-org/GLM-5.3-Flash/blob/main/LICENSE',V)
add('언어·추론','zai-org','중국',C,'C','GLM-5.3 GLM-5.3-BF16')
add('언어·추론','zai-org','중국',U,G,'GLM-5.3-Flash-BF16 GLM-5.2 GLM-5.2-FP8 GLM-5.1 GLM-5.1-FP8 GLM-5 GLM-5-FP8 GLM-4.7 GLM-4.7-Flash GLM-4.7-FP8')
add('멀티모달','zai-org','중국',U,G,'GLM-4.1V-9B-Thinking GLM-4.6V GLM-4.6V-Flash AutoGLM-Phone-9B AutoGLM-Phone-9B-Multilingual')
add('언어·추론','MiniMaxAI','중국','MiniMax Community','C','MiniMax-M3.1-Flash',src+'MiniMaxAI/MiniMax-M3.1-Flash',V,'모델카드 총 428B/활성 23B; 저장소 집계값과 다름')
add('언어·추론','MiniMaxAI','중국',U,G,'MiniMax-M3 MiniMax-M2.7 MiniMax-M2.5 MiniMax-M2.1 MiniMax-M2 MiniMax-Text-01',status=R)
add('언어·추론','mistralai','프랑스','Mistral Ecosystem Open-Weight','C','Mistral-Large-4-1T-A52B Mistral-Large-4-1T-A52B-NVFP4')
add('언어·추론','mistralai','프랑스',U,G,'Mistral-Medium-3.5-128B Mistral-Small-4-119B-2603 Mistral-Small-4-119B-2603-NVFP4 Mistral-Large-3-675B-Instruct-2512 Mistral-Large-3-675B-Instruct-2512-NVFP4 Ministral-3-3B-Instruct-2512 Ministral-3-8B-Instruct-2512 Ministral-3-14B-Instruct-2512 Ministral-3-3B-Reasoning-2512 Ministral-3-8B-Reasoning-2512 Ministral-3-14B-Reasoning-2512 Ministral-3-3B-Instruct-2512-ONNX')
add('언어·추론','mistralai','프랑스',A,'B','Mixtral-8x7B-Instruct-v0.1 Mistral-7B-Instruct-v0.1 Mistral-7B-Instruct-v0.2 Mistral-Small-3.1-24B-Instruct-2503')
add('언어·추론','mistralai','프랑스',U,G,'Mistral-7B-Instruct-v0.3 Mixtral-8x22B-Instruct-v0.1 Mistral-Nemo-Instruct-2407 Mistral-Small-3.2-24B-Instruct-2506',status=R)
add('코딩','mistralai','프랑스',U,G,'Devstral-Small-2-24B-Instruct-2512 Devstral-2-123B-Instruct-2512 Leanstral-2603 Leanstral-1.5-119B-A6B')
add('코딩','mistralai','프랑스',U,G,'Codestral-22B-v0.1 Devstral-Small-2505',status=R)
add('언어·추론','google','미국',A,'B','gemma-4-31B-it',src+'google/gemma-4-31B-it',V)
add('언어·추론','google','미국',A,'B','gemma-4-12B-it gemma-4-26B-A4B-it gemma-4-E2B-it gemma-4-E4B-it',source='https://ollama.com/library/gemma4',status=R)
add('언어·추론','google','미국','Gemma Terms','C','gemma-3-270m-it gemma-3-1b-it gemma-3-4b-it gemma-3-12b-it gemma-3-27b-it gemma-3n-E2B-it gemma-3n-E4B-it gemma-2-2b-it gemma-2-9b-it gemma-2-27b-it gemma-2b-it gemma-7b-it',status=R)
add('코딩','google','미국','Gemma Terms','C','codegemma-2b codegemma-7b-it',status=R)
add('언어·추론','meta-llama','미국','Llama Community License','C','Llama-4-Maverick-17B-128E-Instruct Llama-4-Scout-17B-16E-Instruct Llama-3.3-70B-Instruct Llama-3.1-70B-Instruct Llama-3.2-1B Llama-3.2-1B-Instruct Llama-3.2-3B Llama-3.2-3B-Instruct Meta-Llama-3-8B-Instruct Meta-Llama-3-70B-Instruct')
add('언어·추론','meta-llama','미국','Llama Community License','C','Llama-3.1-8B-Instruct Llama-3.1-405B-Instruct Llama-2-7b-chat-hf Llama-2-13b-chat-hf Llama-2-70b-chat-hf',status=R,note='일부 gated: 계정 및 약관 동의 필요')
add('멀티모달','meta-llama','미국','Llama Community License','C','Llama-3.2-11B-Vision-Instruct Llama-3.2-90B-Vision-Instruct')
add('언어·추론','openai','미국',A,'B','gpt-oss-20b gpt-oss-120b',src+'openai/models',I,'MXFP4 가중치 포함')
add('안전·분류','openai','미국',A,'B','gpt-oss-safeguard-20b gpt-oss-safeguard-120b')
add('언어·추론','thinkingmachines','미국',A,'B','Inkling-2-Mini',src+'thinkingmachines/Inkling-2-Mini',V)
add('언어·추론','thinkingmachines','미국',U,G,'Inkling-2-Small Inkling-Small',source='https://github.com/MakanFar/open-weight-llm-tracker',status=R)
add('언어·추론','Amazon-FMR','미국','Amazon Ergo Open Weight License','C','Ergo',src+'Amazon-FMR/Ergo',V)
add('언어·추론','nvidia','미국',C,'C','NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16 NVIDIA-Nemotron-3-Ultra-550B-A55B-NVFP4 NVIDIA-Nemotron-3-Ultra-550B-A55B-Base-BF16 NVIDIA-Nemotron-3-Super-120B-A12B-BF16 NVIDIA-Nemotron-3-Super-120B-A12B-FP8 NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 NVIDIA-Nemotron-3-Nano-4B-GGUF',src+'collections/nvidia/nvidia-nemotron-v3')
add('언어·추론','nvidia','미국',U,G,'NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Base-BF16',src+'collections/nvidia/nvidia-nemotron-v3')
add('멀티모달','nvidia','미국',U,G,'Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16',src+'collections/nvidia/nvidia-nemotron-v3')
add('언어·추론','ibm-granite','미국',A,'B','granite-4.2-30b granite-4.2-8b granite-4.2-3b granite-4.2-30b-GGUF granite-4.2-8b-GGUF granite-4.2-3b-GGUF',src+'collections/ibm-granite/granite-42-language-models')
add('언어·추론','microsoft','미국',M,'B','Phi-3-mini-4k-instruct Phi-3-mini-128k-instruct Phi-3.5-mini-instruct Phi-3.5-MoE-instruct phi-4 Phi-4-mini-instruct Phi-4-reasoning Phi-4-reasoning-plus',status=R)
add('멀티모달','microsoft','미국',U,G,'Phi-4-multimodal-instruct Phi-3.5-vision-instruct',status=R)
add('언어·추론','openbmb','중국',A,'B','MiniCPM5-15B-A2.5B',src+'openbmb/MiniCPM5-15B-A2.5B',V)
add('언어·추론','openbmb','중국',U,G,'MiniCPM4-8B MiniCPM4-0.5B MiniCPM3-4B',status=R)
add('멀티모달','openbmb','중국',U,G,'MiniCPM-V-2_6 MiniCPM-o-2_6 MiniCPM-V-4_5',status=R)
# Open training artifacts
add('언어·추론','allenai','미국',A,'A 후보','olmicro-275m-base olmicro-450m-base olmicro-810m-base olmicro-1.4b-base olmicro-2.7b-base',src+'collections/allenai/olmicro',I,'전체 학습 상태와 중간 체크포인트 공개; OSI 독립 심사 여부 별도')
add('언어·추론','allenai','미국',A,'A 후보','Olmo-3-1125-32B Olmo-3-32B-Think Olmo-3-1025-7B Olmo-3-7B-Think',src+'allenai/collections',I,'학습 데이터와 학습 코드 공개 계열')
add('언어·추론','EleutherAI','미국',A,'A 후보','pythia-70m pythia-160m pythia-410m pythia-1b pythia-1.4b pythia-2.8b pythia-6.9b pythia-12b',source='https://osai-index.eu/database/',status=R,note='학습 데이터·중간 체크포인트 공개 계열')
add('언어·추론','HuggingFaceTB','프랑스·국제',A,'A 후보','SmolLM3-3B SmolLM3-3B-Base SmolLM2-135M-Instruct SmolLM2-360M-Instruct SmolLM2-1.7B-Instruct',source='https://osai-index.eu/database/',status=R,note='학습 재현성은 개별 모델 확인')
add('언어·추론','swiss-ai','스위스',A,'A 후보','Apertus-8B-2509 Apertus-70B-2509 Apertus-8B-Instruct-2509 Apertus-70B-Instruct-2509',source='https://osai-index.eu/database/',status=R)
add('언어·추론','LLM360','국제',A,'A 후보','Amber CrystalCoder K2-V2-Instruct',source='https://osai-index.eu/database/',status=R)
add('코딩','bigcode','국제','BigCode OpenRAIL-M','C','starcoder starcoder2-3b starcoder2-7b starcoder2-15b santacoder',source='https://osai-index.eu/database/',status=R)
add('언어·추론','bigscience','국제','BigScience RAIL','C','bloom bloomz bloom-560m bloom-1b7 bloom-3b bloom-7b1',source='https://osai-index.eu/database/',status=R)
# Other global families / historical; intentionally flagged pending.
for org,region,ids in [
 ('tiiuae','UAE','falcon-7b-instruct falcon-40b-instruct falcon-180B-chat Falcon3-1B-Instruct Falcon3-3B-Instruct Falcon3-7B-Instruct Falcon3-10B-Instruct'),
 ('01-ai','중국','Yi-6B-Chat Yi-34B-Chat Yi-1.5-9B-Chat Yi-1.5-34B-Chat'),
 ('internlm','중국','internlm2_5-7b-chat internlm2_5-20b-chat internlm3-8b-instruct'),
 ('CohereForAI','캐나다','c4ai-command-r-v01 c4ai-command-r-plus c4ai-command-a-03-2025 aya-23-8B aya-23-35B'),
 ('ai21labs','이스라엘','AI21-Jamba-1.5-Mini AI21-Jamba-1.5-Large'),
 ('RWKV','중국·국제','RWKV-4-World-7B-v1 RWKV-x060-World-1B6-v2.1'),
 ('state-spaces','미국','mamba-130m-hf mamba-370m-hf mamba-1.4b-hf mamba-2.8b-hf'),
 ('apple','미국','OpenELM-270M-Instruct OpenELM-450M-Instruct OpenELM-1_1B-Instruct OpenELM-3B-Instruct'),
 ('TinyLlama','국제','TinyLlama-1.1B-Chat-v1.0'),
 ('HuggingFaceH4','프랑스·국제','zephyr-7b-beta'),
 ('NousResearch','미국·국제','Hermes-3-Llama-3.1-8B Hermes-3-Llama-3.1-70B Hermes-3-Llama-3.1-405B'),
 ('allenai','미국','OLMo-2-1124-7B-Instruct OLMo-2-1124-13B-Instruct OLMo-2-0325-32B-Instruct'),
 ('google','미국','flan-t5-small flan-t5-base flan-t5-large flan-t5-xl flan-t5-xxl'),
 ('openai-community','미국·국제','gpt2 gpt2-medium gpt2-large gpt2-xl'),
 ('UTTER-project','EU','EuroLLM-9B-Instruct EuroLLM-22B-2512'),
 ('OpenLLM-France','프랑스','Lucie-7B'),
 ('openGPT-X','독일','Teuken-7B-instruct-commercial-v0.4'),
 ('tokyotech-llm','일본','Llama-3.1-Swallow-8B-Instruct-v0.3'),
 ('sarashina','일본','sarashina2.2-3b-instruct-v0.1'),
 ('XiaomiMiMo','중국','MiMo-V2.6-Pro MiMo-V2.6-Flash'),
 ('meituan-longcat','중국','LongCat-2.5'),
 ('stepfun-ai','중국','Step-5-Preview'),
 ('baidu','중국','ERNIE-5.5-Flash-Base'),
 ('Tencent-Hunyuan','중국','Hy4-base'),
 ('arcee-ai','미국','Trinity-Large-Thinking'),
 ]:
 add('언어·추론',org,region,U,G,ids,status=R)
# Korea
add('한국어 LLM','LGAI-EXAONE','한국',A,'B','K-EXAONE-2.0-750B-A37B',src+'LGAI-EXAONE/K-EXAONE-2.0-750B-A37B/blob/main/LICENSE',V)
add('한국어 LLM','LGAI-EXAONE','한국',U,G,'K-EXAONE-2.0-750B-A37B-FP8 K-EXAONE-2.0-750B-A37B-NVFP4 K-EXAONE-2.0-750B-A37B-DSpark K-EXAONE-236B-A23B K-EXAONE-236B-A23B-FP8 K-EXAONE-236B-A23B-GGUF EXAONE-4.0-1.2B EXAONE-4.0-32B EXAONE-4.0.1-32B EXAONE-Deep-2.4B EXAONE-Deep-7.8B EXAONE-Deep-32B EXAONE-3.5-2.4B-Instruct EXAONE-3.5-7.8B-Instruct EXAONE-3.5-32B-Instruct EXAONE-4.0-1.2B-GGUF',note='K-EXAONE과 EXAONE 라이선스가 다를 수 있음')
add('멀티모달','LGAI-EXAONE','한국',U,G,'EXAONE-4.5-33B EXAONE-4.5-33B-FP8 EXAONE-4.5-33B-GGUF',note='상업용 제한 여부 원문 확인 필수')
add('한국어 LLM','skt','한국',A,'B','A.X-K2 A.X-K1',source='https://sktelecom.github.io/project/axllm/',status=V)
add('한국어 LLM','skt','한국',U,G,'A.X-K2-GGUF A.X-K2-NVFP4 A.X-4.0 A.X-4.0-Light A.X-3.1 A.X-3.1-Light ko-gpt-trinity-1.2B-v0.5 kogpt2-base-v2')
add('한국어 LLM','naver-hyperclovax','한국','HyperCLOVA X SEED','C','HyperCLOVAX-SEED-Think-32B',src+'naver-hyperclovax/HyperCLOVAX-SEED-Think-32B/blob/main/LICENSE',V)
add('한국어 LLM','naver-hyperclovax','한국','HyperCLOVA X SEED','C','HyperCLOVAX-SEED-Think-14B HyperCLOVAX-SEED-Text-Instruct-1.5B HyperCLOVAX-SEED-Text-Instruct-0.5B HyperCLOVAX-SEED-Vision-Instruct-3B HyperCLOVAX-SEED-Omni-8B')
add('한국어 LLM','upstage','한국','Upstage Solar License','C','Solar-Open2-250B',src+'upstage/Solar-Open2-250B/tree/main',V,'501 GB / 94개 safetensors 조각')
add('한국어 LLM','upstage','한국',U,G,'Solar-Open-100B TinySolar-187m-4k TinySolar-111m-4k SOLAR-10.7B-v1.0 SOLAR-10.7B-Instruct-v1.0 solar-pro-preview-instruct TinySolar-248m-4k-code-instruct')
add('한국어 LLM','kakaocorp','한국','Kanana License','C','kanana-2-30b-a3b-instruct',src+'kakaocorp/kanana-2-30b-a3b-instruct',V)
add('한국어 LLM','kakaocorp','한국',U,G,'kanana-2-30b-a3b-base kanana-2-30b-a3b-thinking kanana-2-30b-a3b-base-2601 kanana-2-30b-a3b-instruct-2601 kanana-2-30b-a3b-thinking-2601 kanana-2-1.3b-instruct kanana-2-1.3b-base kanana-2-3b-instruct kanana-2-3b-base kanana-1.5-15.7b-a3b-instruct kanana-1.5-15.7b-a3b-base kanana-1.5-8b-base kanana-1.5-2.1b-instruct-2505 kanana-1.5-v-3b-instruct')
# Image / video
add('이미지 생성','black-forest-labs','독일',A,'B','FLUX.1-schnell FLUX.2-klein-4B FLUX.2-klein-base-4B',src+'collections/black-forest-labs/flux2')
add('이미지 생성','black-forest-labs','독일','FLUX 비상업용 계열','D','FLUX.1-dev FLUX.1-Fill-dev FLUX.1-Kontext-dev FLUX.1-Krea-dev FLUX.1-Redux-dev FLUX.2-dev FLUX.2-klein-9B FLUX.2-klein-base-9B',note='출력물 권리와 모델 운영 권리를 구분; 상업용 별도 라이선스 확인')
add('이미지 생성','black-forest-labs','독일',U,G,'flux-3-image-klein flux-3-image-klein-base flux-3-image-klein-comfy')
add('이미지 생성','Qwen','중국',U,G,'Qwen-Image-2.1 Qwen-Image-2.1-Turbo Qwen-Image-2.1-PE-I2I Qwen-Image-2.1-PE-T2I')
add('이미지 생성','Qwen','중국',U,G,'Qwen-Image Qwen-Image-Edit Qwen-Image-Edit-2511',status=R)
add('이미지 생성','zai-org','중국',U,G,'GLM-Image')
add('이미지 생성','stabilityai','영국·미국','Stability AI Community License','C','stable-diffusion-3.5-large stable-diffusion-3.5-large-turbo stable-diffusion-3.5-medium stable-diffusion-3-medium-diffusers',status=R)
add('이미지 생성','stabilityai','영국·미국','OpenRAIL 계열','C','stable-diffusion-xl-base-1.0 stable-diffusion-xl-refiner-1.0 sd-turbo sdxl-turbo stable-diffusion-2-1',status=R)
add('이미지 생성','stable-diffusion-v1-5','국제','CreativeML OpenRAIL-M','C','stable-diffusion-v1-5',status=R)
add('이미지 생성','Tongyi-MAI','중국',U,G,'Z-Image-Turbo Z-Image',status=R)
add('이미지 생성','PixArt-alpha','중국·국제',U,G,'PixArt-XL-2-1024-MS PixArt-Sigma-XL-2-1024-MS',status=R)
add('이미지 생성','Efficient-Large-Model','국제',U,G,'Sana_1600M_1024px_diffusers Sana_600M_1024px_diffusers',status=R)
add('이미지 생성','Tencent-Hunyuan','중국',U,G,'HunyuanDiT HunyuanImage-2.1',status=R)
add('영상 생성','Wan-AI','중국',A,'B','Wan2.2-TI2V-5B',src+'Wan-AI/Wan2.2-TI2V-5B',V)
add('영상 생성','Wan-AI','중국',A,'B','Wan2.2-T2V-A14B Wan2.2-I2V-A14B Wan2.1-T2V-1.3B Wan2.1-T2V-14B Wan2.1-I2V-14B-720P Wan2.1-I2V-14B-480P',source='https://avenvote.com/open-weight/video',status=R)
add('영상 생성','Lightricks','이스라엘','LTX-2 Community','C','LTX-2',src+'Lightricks/LTX-2',V)
add('영상 생성','Lightricks','이스라엘','LTX 계열 자체 약관','C','LTX-2.5 LTX-2.3 LTX-Video',source='https://avenvote.com/open-weight/video',status=R)
add('영상 생성','tencent','중국','Tencent Hunyuan Community','C','HunyuanVideo HunyuanVideo-I2V HunyuanVideo-1.5',source='https://huggingface.co/blog/video_gen',status=R)
add('영상 생성','THUDM','중국',A,'B','CogVideoX-2b',source='https://huggingface.co/blog/video_gen',status=R)
add('영상 생성','THUDM','중국','CogVideoX License','C','CogVideoX-5b CogVideoX-5b-I2V',source='https://huggingface.co/blog/video_gen',status=R)
add('영상 생성','genmo','미국',A,'B','mochi-1-preview',source='https://huggingface.co/blog/video_gen',status=R)
add('영상 생성','stabilityai','영국·미국',U,G,'stable-video-diffusion-img2vid-xt stable-video-diffusion-img2vid',status=R)
add('영상 생성','zai-org','중국',U,G,'SCAIL-2 SCAIL-Preview')
# Audio and music
add('음성 인식','openai','미국',M,'B','whisper-tiny whisper-base whisper-small whisper-medium whisper-large whisper-large-v2 whisper-large-v3 whisper-large-v3-turbo')
add('음성 인식','Qwen','중국',U,G,'Qwen3-ASR-0.6B Qwen3-ASR-1.7B Qwen3-ASR-0.6B-hf Qwen3-ASR-1.7B-hf')
add('음성 인식','zai-org','중국',U,G,'GLM-ASR-Nano-2512')
add('음성 인식','mistralai','프랑스',U,G,'Voxtral-Mini-4B-Realtime-Arabic')
add('음성 인식','mistralai','프랑스',U,G,'Voxtral-Mini-3B-2507 Voxtral-Small-24B-2507 Voxtral-Mini-4B-Realtime-2602',status=R)
add('음성 인식','nvidia','미국',U,G,'parakeet-tdt-0.6b-v2 parakeet-tdt-0.6b-v3 canary-1b canary-qwen-2.5b',status=R)
add('음성 합성','Qwen','중국',U,G,'Qwen3-TTS-12Hz-1.7B-CustomVoice Qwen3-TTS-12Hz-1.7B-Base Qwen3-TTS-12Hz-1.7B-VoiceDesign Qwen3-TTS-12Hz-0.6B-Base Qwen3-TTS-12Hz-0.6B-CustomVoice',src+'models?pipeline_tag=text-to-speech&sort=downloads')
add('음성 합성','hexgrad','국제',A,'B','Kokoro-82M',src+'models?pipeline_tag=text-to-speech&sort=downloads')
add('음성 합성','ResembleAI','캐나다',M,'B','chatterbox',src+'models?pipeline_tag=text-to-speech&sort=downloads')
add('음성 합성','coqui','독일','Coqui Public Model License','C','XTTS-v2',src+'models?pipeline_tag=text-to-speech&sort=downloads',I,'상업 이용에 추가 조건')
add('음성 합성','SWivid','국제','CC-BY-NC-4.0','D','F5-TTS',src+'models?pipeline_tag=text-to-speech&sort=downloads')
add('음성 합성','openbmb','중국',U,G,'VoxCPM2',src+'models?pipeline_tag=text-to-speech&sort=downloads')
add('음성 합성','k2-fsa','국제',U,G,'OmniVoice',src+'models?pipeline_tag=text-to-speech&sort=downloads')
add('음성 합성','Zyphra','미국',U,G,'ZONOS3-Mini',src+'models?pipeline_tag=text-to-speech&sort=downloads')
add('음성 합성','microsoft','미국',U,G,'VibeVoice-Realtime-0.5B speecht5_tts',src+'collections/mrtoots/gen-audio-spaces')
add('음성 합성','zai-org','중국',U,G,'GLM-TTS')
add('음성 합성','moonshotai','중국',U,G,'Kimi-Audio-7B Kimi-Audio-7B-Instruct')
add('음성 합성','skt','한국',U,G,'A.X-K2-ALM')
add('음악·소리','facebook','미국','CC-BY-NC-4.0','D','musicgen-small musicgen-medium musicgen-large musicgen-melody audiogen-medium',status=R)
add('음악·소리','stabilityai','영국·미국',U,G,'stable-audio-open-1.0 stable-audio-open-small',status=R)
add('음악·소리','ACE-Step','중국·국제',U,G,'ACE-Step-v1-3.5B ACE-Step-v1.5',status=R)
add('음악·소리','cvssp','영국',U,G,'audioldm2 audioldm2-music',status=R)
# Embedding, OCR, perception
add('임베딩·검색','Qwen','중국',A,'B','Qwen3-Embedding-0.6B Qwen3-Embedding-8B')
add('임베딩·검색','Qwen','중국',U,G,'Qwen3-Embedding-4B Qwen3-Reranker-0.6B Qwen3-Reranker-4B Qwen3-Reranker-8B',status=R)
for org,region,ids in [('BAAI','중국','bge-m3 bge-small-en-v1.5 bge-base-en-v1.5 bge-large-en-v1.5 bge-reranker-base bge-reranker-large bge-reranker-v2-m3'),('nomic-ai','미국','nomic-embed-text-v1 nomic-embed-text-v1.5 nomic-embed-text-v2-moe'),('sentence-transformers','국제','all-MiniLM-L6-v2 all-mpnet-base-v2 paraphrase-multilingual-MiniLM-L12-v2'),('intfloat','국제','e5-small-v2 e5-base-v2 e5-large-v2 multilingual-e5-large multilingual-e5-base multilingual-e5-small'),('Snowflake','미국','snowflake-arctic-embed-l-v2.0 snowflake-arctic-embed-m-v2.0'),('Alibaba-NLP','중국','gte-Qwen2-1.5B-instruct gte-large-en-v1.5 gte-multilingual-reranker-base'),('jinaai','독일','jina-embeddings-v2-base-en jina-embeddings-v2-base-code jina-embeddings-v3'),('voyageai','미국','voyage-4-nano')]:
 add('임베딩·검색',org,region,U,G,ids,source='https://huggingface.co/docs/text-embeddings-inference/en/supported_models',status=R)
add('임베딩·검색','mistralai','프랑스',U,G,'Mistral-Multimodal-Embed-1B')
add('임베딩·검색','kakaocorp','한국',U,G,'kanana-2-1.3b-embedding kanana-2-3b-embedding kanana-nano-2.1b-embedding')
add('OCR·문서','deepseek-ai','중국',U,G,'DeepSeek-OCR DeepSeek-OCR-2')
add('OCR·문서','zai-org','중국',U,G,'GLM-OCR')
add('OCR·문서','PaddlePaddle','중국',U,G,'PaddleOCR-VL-1.8',src+'models')
add('OCR·문서','ibm-granite','미국',U,G,'granite-docling-v2-2b',src+'models')
add('OCR·문서','allenai','미국',U,G,'olmOCR-7B-0225-preview olmOCR-2-7B-1025',status=R)
add('OCR·문서','stepfun-ai','중국',U,G,'GOT-OCR2_0',status=R)
add('OCR·문서','rednote-hilab','중국',U,G,'dots.ocr',status=R)
add('OCR·문서','opendatalab','중국',U,G,'MinerU2.5-2509-1.2B',status=R)
add('멀티모달','Qwen','중국',U,G,'Qwen2-VL-2B-Instruct Qwen3-VL-8B-Instruct')
add('멀티모달','Qwen','중국',U,G,'Qwen2.5-VL-3B-Instruct Qwen2.5-VL-7B-Instruct Qwen2.5-VL-72B-Instruct Qwen3-VL-2B-Instruct Qwen3-VL-4B-Instruct Qwen3-VL-32B-Instruct Qwen3-VL-30B-A3B-Instruct Qwen3-Omni-30B-A3B-Instruct',status=R)
add('멀티모달','llava-hf','국제',U,G,'llava-1.5-7b-hf llava-1.5-13b-hf llava-v1.6-mistral-7b-hf',status=R)
add('멀티모달','OpenGVLab','중국',U,G,'InternVL2_5-8B InternVL3-8B',status=R)
add('멀티모달','allenai','미국',U,G,'Molmo-7B-D-0924 Molmo-7B-O-0924 Molmo-72B-0924',status=R)
add('비전·인식','openai','미국',U,G,'clip-vit-base-patch32 clip-vit-large-patch14')
add('비전·인식','facebook','미국',U,G,'sam-vit-base sam-vit-large sam-vit-huge dinov2-base dinov2-large detr-resnet-50',status=R)
add('비전·인식','google','미국',U,G,'vit-base-patch16-224 siglip-base-patch16-224 siglip2-base-patch16-224',status=R)
add('비전·인식','IDEA-Research','중국',U,G,'grounding-dino-base grounding-dino-tiny',status=R)
add('비전·인식','depth-anything','국제',U,G,'Depth-Anything-V2-Small-hf Depth-Anything-V2-Base-hf Depth-Anything-V2-Large-hf',status=R)
# 3D and robotics
add('3D 생성','microsoft','미국',M,'B','TRELLIS-image-large TRELLIS.2-4B',source='https://huggingface.co/buckets/huggingface/skills/tree/skills/huggingface-spaces/references/3d-models.md',status=I)
add('3D 생성','openai','미국',U,G,'shap-e shap-e-img2img')
add('3D 생성','stabilityai','영국·미국',U,G,'TripoSR stable-fast-3d stable-point-aware-3d',source='https://huggingface.co/buckets/huggingface/skills/tree/skills/huggingface-spaces/references/3d-models.md',status=R)
add('3D 생성','tencent','중국',U,G,'Hunyuan3D-2 Hunyuan3D-2.1',status=R)
add('로봇·행동','black-forest-labs','독일',U,G,'flux-3-action-base flux-3-action-droid flux-3-action-so101')
add('로봇·행동','lerobot','국제',U,G,'smolvla_base pi0 pi0fast',status=R)
# registry & notes
assert len({r[6] for r in rows})==len(rows),[x for x,c in collections.Counter(r[6] for r in rows).items() if c>1]
headers=['분야','지역','공개 조직','모델명','공개 등급','가중치 라이선스','HF 모델 ID','가중치 파일 목록','모델 카드','전체 다운로드 명령','검증 수준','출처 URL','비고']
with open('/mnt/data/local_ai_models_2026-12-05.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(headers);w.writerows(rows)
print('rows',len(rows),'publishers',len({r[2] for r in rows}), 'statuses',collections.Counter(r[10] for r in rows),'cats',collections.Counter(r[0] for r in rows))
