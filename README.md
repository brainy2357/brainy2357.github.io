# 세 번째 렌즈 — brainy2357.github.io

> AI와 나감이와 다시 걷는 기록

중도 시각장애인 최상민(@brainy2357)의 개인 블로그 정적 사이트입니다.
스크린리더(센스리더·NVDA·VoiceOver·TalkBack) 100% 최적화를 첫 기준으로 두고, 순수 시맨틱 HTML5 + 최소 CSS + 선택적 소형 JavaScript로만 만들었습니다. 광고·추적기·팝업·쿠키 배너·외부 폰트가 없습니다.

- 사이트 주소: https://brainy2357.github.io/
- 대표 문장: "아무 것도 하지 않으면, 아무 일도 일어나지 않는다."
- 운영자: 최상민 (GitHub @brainy2357)
- 현재 상태: GitHub Pages에서 공개 운영 중입니다. 발행 전 점검과 커밋·push는 운영자 승인 후에 진행합니다.

## 폴더 구조

```
brainy-blog/
├── .nojekyll                              GitHub Pages가 폴더·밑줄 파일을 그대로 제공
├── index.html                             홈: 브랜드 소개, 최신 글, 세 가지 이야기, 앱 요약
├── 404.html                               없는 주소 안내 페이지 (루트 절대 경로 사용)
├── favicon.ico                            브라우저 기본 파비콘 (16/32/48 멀티 사이즈)
├── posts/
│   ├── index.html                         글 목록 (카테고리별 이동 링크)
│   ├── 2026-12-25-third-lens-ep01.html    1편 정식 글 (세계관 편)
│   ├── 2026-12-26-brainy-cleaner-release.html 2편 정식 글 (Brainy Cleaner 공개, 새 글은 이 파일을 복사해 작성)
│   └── 2026-12-25-third-lens-template.html  예전 템플릿 주소 → 1편 정식 주소로 이동하는 안내 페이지
├── apps/index.html                        앱·도구 소개 (Brainy Cleaner, Brainy AI, 공지모아)
├── apps/brainy-cleaner/index.html          Brainy Cleaner 사용법과 내려받기 (새 버전 공개 때 버전·링크·용량 수정)
├── about/index.html                       소개: 최상민, 나감이, 접근성 선언, 이메일·GitHub 문의 창구
├── assets/
│   ├── style.css                          CSS 변수 기반 라이트/고대비 다크, 글자 크기, 스킵 링크, 초점
│   ├── a11y.js                            테마 전환, 글자 크기 3단계, aria-live 안내 (의존성 없음)
│   ├── favicon.svg                        세 번째 렌즈 파비콘 (SVG, 세 겹 렌즈 표식)
│   ├── favicon-16.png                     파비콘 16×16 PNG
│   ├── favicon-32.png                     파비콘 32×32 PNG
│   ├── apple-touch-icon.png               iOS 홈 화면 아이콘 (180×180)
│   └── og-image.png                       SNS 공유 미리보기 대표 이미지 (1200×630)
├── feed.xml                               Atom 피드 틀
├── sitemap.xml                            사이트맵 (검색엔진·AI 크롤러용)
├── robots.txt                             모든 크롤러 허용 + 사이트맵 위치
├── tools/check_site.py                    자동 점검 스크립트 (Python 표준 라이브러리만 사용)
├── accessibility-checklist.md             센스리더·NVDA·VoiceOver·TalkBack 검증 체크리스트
└── README.md                              이 문서
```

## 로컬에서 미리 보기

```
python3 -m http.server 8000 --directory brainy-blog
```

브라우저에서 `http://localhost:8000/`을 엽니다. GitHub Pages에 올리면 디렉터리 주소(`/posts/` 등)도 열리지만, 로컬에서는 `index.html`을 붙인 상대 경로로 이동합니다.

## 공유 미리보기·파비콘·문의 창구

- 모든 HTML 페이지의 `<head>`에 파비콘(`favicon.svg`, `favicon-32.png`, `favicon-16.png`, `apple-touch-icon.png`), Open Graph(`og:*`), Twitter Card(`twitter:*`) 메타 태그를 넣습니다. `tools/check_site.py`가 빠진 태그를 오류로 잡습니다.
- 공유 대표 이미지는 `assets/og-image.png`(1200×630) 하나를 모든 페이지가 함께 쓰며, `og:image`에는 절대 주소 `https://brainy2357.github.io/assets/og-image.png`를 적습니다.
- `og:url`은 그 페이지의 `canonical`과 같아야 합니다. 글 페이지는 `og:type`을 `article`로 하고 `article:published_time`·`article:modified_time`을 넣습니다.
- 접근성 문의 창구는 이메일 `brainy2357@gmail.com`과 GitHub Issues 두 가지를 나란히 안내합니다. 이메일은 `<a href="mailto:brainy2357@gmail.com">brainy2357@gmail.com</a>`처럼 주소를 그대로 보여 주어 스크린리더에서 읽기·복사·메일 앱 실행이 모두 쉽게 합니다.
- `brainy2357@gmail.com`은 운영자가 공개 문의 창구로 지정한 유일한 공개 이메일이며, `tools/check_site.py`의 개인정보 검사에서도 이 주소만 허용합니다. 그 밖의 개인 이메일은 계속 오류로 막습니다.

## 새 글 추가 절차

1. **최근 글 복사**
   최근 글 `posts/2026-12-26-brainy-cleaner-release.html`을 `posts/YYYY-MM-DD-영문-슬러그.html`로 복사합니다.
   예: `cp posts/2026-12-26-brainy-cleaner-release.html posts/2027-01-05-next-post.html`
2. **글 파일 고치기**
   - `<title>글 제목 - 세 번째 렌즈</title>`
   - `<meta name="description" content="...">` (한두 문장 요약)
   - `<link rel="canonical" href="https://brainy2357.github.io/posts/파일이름.html">`
   - Open Graph 태그: `og:type`은 `article`, `og:url`은 `canonical`과 같은 새 글 주소, `og:title`·`twitter:title`은 `<title>`과, `og:description`·`twitter:description`은 `description`과 같게 고치고, `article:published_time`·`article:modified_time`을 새 일시로 바꿉니다. 파비콘·`og:image`·`twitter:card` 줄은 그대로 둡니다.
   - `<h1>`, 날짜 `<time datetime="YYYY-MM-DD">`, 카테고리 링크(`index.html#cat-lens` 등)
   - 본문의 `[플레이스홀더: ...]`, `[확인 필요: ...]`를 모두 실제 내용으로 바꾸고, 템플릿 안내 상자(`<p class="notice">`)가 있으면 지웁니다. 공개 페이지에 대괄호 자리표시가 남으면 `check_site.py`가 오류로 잡습니다.
   - 제목 계층은 `h1` 하나 → `h2` → `h3` 순서를 지키고, 단계를 건너뛰지 않습니다.
3. **목록 반영**
   - `posts/index.html`: 해당 카테고리 목록에 글 카드 추가, 위쪽 개수 문구와 필터 링크의 `(n편)` 수정
   - `index.html`: "최신 글" 카드를 새 글로 바꾸고 "전체 글 목록 보기 (현재 n편)" 수정
4. **피드와 사이트맵 반영**
   - `feed.xml`: `<entry>` 추가, 맨 위 `<updated>` 날짜 수정
   - `sitemap.xml`: 새 글의 `<url>` 추가
5. **자동 점검**
   `python3 tools/check_site.py` → "모든 점검 통과" 확인. 오류가 있으면 고친 뒤 다시 실행합니다.
6. **발행**
   운영자 승인 후 커밋·push합니다. push 뒤 GitHub Actions(Pages) 빌드가 끝나면 실제 주소를 확인합니다.

## 글쓰기 문체 (운영자 문체 가이드 요약)

- 담백한 `~다.` 문어체. 인사말 없이 실제 장면·상황으로 바로 시작합니다.
- 짧은 속마음은 작은따옴표(`'...'`)로, 가족·지인 대화는 큰따옴표로 실제 말투 그대로 씁니다.
- 날짜·도구명·단축키·접근성 불편 사례를 구체적으로 적고, 결론과 행동을 분명히 씁니다.
- "놀라운 여정", "혁신적인 변화" 같은 미사여구와 자기자랑은 넣지 않습니다.
- 마무리는 교훈을 강요하지 않고 담백한 한 줄 다짐이나 궁금증으로 닫습니다.
- 원문 가이드: 워크스페이스 `documents/sangmin-style-guide.txt`, 자서전 《나의 동행, 세상과 마주 서다》(2025)
- 스크린리더 가독성을 위해 장식용 이모지, 장식선, 복잡한 표를 쓰지 않습니다.

## 5인 AI 협업 발행 방법

드라이브 `Brainy_작업실`의 `5인_AI_협업_가이드.txt`와 같은 역할 분담을 따릅니다.

| 담당 | 역할 |
|---|---|
| 피클 | 리서치·운영·드라이브 관리, 발행 일정, GitHub 공개 전 점검, 최종 검증 |
| Claude (유료) | 블로그·페이스북 메인 원고, 앱 코드 정리, GitHub README |
| ChatGPT (유료) | 기획·시각 자료, 기술·법률 내용 2차 확인 |
| Gemini | 구글 드라이브 문서 교차 확인, 긴 영상·최신 웹 자료 요약 |
| Muse (메타) | 페이스북 짧은 버전 각색, 오디오·요약 문서, 백그라운드 자료 추적 |

드라이브 `Brainy_작업실` 폴더 규칙:

- `01_아이디어`: 글·앱 아이디어 메모
- `02_리서치`: 조사 결과, 공식 링크, 비교 자료
- `03_원고초안`: AI가 쓴 초안과 수정본 — 파일명 `날짜_주제_단계_작성AI.txt` (예: `2027-01-05_세번째렌즈_초안_Claude.txt`)
- `04_발행완료`: 블로그·페이스북에 올린 최종본
- `05_앱_GitHub자료`: README 초안, 공개 체크리스트, 배포 안내문

발행 흐름:

1. `01_아이디어`에 주제를 적고, 피클이 `02_리서치`에 근거 자료를 모읍니다.
2. 작성 담당(보통 Claude)이 `03_원고초안`에 초안을 씁니다. 문체 가이드를 따르고, 확인하지 못한 사실은 "확인 필요"로 표시합니다.
3. 피클이 사실 확인·개인정보 점검·문체 점검을 거쳐 HTML로 옮기고 `tools/check_site.py`를 통과시킵니다.
4. 사람(최상민)이 최종 원고를 확인하고 발행을 승인합니다. 발행 후 최종본을 `04_발행완료`에 보관합니다.
5. Muse가 페이스북용 짧은 버전을 만들고, 피클이 올린 글 주소를 붙입니다.

지켜야 할 선:

- AI가 만든 초안도 운영자의 목소리로 읽혀야 합니다. 확인하지 못한 내용을 사실처럼 쓰지 않습니다.
- 개인정보(전화번호, 이메일, 상세 주소, 가족 정보, API 키, 개인 PC 경로)는 글과 저장소에 넣지 않습니다.
- AI가 임의로 push하지 않습니다. 커밋·push는 운영자가 승인할 때만, 검증 통과 후 진행합니다.

## 공개 전 체크리스트

- [ ] GitHub에 `brainy2357.github.io` 이름의 공개 저장소를 만든다 (운영자 승인 후)
- [ ] Settings → Pages → Source: `Deploy from a branch`, Branch: `main`, 폴더: `/(root)` 선택
- [ ] `.nojekyll` 파일이 저장소 루트에 있는지 확인
- [ ] `python3 tools/check_site.py` 결과 오류 0개 확인
- [ ] `accessibility-checklist.md`로 센스리더·NVDA·VoiceOver·TalkBack 실검증
- [ ] 모든 링크 클릭 확인 (GitHub 프로필, Atom 피드, 사이트맵, 404 페이지)
- [ ] **개인 이메일 비공개**: 커밋 작성자 이메일은 GitHub 비공개 주소(`293826273+brainy2357@users.noreply.github.com`)만 사용합니다. GitHub Settings → Emails → `Keep my email addresses private`가 켜져 있는지 확인합니다.
- [ ] 저장소·글 어디에도 개인 이메일 주소, 전화번호, 집 주소, API 키, 개인 PC 경로(`C:\Users\...`)가 없는지 검색합니다. (예외: 공개 접근성 문의 창구로 지정한 `brainy2357@gmail.com`만 허용)
- [ ] 커밋 이력 점검: `git log --format="%ae %ce" | sort -u` 로 비공개 주소만 나오는지 확인합니다. 다른 주소가 보이면 push 전에 이력을 고치거나 운영자와 상의합니다.
- [ ] 404 페이지, `robots.txt`, `sitemap.xml`, `feed.xml`의 주소가 `https://brainy2357.github.io/` 기준인지 확인
- [ ] 공개 직후 https://brainy2357.github.io/ , `/posts/`, `/apps/`, `/about/`, 없는 주소(404) 를 차례로 확인

## 갱신 기록

- 2026-12-25: 최초 틀 생성 (HTML 6개, CSS, JS, Atom 피드, 사이트맵, robots.txt, 자동 점검 스크립트, 체크리스트)
- 2026-12-26: 1편 「안경, 카메라, 그리고 AI — 나의 세 번째 렌즈」 정식 발행 (`posts/2026-12-25-third-lens-ep01.html`), 공지모아 1.3.0 정식 출시 반영, 공개 페이지 자리표시 검사 추가
- 2026-12-26: 파비콘(`favicon.svg`·PNG·`favicon.ico`·`apple-touch-icon.png`)과 공유 미리보기 이미지(`assets/og-image.png`), Open Graph·Twitter Card 메타 태그를 전 페이지에 추가. 공개 접근성 문의 창구 `brainy2357@gmail.com`을 바닥글·소개·앱·글 하단에 추가하고 `check_site.py` 검사를 보강
- 2026-12-26: Brainy Cleaner 0.1.2 소개 페이지(`apps/brainy-cleaner/index.html`) 추가, 앱과 도구·홈의 공개 상태 반영
- 2026-12-26: 2편 「시각장애인이 AI로 직접 만든 PC 정리 도구, Brainy Cleaner 공개」 정식 발행 (`posts/2026-12-26-brainy-cleaner-release.html`), 홈·글 목록·`feed.xml`·`sitemap.xml` 반영, Brainy Cleaner 소개 페이지에 2편 글 링크 추가
