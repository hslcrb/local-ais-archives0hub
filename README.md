# Local AI Archives

2026-12-05 로컬 AI 모델 조사 자료의 보존 및 검색용 레지스트리. 모델 파일 자체를 호스팅하지 않으며 가중치 다운로드 주소, 라이선스, 출처 및 검증 상태를 관리한다.

## 자료

| 경로 | 설명 |
|---|---|
| data/local_ai_models_2026-12-05.csv | 모델 및 체크포인트 595개 |
| data/local_ai_direct_weight_files.csv | 직접 파일 주소 234개 |
| data/local_ai_model_registry_2026-12-05.xlsx | 원본 통합 워크북 |
| scripts/refresh_local_ai_registry.py | 공개 인덱스 갱신기 |
| scripts/build_local_catalog.py, scripts/finalize_catalog.py | 최초 생성 과정 원본 보존 |
| docs/research-2026-12-05.md | 조사 기준·한계 |
| docs/dev-history.md | 개발기 |

## 실행

Node 22 이상에서 npm install 후 npm run dev. npm test는 접근 제어의 부정/서명 테스트를 실행한다. npm run build는 Next.js static export 및 원본 다운로드 파일을 out에 구성한다.

Cloudflare Pages는 main 브랜치에서 npm run build, output directory out을 사용한다. 런타임 ACCESS_AUD, ACCESS_TEAM_DOMAIN, ACCESS_ALLOWED_EMAILS를 배포 환경에만 설정한다. production hostname은 archive.localais0archive.rhee.life만 허용하고 Pages 기본·preview 호스트에서는 콘텐츠를 제공하지 않는다. GitHub Actions는 사용하지 않는다. 실제 서비스 인증은 Cloudflare Access가 담당한다.

## 조사 주의사항

공식 카드/파일 확인 23개, 공식 목록 확인 259개, 개별 재확인 필요 313개. URL이 있다고 해서 파일 접근과 다운로드가 검증된 것은 아니다. A 후보는 OSI 인증이 아니며, 모델 이용 시 실제 라이선스를 확인해야 한다.

UI 출처: [Origin UI Table](https://21st.dev/@originui/components/table), [Wensity Data Table](https://21st.dev/@wensity/components/data-table). 원래 컴포넌트의 구조에 기반하여 자체 데이터 및 CSS를 적용했다.
