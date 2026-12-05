# 개발기

## 2026-12-05 / 1차 로컬 AI 모델 조사 및 보존

원래 요구는 현존하는 로컬 AI를 오픈소스/오픈웨이트 등 공개 수준과 실제 가중치 경로에 따라 분류하는 것이었다. 공개 모델 저장소는 개인 파생본·양자화가 대량 존재하므로 제작사 계열 중심의 유한한 스냅샷과 전체 조회용 인덱스를 나눴다. 조사 중 공식 카드, 공개 목록, 개별 재확인 후보의 증거 수준을 구분했고 URL이 존재한다는 사실과 가중치 바이너리를 실제로 다운로드할 수 있다는 사실을 구별했다. 결과는 595개 행과 직접 파일 링크 234개, 조직 88개다. 원본 CSV, XLSX 및 당시 생성/갱신 스크립트 세 개를 그대로 보존하였다. 로컬 git hash-object와 원격 blob SHA가 여섯 파일 모두 일치함을 확인했다. 전체 후보의 네트워크 재확인 및 바이너리 다운로드 테스트는 미수행이다.

## 2026-12-05 / 아카이브 초기 구축

빈 저장소에 최초 README와 원본 데이터를 등록했다. main 원본 자료 커밋은 db51c2baeb43bc09a2443786cc4a0d3262c89776이다. Next.js App Router의 static export를 선택한 이유는 데이터 변경이 적은 읽기 중심 조사 아카이브에 별도의 데이터베이스나 런타임 API가 필요하지 않기 때문이다. csv-parse를 사용해 BOM, 인용 및 쉼표를 올바르게 처리하고, 빌드 시 CSV를 모델 및 가중치 레코드로 변환한다. 화면은 검색, 분야/조직/등급/지역/검증 필터, 정렬, 페이지네이션, 상세 레코드, 명령 복사, 원본 다운로드를 제공한다. 후보 상태가 확인 상태처럼 보이지 않도록 직접 노출한다. 디자인은 21st.dev Origin UI Table(98)에서 가져온 표 primitive를 절제된 선과 활자로 재구성했으며 21st.dev Wensity Data Table(31861)의 검색/필터/페이지네이션 구조를 참고했다. 과도한 장식, 외부 폰트 요청 및 광고성 문구는 사용하지 않는다.

## 배포 및 접근 통제 설계

Cloudflare Access의 기존 Google IdP와 One-time PIN IdP를 재사용한다. 각각 별도 이메일 Include + login_method Require 정책을 만들었다. 해당 앱 세션은 12시간, App Launcher 미표시, WARP 인증 및 preflight 우회 비활성화로 설정했다. 로그인 이메일과 인증 설정값은 소스에 하드코딩하지 않는다. Cloudflare Pages Git 연동으로 main 기반 static export를 빌드하고 preview 자동 배포는 비활성화한다. GitHub Actions는 사용하지 않는다. Access만 신뢰하는 대신 Pages advanced-mode Worker를 모든 경로에 적용하고 정확한 hostname, HTTPS, JWT 서명·issuer·audience·만료·허용 이메일을 검사한다. 환경 변수가 빠졌거나 검증이 실패하면 정적 파일도 반환하지 않는다. 원본 다운로드 및 Next.js 자산 역시 동일 경로로 보호한다. 다른 Pages 호스트에는 404를 반환한다.

실제 로그인 시험과 배포 상태 확인은 후속 기록에 별도 기재한다. 공개 모델 자료를 저장하는 GitHub 저장소 자체의 접근 권한과 웹사이트 Access 권한은 서로 다르다. 데이터 저장소에 비밀값이나 로그인 정책 원문을 넣지 않는다.

## 2026-12-06 KST / Cloudflare 프로덕션 검증

- 소스 커밋: 0cda6038436e4ec03e5cc14ab8236e1760cec5c0. 최초 production deployment: 0642ba4c-a1dc-4298-8a42-cabca3653cb4. Cloudflare 로그에서 2026-12-05 15:04:26 UTC deploy success를 확인했다.
- Node 22 / Next.js 16.5.0, TypeScript 검사 및 정적 생성 성공. 접근제어 Node 테스트 2/2 통과(대체 hostname 및 JWT 누락 거절, RSA 서명/issuer/audience/만료/email 검증). 595개 모델·234개 파일 레코드 출력, advanced-mode Worker 컴파일 및 _routes.json 포함 정적 자산 30개 배포 성공. 단독 npm run typecheck는 미실행이나 Next production build 내 TypeScript 검사는 성공했다.
- Pages의 소스는 이 GitHub 저장소 main. production_deployments_enabled=true, preview_deployment_setting=none, pr_comments_enabled=false. Actions 없이 Cloudflare 자체 빌드로 npm test && npm run build, output out, fail_open=false를 적용했다.
- Cloudflare Access 앱 및 정확히 두 개의 Allow 정책을 API 재조회하여 확인했다. 각 이메일과 해당 인증 수단의 AND 조건이며 다른 인증 수단과 이메일의 교차 허용 정책은 없다. 추가로 Worker는 해당 앱 JWT와 런타임 허용 이메일을 재검증한다. 계정 주소·환경변수 값은 이 개발기에 저장하지 않는다.
- 지정 호스트의 proxied CNAME 생성 후 TLS validation pending이 발생했다. Pages HTTP 인증서 검증 관련 공식 문서(https://developers.cloudflare.com/pages/configuration/debugging-pages/)를 참고했다. archive 호스트의 /.well-known/acme-challenge/*에 한정한 별도 Access bypass를 구성했다. 모델 데이터, 페이지, 다운로드, JS 등의 실제 서비스 경로에는 적용하지 않으며 앱 Worker의 fail-closed 검증도 제거하지 않았다. API 재시도 직후 일시적 verification error를 반환했지만 재조회에서 hostname verification=active, TLS validation=active, domain status=active를 확인했다. 전체 Access 정책을 해제하지 않았다.
- 브라우저 로그인과 실제 HTTP E2E 시험은 도구 환경의 DNS/웹 접근 제약으로 완료하지 못했다. 로그인 성공 및 외부 요청 차단 실측은 별도 확인이 필요하다. 대체 호스트 차단은 코드 및 빌드 내 단위 테스트로 검증했다. GitHub 저장소는 작업 전후 공개 상태이고, 웹사이트 접근통제와 GitHub 소스 접근통제는 구별된다.
- 이 기록 커밋은 main push 이벤트의 자동 배포를 확인하기 위한 실제 문서 변경이기도 하다.

## 2026-12-06 KST / 시스템 라이트·다크 모드 자동 감지

기존 스타일시트는 html의 color-scheme을 light로 고정하고 표 hover·선택 배경, 검증 상태 색상, 상세 패널 오버레이와 그림자를 하드코딩하고 있었다. 사용자 요청에 따라 운영체제/브라우저의 색상 선호도를 페이지 전역에서 자동 추종하도록 바꿨다.

- CSS `prefers-color-scheme: dark` 미디어 쿼리와 `color-scheme: light dark`를 적용했다. 첫 렌더부터 브라우저가 적합한 테마를 선택하고, 시스템 설정 변경도 새로고침 없이 CSS가 반영한다. 별도 토글, 테마 상태 JS, localStorage 및 신규 라이브러리는 사용하지 않는다.
- 기존 아이보리·먹색 라이트 에디토리얼 팔레트를 유지하고, 다크 모드는 저채도의 검은 종이색·밝은 활자·절제된 테라코타 강조색으로 구성했다. 표 선택 및 hover, 상태 표시, 검색/선택 입력, 상세 패널, 그림자와 오버레이를 공통 CSS 변수에 연결했다. 기본 입력 UI, placeholder, 텍스트 선택, 키보드 focus-visible도 테마에 맞춘다.
- 두 팔레트의 WCAG 상대휘도 대비 계산을 수행했다. 기존 라이트 보조 글자가 hover 배경에서 4.495:1로 기준에 근소하게 미달하여 #696860으로 조정했다. 수정 후 본문·보조·강조·상태 색상은 종이 및 hover 배경에서 모두 4.5:1 이상이며 입력 경계는 3:1 이상이다. 동일 조건을 `tests/theme.test.mjs`에 등록하여 Cloudflare의 기존 npm test 빌드 단계에서 회귀 검사하도록 구성했다.
- 이번 변경은 CSS와 테스트, 개발기로 한정한다. 조사 데이터, 21st.dev 표 구조, 접근 정책, JWT 검증, 도메인 및 배포 설정은 변경하지 않았다. 브라우저의 실제 테마 전환 육안 검증은 미수행이다. npm test 및 Next.js 빌드의 실제 결과는 배포 상태 확인 시 별도로 확인한다. 독립 npm run typecheck는 실행하지 않았으며 Next.js build 내 타입 검사로 확인한다.
