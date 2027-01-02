# 세 번째 렌즈 — brainy2357.github.io

> AI와 나감이와 다시 걷는 기록

중도 시각장애인 민이(@brainy2357)의 개인 블로그 정적 사이트입니다.
스크린리더(센스리더·NVDA·VoiceOver·TalkBack) 100% 최적화를 첫 기준으로 두고, 순수 시맨틱 HTML5 + 최소 CSS + 선택적 소형 JavaScript로만 만들었습니다. 광고·추적기·팝업·쿠키 배너·외부 폰트가 없습니다.

- 사이트 주소: https://brainy2357.github.io/
- 대표 문장: "아무 것도 하지 않으면, 아무 일도 일어나지 않는다."
- 운영자: 민이 (GitHub @brainy2357)
- 현재 상태: GitHub Pages에서 공개 운영 중입니다. 발행 전 점검과 커밋·push는 운영자 승인 후에 진행합니다.

## 폴더 구조

```
brainy-blog/
├── .nojekyll                              GitHub Pages가 폴더·밑줄 파일을 그대로 제공
├── index.html                             홈: 대표 문장, 최신 글 게시판 표(번호·분류·제목·날짜), 공개 앱·도구(Brainy Cleaner, 공지모아 Android·Windows, Brainy AI), 세 가지 이야기, 교육자료 최신 표
├── 404.html                               없는 주소 안내 페이지 (루트 절대 경로 사용)
├── favicon.ico                            브라우저 기본 파비콘 (16/32/48 멀티 사이즈)
├── posts/
│   ├── index.html                         전체 글 목록 (카테고리별 이동 링크)
│   ├── 2026-12-25-third-lens-ep01.html    1편 정식 글 (세계관 편)
│   ├── 2026-12-26-brainy-cleaner-release.html 2편 정식 글 (Brainy Cleaner 공개)
│   ├── 2026-12-28-gangneung-jeongdongjin-daytrip.html 3편 정식 글 (강릉·정동진 당일치기, 새 글은 이 파일을 복사해 작성)
│   └── 2026-12-25-third-lens-template.html  예전 템플릿 주소 → 1편 정식 주소로 이동하는 안내 페이지
├── edu/
│   ├── index.html                         교육자료 게시판 (분류 거르기·검색어 입력·게시판형 목록 표)
│   ├── 2026-12-26-brainy-cleaner-guide.html  교육자료 1호 (Brainy Cleaner 화면낭독기·키보드 사용 안내)
│   ├── how-to-upload.html                 교육자료 올리는 방법 안내 (운영자용 — 게시판에 링크하지 않고 noindex·사이트맵 제외)
│   ├── _template.html                     새 교육자료 HTML 페이지 템플릿 (밑줄로 시작해 공개 페이지 검사에서 제외)
│   ├── materials.json                     교육자료 목록 데이터 (제목·분류·날짜·형식·주소·한 줄 설명·검색어)
│   └── files/                             올린 PDF·문서 파일이 복사되는 폴더 (첫 파일을 올리면 생김)
├── apps/index.html                        앱·도구 소개 (Brainy Cleaner, Brainy AI, 공지모아 Android·Windows)
├── apps/noticemoa/index.html               공지모아 Android·Windows 사용법과 내려받기 (새 버전 공개 때 버전·링크·용량 수정)
├── apps/brainy-cleaner/index.html          Brainy Cleaner 사용법과 내려받기 (새 버전 공개 때 버전·링크·용량 수정)
├── apps/brainy-ai/index.html               Brainy AI 사용법과 내려받기 (새 버전 공개 때 버전·링크·용량 수정)
├── about/index.html                       소개: 민이, 나감이, 접근성 선언, 이메일·GitHub 문의 창구
├── assets/
│   ├── style.css                          CSS 변수 기반 라이트/고대비 다크, 글자 크기, 건너뛰기 링크, 초점,
│   │                                      텍스트 포털형 단일 컬럼·한 줄 번호 메뉴·번호|분류|제목|날짜 게시판 표
│   ├── a11y.js                            테마 전환, 글자 크기 3단계, 작은 화면 게시판 표 역할 전환, aria-live 안내 (의존성 없음)
│   ├── edu.js                             교육자료 분류 거르기·검색어 거르기, 결과 건수 aria-live 안내, 0건이면 표를 숨기고 표 밖 상태 안내 표시
│   ├── images/                            글 본문 삽화 (2026-12-28-ep03-mulhoe.png·ep03-gelato.png·ep03-jeongdongjin.png — 3편 AI 생성 참고 이미지 3장)
│   ├── favicon.svg                        세 번째 렌즈 파비콘 (SVG, 세 겹 렌즈 표식)
│   ├── favicon-16.png                     파비콘 16×16 PNG
│   ├── favicon-32.png                     파비콘 32×32 PNG
│   ├── apple-touch-icon.png               iOS 홈 화면 아이콘 (180×180)
│   └── og-image.png                       SNS 공유 미리보기 대표 이미지 (1200×630)
├── feed.xml                               Atom 피드 틀
├── sitemap.xml                            사이트맵 (검색엔진·AI 크롤러용)
├── robots.txt                             모든 크롤러 허용 + 사이트맵 위치
├── tools/check_site.py                    자동 점검 스크립트 (Python 표준 라이브러리만 사용)
├── tools/add_edu.py                       교육자료 등록·목록 다시 그리기 스크립트
├── accessibility-checklist.md             센스리더·NVDA·VoiceOver·TalkBack 검증 체크리스트
└── README.md                              이 문서
```

## 공통 레이아웃 (텍스트 포털형 — 넓은마을·소리샘식)

모든 페이지가 같은 뼈대를 씁니다. 넓은마을(web.kbuwel.or.kr) 공개 공지 목록과 소리샘(sorisem.net)이 쓰는 구조, 곧 **스킵 링크 → 사이트 이름만 있는 간단한 머리글 → 한 줄 번호 메뉴 → 단일 컬럼 목록/본문 → 바닥글**을 따릅니다. 장식 카드·그림자·2단 사이드바는 두지 않습니다. 페이지를 새로 만들 때는 기존 페이지에서 `<body>` 부분을 복사해 아래 순서를 그대로 지킵니다.

1. 건너뛰기 링크 두 개(`본문으로 바로 가기` → `#main-content`, `메뉴로 바로 가기` → `#site-menu`) → `aria-live` 안내 영역
2. `<header class="site-header">`: 사이트 이름·한 줄 소개와 **[화면 설정] 접이식 버튼**(`<details class="display-settings">` 기본 접힘, 펼치면 고대비 다크 모드와 글자 크기 기본/크게/아주 크게 버튼)이 한 줄에 있고, 그 아래 `<nav class="main-nav" id="site-menu" aria-label="주요 메뉴">`에 한 줄 번호 메뉴 `1. 홈 | 2. 전체 글 | 3. 앱과 도구 | 4. 소개 | 5. 교육자료`를 둡니다. 번호(`1.`~`5.`)는 화면에만 보이고 스크린리더에는 링크 이름만 읽히게 `aria-hidden="true"`를 붙이고, 현재 페이지에만 `aria-current="page"`를 줍니다. **교육자료는 언제나 마지막(5번)**입니다.
3. `<div class="container single">` 안에 `<main id="main-content" tabindex="-1">` 하나만 둡니다(단일 컬럼, `<aside>` 사이드바 없음). 게시판은 `<table class="board-table">`로 `번호 | 분류 | 제목 | 날짜` 열 머리글(`<th scope="col">`)을 두고, 한 줄 설명·문서 형식은 제목 아래 `row-summary`에 붙입니다. **작은 화면(40rem 이하)에서는 같은 표가 CSS로 한 건씩 카드 모양으로 쌓입니다** — `col-num`과 `col-date`는 숨기고 `thead`는 visually-hidden, 제목 링크는 최소 44px 터치 영역, 분류 칸 안의 `<span class="cat-date-mobile"><span aria-hidden="true">, </span>YYYY년 M월 D일</span>`이 분류 옆에 붙어 `분류, 날짜 → 제목 링크 → 한 줄 설명` 세 번으로 읽힙니다(쉼표는 눈으로만 보이고 낭독에는 넣지 않음). `a11y.js`는 이 폭에서 표에 `role="presentation"`, `thead`에 `aria-hidden="true"`, 표를 감싼 `.board-wrap`에 `role="list"`, 각 행에 `role="listitem"`, 칸에 `role="none"`을 주어 PC의 표 탐색을 유지하면서 모바일 VoiceOver·TalkBack에서는 목록의 항목 하나씩 카드 순서대로 읽히고 목록 탐색으로 건너뛸 수 있게 합니다. 홈 본문은 `최신 글 → 공개 앱·도구 → 세 가지 이야기 → 교육자료` 순서이고, **교육자료 섹션이 홈의 마지막 섹션**입니다. 카테고리 메뉴(`<nav aria-label="카테고리 메뉴">`)는 글 목록(`posts/index.html`) 안에만 있습니다.
4. 글 상세 페이지는 제목·분류·메타 한 줄 → 구분선 → 본문 → 이전/다음 글·목록으로 돌아가기 링크만 둡니다.
5. `<footer class="site-footer">`: 공개 문의(`mailto:brainy2357@gmail.com`)와 GitHub Issues 링크, `이 페이지 맨 위로 이동` 링크

색은 흰 바탕에 포인트 그린(#03A94D)·딥 그린(#028A3D)을 머리글·메뉴 강조선에만 쓰고, 글자와 링크는 WCAG AAA(7:1 이상) 대비인 `#015a2c` 계열입니다(다크 모드는 민트 `#9fe6b8`). `tools/check_site.py`가 단일 컬럼(사이드바 없음), 번호 메뉴 5개 순서(교육자료가 마지막), 카테고리 메뉴·게시판 표 열, 홈 본문 섹션 순서·교육자료 목록까지 검사합니다.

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
   최근 글 `posts/2026-12-28-gangneung-jeongdongjin-daytrip.html`을 `posts/YYYY-MM-DD-영문-슬러그.html`로 복사합니다.
   예: `cp posts/2026-12-28-gangneung-jeongdongjin-daytrip.html posts/2027-01-05-next-post.html`
2. **글 파일 고치기**
   - `<title>글 제목 - 세 번째 렌즈</title>`
   - `<meta name="description" content="...">` (한두 문장 요약)
   - `<link rel="canonical" href="https://brainy2357.github.io/posts/파일이름.html">`
   - Open Graph 태그: `og:type`은 `article`, `og:url`은 `canonical`과 같은 새 글 주소, `og:title`·`twitter:title`은 `<title>`과, `og:description`·`twitter:description`은 `description`과 같게 고치고, `article:published_time`·`article:modified_time`을 새 일시로 바꿉니다. 파비콘·`og:image`·`twitter:card` 줄은 그대로 둡니다.
   - `<h1>`, 날짜 `<time datetime="YYYY-MM-DD">`, 카테고리 링크(`index.html#cat-lens` 등)
   - 본문의 `[플레이스홀더: ...]`, `[확인 필요: ...]`를 모두 실제 내용으로 바꾸고, 템플릿 안내 상자(`<p class="notice">`)가 있으면 지웁니다. 공개 페이지에 대괄호 자리표시가 남으면 `check_site.py`가 오류로 잡습니다.
   - 제목 계층은 `h1` 하나 → `h2` → `h3` 순서를 지키고, 단계를 건너뛰지 않습니다.
3. **목록 반영**
   - `posts/index.html`: 해당 카테고리 게시판 표(`board-table`) 맨 위에 새 행 추가, 번호는 전체 글 수 기준 내림차순, 위쪽 문구와 카테고리 메뉴의 `(n편)` 수정. 분류 칸(`col-cat`)에는 작은 화면용 날짜 `<span class="cat-date-mobile"><span aria-hidden="true">, </span>YYYY년 M월 D일</span>`을 꼭 붙입니다(빠지면 `check_site.py`가 오류로 잡음)
   - `index.html`: "최신 글" 게시판 표 맨 위에 새 행 추가, 나머지 행 번호를 1씩 올리고 "전체 글 목록 보기 (현재 n편)" 수정(같은 `cat-date-mobile` 포함)
4. **피드와 사이트맵 반영**
   - `feed.xml`: `<entry>` 추가, 맨 위 `<updated>` 날짜 수정
   - `sitemap.xml`: 새 글의 `<url>` 추가
5. **자동 점검**
   `python3 tools/check_site.py` → "모든 점검 통과" 확인. 오류가 있으면 고친 뒤 다시 실행합니다.
6. **발행**
   운영자 승인 후 커밋·push합니다. push 뒤 GitHub Actions(Pages) 빌드가 끝나면 실제 주소를 확인합니다.

## 교육자료 올리기 (`/edu/`)

교육자료 게시판은 `edu/index.html` 한 곳에서 목록을 보여 주고, 자료 정보는 `edu/materials.json`에 모아 둡니다. 게시판 첫 화면에는 소개 한 문장과 자료 목록만 두고, 자료를 올리는 방법·원칙 같은 운영자용 안내 문구는 넣지 않습니다(자료는 운영자가 직접 올림). 목록 표(`EDU_LIST_START`~`EDU_LIST_END`, `번호 | 분류 | 제목 | 날짜`, 제목 아래에 `형식 · 한 줄 설명`)와 홈의 최신 교육자료 칸(`EDU_LATEST_START`~`EDU_LATEST_END`, 같은 형식의 표)은 `tools/add_edu.py`가 다시 그립니다. 검색·분류 거르기 결과가 0건일 때는 `assets/edu.js`가 표(`.board-wrap`)를 숨기고 표 밖의 상태 안내 `<p id="edu-empty" class="edu-empty" role="status" aria-live="polite" hidden>`를 보여 줍니다(표 안에 안내 행을 넣지 않음).

분류는 `AI 활용`, `접근성·보조기기`, `개발·도구`, `기타` 네 가지입니다.

### 방법 1 — 명령 한 번으로 파일 등록

```
python3 tools/add_edu.py add --title "자료 제목" --category "접근성·보조기기" --format "PDF" \
    --file "경로/자료.pdf" --summary "한 줄 설명" --keywords "검색어, 검색어"
```

- `--file`: 파일을 `edu/files/`로 복사하고 목록에 올립니다.
- `--href "2026-12-27-slug.html"`: `edu/` 안에 직접 만든 HTML 페이지를 올립니다.
- `--url "https://..."`: 다른 곳에 공개된 자료를 https 주소로 연결합니다.
- `--date 2026-12-27`: 등록일(생략하면 오늘). `--format`을 생략하면 확장자로 정합니다.
- 스크립트가 `edu/materials.json`, `edu/index.html`, `index.html`, `sitemap.xml`을 갱신하고 마지막에 `tools/check_site.py`를 실행합니다.
- `python3 tools/add_edu.py list`로 등록 현황, `python3 tools/add_edu.py render`로 목록 표만 다시 그릴 수 있습니다.

### 방법 2 — HTML 페이지로 직접 쓰기

1. `edu/_template.html`을 `edu/2026-12-27-영문-슬러그.html`처럼 복사합니다.
2. 파일 안의 대괄호 자리표시를 제목·요약·분류·등록일·본문으로 모두 바꾸고 안내 주석을 지웁니다(제목은 `h1` 하나 → `h2` → `h3`).
3. `python3 tools/add_edu.py add --title ... --category ... --format "HTML 문서" --href "2026-12-27-영문-슬러그.html" --summary "..."`로 등록하고 `python3 tools/check_site.py`로 점검합니다.

### 방법 3 — 피클에게 맡기기

피클 앱 대화창에 파일이나 내용을 주고 "교육자료 게시판에 올려 줘"라고 말하면 분류와 요약을 정해 같은 방식으로 등록하고 점검·배포까지 마칩니다. 운영자용 세부 안내 `edu/how-to-upload.html`은 파일로 남겨 두지만 공개 게시판에서는 링크하지 않고(`edu/index.html`), 검색에서도 숨깁니다(`<meta name="robots" content="noindex">`, `sitemap.xml` 제외).

### 올리기 전 확인

- 개인정보(전화번호·개인 이메일·주소·내부 문서)와 허락 없는 남의 글·사진이 없는지 봅니다.
- 밑줄로 시작하는 `edu/_template.html`은 템플릿이라 공개 페이지 검사에서 제외되고 사이트맵에도 넣지 않습니다.

## 글쓰기 문체 (운영자 문체 가이드 요약)

- 담백한 `~다.` 문어체. 인사말 없이 실제 장면·상황으로 바로 시작합니다.
- 짧은 속마음은 작은따옴표(`'...'`)로, 가족·지인 대화는 큰따옴표로 실제 말투 그대로 씁니다.
- 날짜·도구명·단축키·접근성 불편 사례를 구체적으로 적고, 결론과 행동을 분명히 씁니다.
- "놀라운 여정", "혁신적인 변화" 같은 미사여구와 자기자랑은 넣지 않습니다.
- 마무리는 교훈을 강요하지 않고 담백한 한 줄 다짐이나 궁금증으로 닫습니다.
- 원문 가이드: 워크스페이스 문체 가이드 문서, 자서전 《나의 동행, 세상과 마주 서다》(2025)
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
4. 사람(민이)가 최종 원고를 확인하고 발행을 승인합니다. 발행 후 최종본을 `04_발행완료`에 보관합니다.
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
- 2026-12-26: 네이버 블로그·카페형 디자인 개편 — 흰 바탕+포인트 그린 머리글 배너, 가로 탭 메뉴(홈·전체 글·교육자료·앱과 도구·소개), 좌측 사이드바(프로필·카테고리·최근 글)+우측 본문 2단 레이아웃, 좁은 화면 1단 전환. 글 상세 이전/다음 글 링크 정리, 글 목록 제목을 '전체 글'로 변경
- 2026-12-26: 교육자료 섹션(`/edu/`) 추가 — 분류 거르기·검색어 입력·결과 건수 안내·게시판형 목록 표(`edu/index.html`), 1호 안내서(`edu/2026-12-26-brainy-cleaner-guide.html`), 올리는 방법(`edu/how-to-upload.html`), 템플릿(`edu/_template.html`), 자료 데이터(`edu/materials.json`), 등록 스크립트(`tools/add_edu.py`), `assets/edu.js`. `feed.xml`·`sitemap.xml`·`check_site.py`에 `/edu/` 검사 반영
- 2026-12-26: 교육자료 게시판 순서를 마지막으로 이동 — 가로 탭(`홈 | 전체 글 | 앱과 도구 | 소개 | 교육자료`), 사이드바 카테고리 목록, 홈 본문의 교육자료 최신 섹션. `check_site.py`가 탭·사이드바 순서와 홈 마지막 섹션을 검사하도록 보강
- 2026-12-27: 넓은마을(web.kbuwel.or.kr)·소리샘(sorisem.net)식 텍스트 포털 디자인으로 개편 — 좌측 사이드바·카드·2단 레이아웃을 걷어내고 단일 컬럼, 한 줄 번호 메뉴(`1. 홈 | 2. 전체 글 | 3. 앱과 도구 | 4. 소개 | 5. 교육자료`), `본문으로 바로 가기`·`메뉴로 바로 가기` 두 스킵 링크, 홈·글 목록·교육자료 게시판을 `번호 | 분류 | 제목 | 날짜` 표로 통일. `add_edu.py`·`check_site.py`·README를 새 레이아웃에 맞게 고침
- 2026-12-27: 모바일 VoiceOver·TalkBack 개선 3건 — ① 40rem 이하에서 게시판 표를 한 건씩 카드로 전환(분류·날짜 한 줄 → 제목 링크 → 한 줄 설명, 번호·열 머리글 숨김, `a11y.js`가 `role="presentation"`으로 표 역할 해제) ② 머리글의 화면 표시 설정 4버튼을 `<details class="display-settings">` [화면 설정] 하나로 접음 ③ 교육자료 빈 결과 안내를 표 밖 `#edu-empty` 상태 영역으로 분리하고 0건이면 표를 숨김. `add_edu.py`·`edu.js`·`check_site.py`에 반영
- 2026-12-28: 3편 「나감이랑 성탄절 겨울바다, 강릉·정동진 당일치기」 정식 발행 (`posts/2026-12-28-gangneung-jeongdongjin-daytrip.html`) — 민이랑 나감이 첫 글. 홈·글 목록(민이랑 나감이 게시판 신설)·`feed.xml`·`sitemap.xml` 반영, 2편 하단에 다음 글 링크 추가
- 2026-12-28: 3편 본문에 AI 생성 수채화 참고 삽화 3장(`<figure>`/`<figcaption>`) 추가 — `assets/images/2026-12-28-ep03-mulhoe.png`·`ep03-gelato.png`·`ep03-jeongdongjin.png`, `style.css`에 본문 삽화 최소 스타일(`max-width: 100%; height: auto` 등) 추가
- 2026-12-28: 앱과 도구 페이지(`apps/index.html`)에 공지모아 Windows 1.3.0 공개 반영 — 공식 소개 페이지(별도 GitHub Pages `https://brainy2357.github.io/noticemoa-windows/`), 다운로드 페이지, 실행 파일 바로 내려받기, GitHub 저장소 링크 추가, `sitemap.xml`의 `/apps/` lastmod 갱신
- 2026-12-28: 홈(`index.html`)에 공지모아 Windows 1.3.0과 Brainy Cleaner 소개 페이지 반영 — 공지 배너를 여러 줄(`div.notice-bar`, `role="note"`)로 바꿔 공지모아 Windows 공식 소개 페이지·최신 버전 내려받기, Brainy Cleaner 소개와 내려받기 페이지, 3편 새 글 안내를 담음. 공개 앱·도구에 공지모아 Windows 1.3.0 카드를 추가하고 각 앱 카드에 소개 페이지로 가는 링크를 붙임. `style.css`에 공지 배너 여러 줄 사이 간격(`.notice-bar p + p`) 추가
- 2026-12-28: 공지모아 Android와 공지모아 Windows 페이지 분리·신설 — `apps/noticemoa-windows/index.html`(Brainy Cleaner 소개 페이지와 같은 구조·스타일로 기능, 내려받기, SHA-256 확인, 키보드·화면낭독기 사용법, 주의할 점, 확인한 범위, 데이터 위치, 제거, 개인정보처리방침, 문의·라이선스 안내), `apps/index.html`의 `#app-noticemoa`는 Android 내용만 남기고 `#app-noticemoa-windows` 카드 신설, 하단 앱 공개 현황을 Android·Windows 두 줄로 분리, 홈 배너·앱 카드의 공지모아 Windows 기본 링크를 새 페이지로 통일, `sitemap.xml`에 `/apps/noticemoa-windows/` 추가
- 2026-12-28: 공지모아 Windows 중복 페이지(`apps/noticemoa-windows/`) 삭제 — 홈·앱과 도구(`#app-noticemoa`)·공지 배너의 링크를 `apps/index.html#app-noticemoa`로 정리하고 홈 카드 링크 문구를 `공지모아 소개와 Windows 내려받기 페이지 보기`로 고침, 홈 카드 설명에서 안드로이드·윈도우 출시 문장 삭제, `#app-noticemoa`에 최신 버전 배포 페이지(`releases/latest`) 링크 추가, `sitemap.xml`·README 폴더 구조에서 항목 제거
- 2026-12-28: 홈·앱과 도구의 앱 카드 통합과 버전 표기 통일 — 홈(`index.html`)의 공지모아·공지모아 Windows 카드를 하나의 `공지모아` 카드로 합치고 상태를 `정식 출시 (Android) / 공개 중 (v1.3.0, Windows)`, Brainy Cleaner를 `공개 중 (v0.1.2, Windows)`로 표기, 공지 배너 버전을 `공지모아 Windows v1.3.0`·`Brainy Cleaner v0.1.2`로 맞춤. `apps/index.html`의 `#app-noticemoa-windows`를 지우고 `#app-noticemoa` 하나에 안드로이드 앱과 Windows 프로그램(상세 페이지·공식 GitHub Pages·저장소·v1.3.0 EXE 내려받기)을 함께 담고, Brainy Cleaner 상태를 `공개 중 (v0.1.2, Windows)`로 고침. 하단 앱 공개 현황을 공지모아 한 줄로 묶고 상세 페이지 버전 표기도 `v0.1.2`·`v1.3.0`으로 정리
- 2026-12-28: 공지모아 Windows 별도 GitHub Pages 소개 페이지 링크 제거 — `apps/index.html`의 `#app-noticemoa`에서 별도 소개 페이지 링크를 빼고 v1.3.0 실행 파일 바로 받기·최신 버전 배포 페이지·GitHub 저장소 링크만 유지
- 2026-12-28: 공지모아 소개 섹션(`apps/index.html`의 `#app-noticemoa`)을 Brainy Cleaner 소개 페이지와 같은 짜임으로 개편 — 한눈에 보기, Android 앱(주요 기능·지원과 접근성·설치·개인정보처리방침·출시 기록), 공지모아 Windows v1.3.0(어떤 프로그램인가요·지원 환경·주요 기능·내려받기와 처음 실행하기·SHA-256·키보드·화면낭독기 사용 안내·확인한 범위·알려진 제한·업데이트·데이터 저장과 개인정보·프로그램 없애기·소스 코드·라이선스), 문의와 의견 보내기로 나눔. `assets/style.css`에 `#app-noticemoa` 안 h3·h4 모양 규칙 추가, `apps/brainy-cleaner/index.html`은 그대로 둠
- 2026-12-28: 공지모아 소개 섹션(`apps/index.html`의 `#app-noticemoa`)을 핵심 위주로 간결하게 압축 — 17개 h4 소절과 한눈에 보기를 걷어내고 `Android 앱: 공지모아`·`Windows 프로그램: 공지모아 v1.3.0`·`문의` 세 h3 아래 짧은 요약과 목록으로 재구성(본문 분량 약 절반, 4,867자/원문 10,087자). 링크·버전·SHA-256 값·사실은 그대로 유지, `apps/brainy-cleaner/index.html`은 그대로 둠
- 2026-12-29: 교육자료 게시판(`edu/index.html`) 정리 — 방문자에게 필요 없는 올리기 원칙·안내 두 문단(‘화면낭독기와 키보드로 따라 할 수 있도록…’, ‘처음 보셨나요? …’)을 걷어내고 소개 한 문장과 자료 목록만 남김. 표 설명(caption)을 “교육자료 목록 — 최신 자료부터. 제목 아래에 문서 형식과 한 줄 설명이 있습니다.”로 다듬고, 메타 설명에서도 올리기 원칙 문구 제거. 홈 교육자료 소개에서도 “화면낭독기와 키보드로 따라 할 수 있도록 간결한 HTML 문서로 올립니다.” 문장 삭제. 운영자용 `edu/how-to-upload.html`은 파일로 유지하되 게시판 링크를 빼고 `noindex`·`sitemap.xml` 제외(README에만 참고). 모바일 VoiceOver·TalkBack 개선 — 작은 화면 게시판을 `role="list"`/`listitem` 목록 구조로 읽히게 하고(칸은 `role="none"`), 작은 화면 날짜 앞 쉼표를 `aria-hidden`으로 눈에만 보이게 하며, 분류 버튼 간격 확대·게시글 아래 이동 링크·바닥글 링크 터치 영역 44px·검색칸 iOS 기본 모양 제거. `add_edu.py`·`check_site.py`·`accessibility-checklist.md` 반영
- 2026-12-29: 앱과 도구 페이지(`apps/index.html`)의 `Brainy Cleaner`·`공지모아` 소개 블록을 같은 틀·같은 순서로 정비 — 두 앱 모두 상태 → 소개 → 주요 기능(h3) → 내려받기(h3) → 사용할 때 주의할 점(h3) → 저장소와 문의(h3) 순서로 맞추고, `Brainy Cleaner`에 v0.1.2 exe 바로 내려받기 버튼·최신 버전 배포 페이지·GitHub Issues 링크를 더했으며, `공지모아`는 두 플랫폼 내용을 한 주요 기능 목록으로 합치고 내려받기 버튼(`Google Play에서 공지모아 설치하기 (무료)`, `공지모아 Windows v1.3.0 내려받기 (exe 파일, 약 16.4MB)`)와 배포·SHA-256·개인정보처리방침 링크를 같은 모양으로 정리함(상태 표기·모든 링크·SHA-256 값 유지). `assets/style.css`의 `#app-noticemoa` 전용 h3/h4 규칙을 걷어내고 모든 앱 카드의 h3 소절이 같은 간격·모양을 쓰게 함. `index.html`(홈)과 `apps/brainy-cleaner/index.html`은 그대로 둠
- 2026-12-29: 소개 페이지(`about/index.html`) 정비 — 운영자 소개 문단을 최신 이력으로 고치고(점역교정사·정보화·AI 강사·사회복지사로 일하고 있으며, Brainy Cleaner·Brainy AI·공지모아 프로그램을 AI와 함께 만듭니다), 미니자서전 문체 설명 문단을 삭제. ‘접근성 선언’을 `h3` 소절(페이지 구성·모든 페이지에 적용한 것·게시판과 모바일 화면·키보드와 화면 설정·검증)로 나누어 현재 블로그 구조(홈·전체 글·앱과 도구·소개·교육자료, 운영자 직접 게시와 분류·검색)와 실제 적용한 기능(건너뛰기 링크 2개, 랜드마크·`role="search"`, 번호 메뉴 `aria-hidden`·`aria-current`, 모바일 `list`/`listitem`·44px 터치 영역·날짜 쉼표 `aria-hidden`, `[화면 설정]` 접이식·글자 크기 3단계·고대비 다크 모드, `aria-live`, 대체 텍스트·AI 이미지 캡션)을 반영. 메타 설명을 새 내용에 맞게 고치고 `sitemap.xml`의 `/about/` lastmod를 2026-12-29로 갱신
- 2026-12-29: 홈(`index.html`) 상단 공지 배너 제거 — 공지모아 Windows v1.3.0·Brainy Cleaner v0.1.2·3편 새 글을 알리던 `div.notice-bar`(`role="note"`) 블록을 지워 바로 아래 `최신 글`·`공개 앱·도구` 섹션만 남김. 다른 페이지에서 쓰지 않는 `assets/style.css`의 `.notice-bar` 규칙·`--notice-bg` 변수·강제 색 대비 목록의 `.notice-bar`를 함께 걷어내고, README 폴더 구조 설명에서 공지 배너 문구를 뺌
- 2027-01-01: Brainy Cleaner 0.1.10 공개 반영 — 소개 페이지(`apps/brainy-cleaner/index.html`)의 버전·내려받기 링크·탭 구성·단축키·인터넷 접속 안내·확인한 범위, 앱과 도구·홈의 버전 표기, `sitemap.xml`의 lastmod 갱신
- 2027-01-01: Brainy Cleaner 0.2.0 공개 반영 — 소개 페이지의 버전·내려받기 링크·큰 파일 찾기 설명·확인한 범위, 앱과 도구·홈의 버전 표기 갱신
- 2027-01-01: 교육자료 1호(`edu/2026-12-26-brainy-cleaner-guide.html`)를 0.2.0 기준으로 수정 — 탭 구성·단축키·정리 순서·주의할 점, `sitemap.xml`의 lastmod 갱신
- 2027-01-02: Brainy AI 1.4.5 공개 반영과 소개 페이지(`apps/brainy-ai/index.html`) 추가 — 앱과 도구의 Brainy AI 소개를 간추려 새 페이지로 연결, 홈의 버전 표기와 링크, `sitemap.xml` 갱신
- 2027-01-02: 공지모아 Windows 1.4.0 공개 반영과 소개 페이지(`apps/noticemoa/index.html`) 추가 — Brainy Cleaner 소개 페이지와 같은 짜임으로 Android·Windows 버전을 함께 안내, 앱과 도구의 공지모아 소개를 간추려 새 페이지로 연결, 홈의 버전 표기와 링크, `sitemap.xml` 갱신
