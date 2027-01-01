#!/usr/bin/env python3
"""
세 번째 렌즈(brainy2357.github.io) 정적 블로그 자동 점검 스크립트

표준 라이브러리만 사용합니다. 실행:  python3 tools/check_site.py
검사 항목:
  · HTML: lang="ko", title·description·viewport, h1 정확히 1개, 헤딩 계층 건너뛰기 없음,
    본문·메뉴 건너뛰기 링크 두 개, 랜드마크(main·nav·article), aria-current="page",
    aria-live 안내 영역, 버튼 type, 이미지 alt, 중복 id, tabindex 남용,
    내부 상대 링크·앵커 실존, 링크 이름(금지 문구), CSS·JS·피드 연결,
    파비콘·apple-touch-icon 링크와 파일, Open Graph·Twitter Card 메타 태그(글별 대표 이미지는
    1200x630 PNG 실존 확인),
    접근성 문의 이메일 창구(mailto:brainy2357@gmail.com)
  · CSS: :focus-visible 3px 외곽선, prefers-color-scheme, prefers-reduced-motion,
    70ch 폭, line-height 1.75, 글자 크기 3단계, 색상 대비(WCAG AAA 7:1 지향),
    단일 컬럼(.container.single)·한 줄 번호 메뉴·게시판 표 규칙. 사이드바·2단 그리드·카드 그림자 금지
  · 레이아웃: 모든 페이지가 단일 컬럼(<aside> 사이드바 없음), <nav id="site-menu" aria-label="주요 메뉴">
    번호 메뉴 5개 순서(1. 홈 | 2. 전체 글 | 3. 앱과 도구 | 4. 소개 | 5. 교육자료 — 교육자료가 마지막),
    글 목록(posts/index.html)의 <nav aria-label="카테고리 메뉴"> 순서,
    홈·글 목록 게시판 표의 열(번호·분류·제목·날짜), 홈 본문의 교육자료 섹션이 마지막 섹션,
    머리글의 화면 설정 접이식 묶음(<details class="display-settings">, 기본 접힘), 작은 화면 카드용 분류·날짜
  · 교육자료: edu/materials.json ↔ edu/index.html 목록 표 일치, 분류 거르기 버튼·검색 입력·건수 안내,
    빈 결과 안내(#edu-empty)가 표 밖에 있는지, 번호·분류·제목·날짜 표 열, edu.js,
    공개 게시판에 올리기 안내 문구·링크(how-to-upload.html)가 없는지, 운영자용 how-to-upload.html의
    noindex 메타와 사이트맵 제외, 작은 화면 날짜 쉼표의 aria-hidden 처리, 작은 화면 목록(list/listitem)
    역할 전환(a11y.js), feed.xml·sitemap.xml의 /edu/ 반영 (밑줄로 시작하는 edu/_template.html은 검사 제외)
  · 파일: .nojekyll, 필수 파일, 파비콘·OG 이미지, feed.xml(Atom), sitemap.xml, robots.txt
  · 검색엔진 소유확인: 구글·네이버 소유확인 HTML(OWNERSHIP_VERIFY_FILES)은 블로그 페이지가 아니므로 검사 제외
  · 개인정보: 개인 이메일(@gmail.com, @naver.com)·휴대폰 번호 패턴이 없는지
    (단, 운영자가 공개 문의 창구로 지정한 brainy2357@gmail.com만 허용)
오류가 하나라도 있으면 종료 코드 1을 돌려줍니다.
"""

import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE_URL = "https://brainy2357.github.io/"
SITE_NAME = "세 번째 렌즈"
OG_IMAGE_URL = BASE_URL + "assets/og-image.png"
# 운영자가 공개 접근성 문의 창구로 지정해 사이트에 반드시 널어야 하는 이메일
PUBLIC_CONTACT_EMAIL = "brainy2357@gmail.com"
# 개인정보 검사에서 허용하는 유일한 공개 이메일. 다른 개인 이메일은 계속 차단한다.
ALLOWED_PUBLIC_EMAILS = {PUBLIC_CONTACT_EMAIL}
# 정식 글로 곧바로 이동하는 안내 페이지 (og:title·og:url을 목적지 글 기준으로 둔다)
REDIRECT_PAGES = {"posts/2026-12-25-third-lens-template.html"}
# 검색엔진 소유확인 파일 (한 줄짜리 확인 문자열만 담긴 HTML이라 블로그 페이지 검사에서 뺀다)
OWNERSHIP_VERIFY_FILES = {
    "google3ca01c3306a859bb.html",        # Google Search Console
    "navere60c691ce8c7b2700fb11c1cb4f3de86.html",  # 네이버 서치어드바이저
}
MAIN_NAV_PAGES = {"index.html", "posts/index.html", "edu/index.html", "apps/index.html", "about/index.html"}
# 한 줄 번호 메뉴가 가리켜야 하는 페이지 (순서는 화면에 보이는 순서 — 교육자료가 마지막)
MAIN_NAV_TARGETS = ["index.html", "posts/index.html", "apps/index.html", "about/index.html", "edu/index.html"]
# 메뉴에 표시되는 번호와 이름 (교육자료가 5번, 마지막)
MAIN_NAV_LABELS = [("1.", "홈"), ("2.", "전체 글"), ("3.", "앱과 도구"), ("4.", "소개"), ("5.", "교육자료")]
# 글 목록 페이지의 카테고리 메뉴(posts/index.html 안 앵커, 화면에 보이는 순서)
CATEGORY_MENU_TARGETS = [
    "posts/index.html#cat-lens",
    "posts/index.html#cat-nagami",
    "posts/index.html#cat-again",
]
# 게시판 표의 열 이름 (번호 | 분류 | 제목 | 날짜)
BOARD_COLUMNS = ["번호", "분류", "제목", "날짜"]
BOARD_TABLE_PAGES = ["index.html", "posts/index.html"]
# 홈(index.html) 본문 <main> 안 주요 섹션의 마지막 aria-labelledby 값 (교육자료 섹션이 마지막)
HOME_LAST_SECTION_LABEL = "edu-heading"
EDU_CATEGORIES = ["AI 활용", "접근성·보조기기", "개발·도구", "기타"]
EDU_FILTER_CODES = ["all", "ai", "access", "dev", "etc"]
BANNED_LINK_TEXTS = {"여기", "여기 클릭", "클릭", "더 보기", "더보기", "링크", "click here", "here"}
REQUIRED_FILES = [
    ".nojekyll",
    "index.html",
    "404.html",
    "posts/index.html",
    "posts/2026-12-25-third-lens-template.html",
    "posts/2026-12-25-third-lens-ep01.html",
    "edu/index.html",
    "edu/how-to-upload.html",
    "edu/2026-12-26-brainy-cleaner-guide.html",
    "edu/_template.html",
    "edu/materials.json",
    "apps/index.html",
    "about/index.html",
    "assets/style.css",
    "assets/a11y.js",
    "assets/edu.js",
    "tools/add_edu.py",
    "assets/favicon.svg",
    "assets/favicon-16.png",
    "assets/favicon-32.png",
    "assets/apple-touch-icon.png",
    "assets/og-image.png",
    "favicon.ico",
    "feed.xml",
    "sitemap.xml",
    "robots.txt",
    "README.md",
    "accessibility-checklist.md",
    "tools/check_site.py",
]


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.html_attrs = {}
        self.title_parts = []
        self.in_title = False
        self.metas = {}
        self.properties = {}
        self.links_rel = []        # (rel, href)
        self.stylesheets = []
        self.scripts = []
        self.headings = []         # (level, text)
        self.heading_stack = []
        self.links = []            # dict(href, attrs, text)
        self.link_stack = []
        self.ids = []
        self.nav_labels = []
        self.navs = []            # dict(label, hrefs, id)
        self.open_navs = []
        self.aside_labels = []
        self.has_menu_skip_link = False
        self.aside_count = 0
        self.articles = 0
        self.main_attrs = None
        self.live_polite = 0
        self.buttons = []          # attrs dicts
        self.img_missing_alt = 0
        self.tabindex_entries = []  # (tag, value, id)
        self.has_skip_link = False
        self.canonicals = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "html":
            self.html_attrs = a
        elif tag == "title":
            self.in_title = True
        elif tag == "meta":
            if "name" in a:
                self.metas[a["name"].lower()] = a.get("content", "")
            if "property" in a:
                self.properties[(a["property"] or "").lower()] = a.get("content", "")
            if "charset" in a:
                self.metas["charset"] = a.get("charset", "")
        elif tag == "link":
            rel = (a.get("rel") or "").lower()
            self.links_rel.append((rel, a.get("href")))
            if "stylesheet" in rel and a.get("href"):
                self.stylesheets.append(a["href"])
            if "canonical" in rel and a.get("href"):
                self.canonicals.append(a["href"])
        elif tag == "script":
            if a.get("src"):
                self.scripts.append(a["src"])
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.heading_stack.append([int(tag[1]), []])
        elif tag == "a":
            self.link_stack.append({"href": a.get("href"), "attrs": a, "text": []})
            for nav_entry in self.open_navs:
                nav_entry["hrefs"].append(a.get("href") or "")
            cls = (a.get("class") or "").split()
            if "skip-link" in cls and a.get("href") == "#main-content":
                self.has_skip_link = True
            if "skip-link" in cls and a.get("href") == "#site-menu":
                self.has_menu_skip_link = True
        elif tag == "nav":
            self.nav_labels.append(a.get("aria-label") or "")
            entry = {"label": a.get("aria-label") or "", "hrefs": [], "id": a.get("id") or ""}
            self.navs.append(entry)
            self.open_navs.append(entry)
        elif tag == "aside":
            self.aside_labels.append(a.get("aria-label") or "")
            self.aside_count += 1
        elif tag == "article":
            self.articles += 1
        elif tag == "main":
            self.main_attrs = a
        elif tag == "button":
            self.buttons.append(a)
        elif tag == "img":
            if "alt" not in a:
                self.img_missing_alt += 1
        if a.get("aria-live") == "polite":
            self.live_polite += 1
        if "tabindex" in a:
            self.tabindex_entries.append((tag, a.get("tabindex"), a.get("id")))

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6") and self.heading_stack:
            level, parts = self.heading_stack.pop()
            text = " ".join("".join(parts).split())
            self.headings.append((level, text))
        elif tag == "a" and self.link_stack:
            link = self.link_stack.pop()
            link["text"] = " ".join("".join(link["text"]).split())
            self.links.append(link)
        elif tag == "nav" and self.open_navs:
            self.open_navs.pop()

    def handle_data(self, data):
        if self.in_title:
            self.title_parts.append(data)
        if self.heading_stack:
            self.heading_stack[-1][1].append(data)
        if self.link_stack:
            self.link_stack[-1]["text"].append(data)


def resolve_internal(page_rel, href):
    """반환: (절대경로 또는 None, 앵커조각)"""
    split = urlsplit(href)
    path = unquote(split.path)
    fragment = unquote(split.fragment)
    if path == "":
        target = os.path.join(ROOT, page_rel)
    elif path.startswith("/"):
        target = os.path.join(ROOT, path.lstrip("/"))
    else:
        target = os.path.join(ROOT, os.path.dirname(page_rel), path)
    target = os.path.normpath(target)
    if target.endswith(os.sep) or (os.path.isdir(target) and path.endswith("/")):
        target = os.path.join(target, "index.html")
    return target, fragment


def rel_to_root(abs_path):
    return os.path.relpath(abs_path, ROOT).replace(os.sep, "/")


def hex_to_rgb(value):
    value = value.strip().lstrip("#")
    if len(value) == 3:
        value = "".join(ch * 2 for ch in value)
    return tuple(int(value[i:i + 2], 16) / 255.0 for i in (0, 2, 4))


def luminance(hex_color):
    def channel(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = hex_to_rgb(hex_color)
    return 0.2126 * channel(r) + 0.7152 * channel(g) + 0.0722 * channel(b)


def contrast(c1, c2):
    l1, l2 = luminance(c1), luminance(c2)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def css_block_vars(css, selector_regex):
    match = re.search(selector_regex, css)
    if not match:
        return {}
    start = css.find("{", match.end() - 1)
    if start < 0:
        return {}
    depth = 0
    end = None
    for i in range(start, len(css)):
        if css[i] == "{":
            depth += 1
        elif css[i] == "}":
            depth -= 1
            if depth == 0:
                end = i
                break
    if end is None:
        return {}
    block = css[start + 1:end]
    out = {}
    for m in re.finditer(r"--([\w-]+)\s*:\s*([^;]+);", block):
        out[m.group(1)] = m.group(2).strip()
    return out


def png_dimensions(path):
    """PNG 파일 IHDR의 가로·세로 픽셀 크기. PNG가 아니거나 파일이 없으면 None."""
    try:
        with open(path, "rb") as fh:
            head = fh.read(24)
    except OSError:
        return None
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        return None
    return (int.from_bytes(head[16:20], "big"), int.from_bytes(head[20:24], "big"))


def main():
    errors = []
    warnings = []
    notes = []

    def err(msg):
        errors.append(msg)

    def warn(msg):
        warnings.append(msg)

    # ---------- 필수 파일 ----------
    for f in REQUIRED_FILES:
        if not os.path.isfile(os.path.join(ROOT, f)):
            err("필수 파일 없음: " + f)

    # ---------- HTML 페이지 목록과 파싱 ----------
    html_pages = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if not d.startswith(".")]
        dirnames[:] = [d for d in dirnames if d != "files"]
        for name in filenames:
            if name.endswith(".html"):
                # 밑줄로 시작하는 파일(edu/_template.html)은 복사해 쓰는 템플릿이라 공개 페이지 검사에서 뺀다.
                if name.startswith("_"):
                    continue
                rel = rel_to_root(os.path.join(dirpath, name))
                # 구글·네이버 검색엔진 소유확인 파일은 블로그 페이지가 아니라서 검사에서 뺀다.
                if rel in OWNERSHIP_VERIFY_FILES:
                    continue
                html_pages.append(rel)
    html_pages.sort()
    pages = {}
    for rel in html_pages:
        with open(os.path.join(ROOT, rel), "r", encoding="utf-8") as fh:
            text = fh.read()
        parser = PageParser()
        parser.feed(text)
        parser.close()
        parser.title = " ".join("".join(parser.title_parts).split())
        parser.raw_text = text
        pages[rel] = parser

    all_ids = {rel: set(p.ids) for rel, p in pages.items()}

    # ---------- 페이지별 검사 ----------
    for rel in html_pages:
        p = pages[rel]
        tag = "[" + rel + "] "

        # 1) lang
        if (p.html_attrs.get("lang") or "").lower() != "ko":
            err(tag + 'html lang="ko" 아님: ' + repr(p.html_attrs.get("lang")))

        # 2) head
        if not p.title:
            err(tag + "title 없음")
        elif rel == "index.html":
            if SITE_NAME not in p.title:
                err(tag + "홈 title에 사이트 이름 없음: " + p.title)
        elif not p.title.endswith(" - " + SITE_NAME):
            err(tag + "title 형식이 '페이지명 - 세 번째 렌즈'가 아님: " + p.title)
        if not p.metas.get("description", "").strip():
            err(tag + 'meta name="description" 없음')
        if not p.metas.get("viewport"):
            err(tag + 'meta name="viewport" 없음')
        if (p.metas.get("charset") or "").lower() != "utf-8":
            err(tag + "meta charset=utf-8 없음")
        if not any(h.startswith("https://brainy2357.github.io/") for h in p.canonicals):
            err(tag + "canonical 링크가 https://brainy2357.github.io/ 기준이 아님")

        # 2.5) 파비콘·apple-touch-icon 링크와 파일
        icon_links = [href for rel_, href in p.links_rel if rel_ == "icon"]
        apple_links = [href for rel_, href in p.links_rel if rel_ == "apple-touch-icon"]
        for suffix, group, label in [
            ("favicon.svg", icon_links, '<link rel="icon" type="image/svg+xml">'),
            ("favicon-32.png", icon_links, '<link rel="icon" ... favicon-32.png>'),
            ("favicon-16.png", icon_links, '<link rel="icon" ... favicon-16.png>'),
            ("apple-touch-icon.png", apple_links, '<link rel="apple-touch-icon">'),
        ]:
            if not any((href or "").endswith(suffix) for href in group):
                err(tag + "파비콘 링크 없음: " + label)
        for href in icon_links + apple_links:
            if not href or urlsplit(href).scheme:
                continue
            target, _ = resolve_internal(rel, href)
            if not os.path.isfile(target):
                err(tag + "파비콘 파일 없음: " + href)

        # 2.6) Open Graph·Twitter Card 공유 미리보기 메타 태그
        og = p.properties
        og_type = og.get("og:type", "")
        if og_type not in ("website", "article"):
            err(tag + "og:type 없음 또는 잘못됨: " + repr(og_type))
        if og.get("og:site_name") != SITE_NAME:
            err(tag + "og:site_name이 '세 번째 렌즈'가 아님")
        if og.get("og:locale") != "ko_KR":
            err(tag + "og:locale이 ko_KR이 아님")
        canonical = p.canonicals[0] if p.canonicals else ""
        og_url = og.get("og:url", "")
        if not og_url.startswith(BASE_URL):
            err(tag + "og:url 없음 또는 절대 주소가 아님: " + repr(og_url))
        elif og_url != canonical:
            err(tag + "og:url이 canonical과 다름: %s / %s" % (og_url, canonical))
        if not og.get("og:title", "").strip():
            err(tag + "og:title 없음")
        elif rel not in REDIRECT_PAGES and og.get("og:title") != p.title:
            err(tag + "og:title이 title과 다름: " + repr(og.get("og:title")))
        if not og.get("og:description", "").strip():
            err(tag + "og:description 없음")
        elif rel not in REDIRECT_PAGES and og.get("og:description") != p.metas.get("description", ""):
            err(tag + "og:description이 meta description과 다름")
        og_image = og.get("og:image", "")
        if og_image == OG_IMAGE_URL:
            pass
        elif og_image.startswith(BASE_URL):
            # 글마다 대표 이미지를 따로 두는 경우: 사이트 안의 실제 1200x630 PNG 파일이어야 한다
            img_path = os.path.join(ROOT, og_image[len(BASE_URL):])
            if png_dimensions(img_path) != (1200, 630):
                err(tag + "og:image 파일이 없거나 1200x630 PNG가 아님: " + repr(og_image))
        else:
            err(tag + "og:image가 사이트 이미지 주소가 아님: " + repr(og_image))
        if og.get("og:image:width") != "1200" or og.get("og:image:height") != "630":
            err(tag + "og:image:width/height(1200x630) 없음")
        if not og.get("og:image:alt", "").strip():
            err(tag + "og:image:alt 없음")
        if p.metas.get("twitter:card") != "summary_large_image":
            err(tag + "twitter:card=summary_large_image 없음")
        for key in ("twitter:title", "twitter:description", "twitter:image", "twitter:image:alt"):
            if not p.metas.get(key, "").strip():
                err(tag + key + " 없음")
        if p.metas.get("twitter:title") != og.get("og:title"):
            err(tag + "twitter:title이 og:title과 다름")
        if p.metas.get("twitter:description") != og.get("og:description"):
            err(tag + "twitter:description이 og:description과 다름")
        if p.metas.get("twitter:image") != og_image:
            err(tag + "twitter:image가 og:image와 다름")
        if og_type == "article":
            pub = og.get("article:published_time", "")
            if not re.match(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}([+-]\d{2}:\d{2}|Z)$", pub):
                err(tag + "article:published_time 없음 또는 형식 오류: " + repr(pub))

        # 2.7) 접근성 문의 이메일 창구
        contact_mailto = "mailto:" + PUBLIC_CONTACT_EMAIL
        if not any((l["href"] or "").strip().lower() == contact_mailto for l in p.links):
            err(tag + "문의 이메일 링크 없음: " + contact_mailto)

        # 3) h1 정확히 1개 + 헤딩 계층
        h1_count = sum(1 for lvl, _ in p.headings if lvl == 1)
        if h1_count != 1:
            err(tag + "h1 개수가 %d개 (정확히 1개여야 함)" % h1_count)
        if not p.headings:
            err(tag + "헤딩 없음")
        else:
            levels = [lvl for lvl, _ in p.headings]
            if levels[0] != 1:
                err(tag + "첫 헤딩이 h1이 아님 (h%d)" % levels[0])
            for prev, cur in zip(levels, levels[1:]):
                if cur > prev + 1:
                    err(tag + "헤딩 계층 건너뜀: h%d -> h%d" % (prev, cur))

        # 4) 건너뛰기 링크 두 개 (본문·메뉴)
        if not p.has_skip_link:
            err(tag + '본문으로 바로 가기 링크(class="skip-link" href="#main-content") 없음')
        if not p.has_menu_skip_link:
            err(tag + '메뉴로 바로 가기 링크(class="skip-link" href="#site-menu") 없음')

        # 4.5) 머리글의 화면 설정 접이식 묶음 (기본 접힘)
        if '<details class="display-settings">' not in p.raw_text:
            err(tag + '화면 설정 접이식 묶음(<details class="display-settings">) 없음')
        if '<summary class="tool-button">화면 설정</summary>' not in p.raw_text:
            err(tag + '<summary class="tool-button">화면 설정</summary> 없음')
        if '<details class="display-settings" open' in p.raw_text:
            err(tag + '화면 설정 details가 기본으로 펼쳐져 있음(open 속성은 두지 않음)')
        if '<div class="display-tools js-tools"' in p.raw_text:
            err(tag + '화면 표시 설정 버튼이 접이식 묶음 밖(display-tools js-tools)에 따로 있음')

        # 4.6) 운영자용 올리기 안내 페이지는 검색에서 숨긴다(noindex, 게시판에 링크하지 않음)
        if rel == "edu/how-to-upload.html":
            if "noindex" not in p.metas.get("robots", ""):
                err(tag + '운영자용 안내 페이지에 <meta name="robots" content="noindex">가 없음')

        # 5) 랜드마크·단일 컬럼 레이아웃
        if not p.main_attrs:
            err(tag + "<main> 없음")
        else:
            if p.main_attrs.get("id") != "main-content":
                err(tag + 'main id가 "main-content"가 아님')
            if p.main_attrs.get("tabindex") != "-1":
                err(tag + 'main에 tabindex="-1" 없음')
        if 'class="container single"' not in p.raw_text:
            err(tag + '단일 컬럼 컨테이너(<div class="container single">) 없음')
        if p.aside_count > 0 or '<aside' in p.raw_text:
            err(tag + "사이드바(<aside>)가 남아 있음 — 단일 컬럼 레이아웃이어야 함")
        if "주요 메뉴" not in p.nav_labels:
            err(tag + '<nav aria-label="주요 메뉴"> 없음')
        if p.articles < 1:
            err(tag + "<article> 없음")
        main_nav = next((n for n in p.navs if n["label"] == "주요 메뉴"), None)
        if main_nav is not None:
            if main_nav.get("id") != "site-menu":
                err(tag + '<nav aria-label="주요 메뉴">에 id="site-menu" 없음 (메뉴로 바로 가기 대상)')
            resolved_main = [rel_to_root(resolve_internal(rel, h)[0]) for h in main_nav["hrefs"]]
            if resolved_main != MAIN_NAV_TARGETS:
                err(tag + "메인 메뉴 구성이 다름: %r (기대: %r)" % (resolved_main, MAIN_NAV_TARGETS))
            nav_match = re.search(r'<nav\b[^>]*aria-label="주요 메뉴"[^>]*>(.*?)</nav>', p.raw_text, re.S)
            nav_html = nav_match.group(1) if nav_match else ""
            for num, label in MAIN_NAV_LABELS:
                needle = '<span class="nav-num" aria-hidden="true">%s</span> %s</a>' % (num, label)
                if needle not in nav_html:
                    err(tag + "번호 메뉴 표시가 다름: %s %s" % (num, label))
        if "/" in rel and rel != "posts/index.html":
            # 하위 페이지에는 카테고리 메뉴(글 목록 전용)가 없어야 한다
            if any(n["label"] == "카테고리 메뉴" for n in p.navs):
                err(tag + '하위 페이지에 카테고리 메뉴가 남아 있음 (글 목록 페이지 전용)')
        if rel == "posts/index.html":
            cat_nav = next((n for n in p.navs if n["label"] == "카테고리 메뉴"), None)
            if cat_nav is None:
                err(tag + '<nav aria-label="카테고리 메뉴"> 없음 (글 목록 페이지)')
            else:
                resolved_cat = []
                for h in cat_nav["hrefs"]:
                    target, frag = resolve_internal(rel, h)
                    resolved_cat.append(rel_to_root(target) + (("#" + frag) if frag else ""))
                if resolved_cat != CATEGORY_MENU_TARGETS:
                    err(tag + "카테고리 메뉴 순서·구성이 다름: %r (기대: %r)" % (resolved_cat, CATEGORY_MENU_TARGETS))
        if rel in BOARD_TABLE_PAGES:
            main_match = re.search(r"<main\b.*?</main>", p.raw_text, re.S)
            main_html = main_match.group(0) if main_match else ""
            table_count = main_html.count("<table")
            if table_count < 1:
                err(tag + "본문 <main> 안에 게시판 표(<table>) 없음")
            for col in BOARD_COLUMNS:
                header_count = main_html.count('<th scope="col">%s</th>' % col)
                if header_count != table_count:
                    err(tag + "게시판 표 열 머리글이 다름: %s (%d개 표 / %d개 머리글) — 번호·분류·제목·날짜" % (
                        col, table_count, header_count))
            cat_count = main_html.count('<td class="col-cat">')
            mobile_date_count = main_html.count('class="cat-date-mobile"')
            if cat_count != mobile_date_count:
                err(tag + "게시판 행의 분류 칸에 작은 화면용 날짜(span.cat-date-mobile)가 빠짐: 분류 칸 %d개 / 날짜 %d개" % (
                    cat_count, mobile_date_count))
            hidden_comma_count = main_html.count('<span class="cat-date-mobile"><span aria-hidden="true">, </span>')
            if hidden_comma_count != cat_count:
                err(tag + "게시판 행의 작은 화면용 날짜 앞 쉼표가 aria-hidden 안에 있지 않음: 분류 칸 %d개 / aria-hidden 쉼표 %d개" % (
                    cat_count, hidden_comma_count))
        if rel == "index.html":
            main_match = re.search(r"<main\b.*?</main>", p.raw_text, re.S)
            section_labels = re.findall(r'<section\b[^>]*aria-labelledby="([^"]+)"', main_match.group(0)) if main_match else []
            if not section_labels:
                err(tag + "본문 <main> 안에 aria-labelledby가 있는 <section> 없음")
            elif section_labels[-1] != HOME_LAST_SECTION_LABEL:
                err(tag + "홈 본문의 마지막 섹션이 교육자료(%s)가 아님: 마지막=%r, 순서=%r" % (
                    HOME_LAST_SECTION_LABEL, section_labels[-1], section_labels))

        # 6) aria-current="page"
        current_links = [l for l in p.links if "aria-current" in l["attrs"]]
        for l in current_links:
            if l["attrs"].get("aria-current") != "page":
                err(tag + 'aria-current 값이 "page"가 아님: ' + repr(l["attrs"].get("aria-current")))
        if rel in MAIN_NAV_PAGES:
            if len(current_links) != 1:
                err(tag + 'aria-current="page" 링크가 %d개 (정확히 1개여야 함)' % len(current_links))
            else:
                target, _ = resolve_internal(rel, current_links[0]["href"] or "")
                if rel_to_root(target) != rel:
                    err(tag + 'aria-current="page" 링크가 현재 페이지(%s)가 아님: %s' % (rel, current_links[0]["href"]))
        else:
            if current_links:
                err(tag + '메뉴에 없는 하위 페이지인데 aria-current="page"가 있음')

        # 7) aria-live 안내 영역
        if p.live_polite < 1:
            err(tag + 'aria-live="polite" 안내 영역 없음')

        # 8) 버튼·이미지·id·tabindex
        for b in p.buttons:
            if b.get("type") != "button":
                err(tag + 'button에 type="button" 없음')
        if p.img_missing_alt:
            err(tag + "alt 없는 img %d개" % p.img_missing_alt)
        seen = set()
        for i in p.ids:
            if i in seen:
                err(tag + "중복 id: " + i)
            seen.add(i)
        expected_tab = [("main", "-1", "main-content")]
        if p.tabindex_entries != expected_tab:
            err(tag + "tabindex 사용이 main(-1) 하나로 제한되지 않음: " + repr(p.tabindex_entries))

        # 9) CSS·JS·피드 연결
        if not any(s.endswith("assets/style.css") for s in p.stylesheets):
            err(tag + "style.css 연결 없음")
        if not any(s.endswith("assets/a11y.js") for s in p.scripts):
            err(tag + "a11y.js 연결 없음")
        if not any(rel_ == "alternate" and (href or "").endswith("feed.xml") for rel_, href in p.links_rel):
            err(tag + "Atom 피드 <link rel=alternate> 없음")

        # 9.5) 템플릿 자리표시가 공개 페이지에 남아 있지 않은지
        for marker in ("[플레이스홀더", "[확인 필요"):
            if marker in p.raw_text:
                err(tag + "공개 페이지에 템플릿 자리표시가 남아 있음: " + marker)

        # 10) 링크 이름(명확한 텍스트)과 내부 링크 실존
        for l in p.links:
            href = l["href"]
            text = l["text"] or l["attrs"].get("aria-label", "").strip()
            if not text:
                err(tag + "링크 텍스트 없음: href=" + repr(href))
            elif text.lower() in BANNED_LINK_TEXTS:
                err(tag + '링크 텍스트가 금지 문구("%s"): href=%r' % (text, href))
            if href is None or href.strip() == "":
                err(tag + "href 없는 <a>: text=" + repr(text))
                continue
            href = href.strip()
            split = urlsplit(href)
            if split.scheme in ("http", "https"):
                if split.scheme != "https":
                    err(tag + "외부 링크가 https가 아님: " + href)
                continue
            if split.scheme in ("mailto", "tel"):
                continue
            if split.scheme:
                err(tag + "허용되지 않은 링크 스킴: " + href)
                continue
            target, fragment = resolve_internal(rel, href)
            if not os.path.isfile(target):
                err(tag + "내부 링크 파일 없음: %s -> %s" % (href, rel_to_root(target)))
                continue
            target_rel = rel_to_root(target)
            if fragment:
                if target_rel in pages:
                    if fragment not in all_ids[target_rel]:
                        err(tag + "앵커 대상 id 없음: %s#%s" % (target_rel, fragment))
                else:
                    # HTML이 아닌 파일의 앵커는 확인하지 않음
                    pass

        # 11) 연결 파일(스타일시트·스크립트·피드) 실존
        for asset in p.stylesheets + p.scripts:
            if urlsplit(asset).scheme:
                continue
            target, _ = resolve_internal(rel, asset)
            if not os.path.isfile(target):
                err(tag + "연결 파일 없음: " + asset)
        for rel_, href in p.links_rel:
            if rel_ == "alternate" and href and not urlsplit(href).scheme:
                target, _ = resolve_internal(rel, href)
                if not os.path.isfile(target):
                    err(tag + "피드 파일 없음: " + href)

        notes.append("%-48s h1=%d, 헤딩 %d개, 링크 %d개, id %d개" % (
            rel, h1_count, len(p.headings), len(p.links), len(p.ids)))

    # ---------- CSS 검사 ----------
    css_path = os.path.join(ROOT, "assets/style.css")
    if os.path.isfile(css_path):
        with open(css_path, "r", encoding="utf-8") as fh:
            css = fh.read()
        if css.count("{") != css.count("}"):
            err("style.css 중괄호 짝이 맞지 않음: { %d / } %d" % (css.count("{"), css.count("}")))
        for needle in [
            ":focus-visible",
            "outline: 3px solid var(--focus)",
            "prefers-color-scheme: dark",
            "prefers-reduced-motion: reduce",
            "line-height: 1.75",
            "--measure: 70ch",
            ".skip-link",
            ".skip-links:focus-within",
            'html[data-text-size="large"]',
            'html[data-text-size="xlarge"]',
            '.tool-button[aria-pressed="true"]',
            ".filter-button[aria-pressed=\"true\"]",
            "@media (forced-colors: active)",
            ".container.single",
            ".board-table",
            ".story-list",
            '@media (max-width: 40rem)',
            '.nav-list a[aria-current="page"]',
            ".nav-num",
            ".edu-table",
            ".display-settings",
            ".cat-date-mobile",
            ".edu-empty",
            "--green: #03a94d",
            "--green-deep: #028a3d",
        ]:
            if needle not in css:
                err("style.css에 필요한 규칙 없음: " + needle)
        for banned in [
            ".page-layout",
            ".sidebar",
            "grid-template-areas",
            "grid-template-columns: 17rem",
            ".post-card",
            ".category-card",
            "box-shadow",
            "border-radius: 999px",
        ]:
            if banned in css:
                err("style.css에 걷어낸 2단·사이드바·카드 장식 규칙이 남아 있음: " + banned)

        light_vars = css_block_vars(css, r"(?m)^:root\s*\{")
        dark_vars = css_block_vars(css, r':root:not\(\[data-theme="light"\]\)\s*\{')
        dark_explicit = css_block_vars(css, r'html\[data-theme="dark"\]\s*\{')
        if not light_vars:
            err("style.css에서 :root 변수를 읽지 못함")
        if not dark_vars:
            err('style.css에서 prefers-color-scheme 다크 변수를 읽지 못함')
        if not dark_explicit:
            err("style.css에서 data-theme=dark 변수를 읽지 못함")

        text_pairs = [
            ("text", "bg", "본문 글자/배경"),
            ("text", "surface", "본문 글자/카드 배경"),
            ("muted", "bg", "보조 글자/배경"),
            ("muted", "surface", "보조 글자/카드 배경"),
            ("link", "bg", "링크/배경"),
            ("link", "surface", "링크/카드 배경"),
            ("link-hover", "bg", "링크 호버/배경"),
            ("accent-text", "accent", "눌림 버튼 글자/배경"),
        ]
        ui_pairs = [
            ("focus", "bg", "초점 외곽선/배경"),
            ("border", "bg", "테두리/배경"),
        ]
        for theme_name, palette in [("라이트", light_vars), ("다크(시스템)", dark_vars), ("다크(버튼)", dark_explicit)]:
            for fg, bg, label in text_pairs:
                if fg in palette and bg in palette:
                    ratio = contrast(palette[fg], palette[bg])
                    if ratio < 7.0:
                        err("대비 %.2f:1 < 7:1 — %s %s (%s/%s)" % (ratio, theme_name, label, palette[fg], palette[bg]))
                    else:
                        notes.append("대비 %-6s %-14s %-16s %5.2f:1" % (theme_name, label, palette[fg] + "/" + palette[bg], ratio))
                else:
                    warn("대비 계산에 변수 없음: %s %s %s" % (theme_name, fg, bg))
            for fg, bg, label in ui_pairs:
                if fg in palette and bg in palette:
                    ratio = contrast(palette[fg], palette[bg])
                    if ratio < 3.0:
                        err("대비 %.2f:1 < 3:1 — %s %s" % (ratio, theme_name, label))
                    else:
                        notes.append("대비 %-6s %-14s %-16s %5.2f:1" % (theme_name, label, palette[fg] + "/" + palette[bg], ratio))

    # ---------- JS 검사 ----------
    js_path = os.path.join(ROOT, "assets/a11y.js")
    if os.path.isfile(js_path):
        with open(js_path, "r", encoding="utf-8") as fh:
            js = fh.read()
        for needle in ["third-lens-theme", "third-lens-text-size", 'setAttribute("aria-pressed"', "prefers-color-scheme: dark", "a11y-status", "table.board-table", '"presentation"', 'setAttribute("role", "list")', '"listitem"', '"none"', "max-width: 40rem"]:
            if needle not in js:
                err("a11y.js에 필요한 코드 없음: " + needle)
        if "eval(" in js:
            err("a11y.js에 eval 사용")
        if js.count("{") != js.count("}"):
            warn("a11y.js 중괄호 개수가 다름 (문자열 안 중괄호일 수 있음)")

    # ---------- 교육자료 게시판 (edu.js·materials.json·목록 표) ----------
    edu_js_path = os.path.join(ROOT, "assets/edu.js")
    if os.path.isfile(edu_js_path):
        with open(edu_js_path, "r", encoding="utf-8") as fh:
            edu_js = fh.read()
        for needle in ["data-filter", "aria-pressed", 'setAttribute("hidden"', "edu-count", "edu-search", "edu-empty"]:
            if needle not in edu_js:
                err("edu.js에 필요한 코드 없음: " + needle)
        if "eval(" in edu_js:
            err("edu.js에 eval 사용")
        if edu_js.count("{") != edu_js.count("}"):
            warn("edu.js 중괄호 개수가 다름 (문자열 안 중괄호일 수 있음)")

    materials_path = os.path.join(ROOT, "edu/materials.json")
    edu_materials = []
    if os.path.isfile(materials_path):
        try:
            with open(materials_path, "r", encoding="utf-8") as fh:
                edu_materials = json.load(fh)
        except ValueError as exc:
            err("edu/materials.json JSON 오류: " + str(exc))
            edu_materials = []
        if not isinstance(edu_materials, list):
            err("edu/materials.json 뿌리가 목록이 아님")
            edu_materials = []
    seen_edu_ids = set()
    seen_edu_hrefs = set()
    for idx, item in enumerate(edu_materials, 1):
        label = "edu/materials.json %d번째 항목" % idx
        if not isinstance(item, dict):
            err(label + "이 객체가 아님")
            continue
        for key in ("id", "title", "category", "date", "format", "href", "summary"):
            if not str(item.get(key, "")).strip():
                err(label + "에 " + key + " 값이 없음")
        if item.get("category") not in EDU_CATEGORIES:
            err(label + "의 분류가 허용 목록 밖: " + repr(item.get("category")))
        if not re.match(r"^\d{4}-\d{2}-\d{2}$", str(item.get("date", ""))):
            err(label + "의 date 형식이 YYYY-MM-DD가 아님: " + repr(item.get("date")))
        href = str(item.get("href", ""))
        if href.startswith("https://"):
            pass
        elif href.startswith("http://"):
            err(label + "의 href가 https가 아님: " + href)
        else:
            target = os.path.normpath(os.path.join(ROOT, "edu", href))
            if not os.path.isfile(target):
                err(label + "의 파일이 없음: edu/" + href)
        if item.get("id") in seen_edu_ids:
            err("edu/materials.json id 중복: " + str(item.get("id")))
        seen_edu_ids.add(item.get("id"))
        if href in seen_edu_hrefs:
            err("edu/materials.json href 중복: " + href)
        seen_edu_hrefs.add(href)
        if "edu/index.html" in pages and ('href="%s"' % href) not in pages["edu/index.html"].raw_text:
            err("edu/index.html 목록 표에 빠진 자료: " + href + " — python3 tools/add_edu.py render 로 다시 그리세요")

    if "edu/index.html" in pages:
        edu_text = pages["edu/index.html"].raw_text
        for code in EDU_FILTER_CODES:
            if ('data-filter="%s"' % code) not in edu_text:
                err("edu/index.html에 분류 거르기 버튼 없음: " + code)
        for needle in ['id="edu-search"', '<label for="edu-search"', 'id="edu-count"', 'scope="col">번호<', 'scope="col">분류<', 'scope="col">제목<', 'scope="col">날짜<', 'class="board-table edu-table"', 'EDU_LIST_START', 'EDU_LIST_END']:
            if needle not in edu_text:
                err("edu/index.html에 필요한 요소 없음: " + needle)
        if '<p id="edu-empty" class="edu-empty" role="status" aria-live="polite" hidden>' not in edu_text:
            err("edu/index.html에 표 밖 빈 결과 안내(<p id=\"edu-empty\" role=\"status\" hidden>) 없음")
        edu_table_match = re.search(r'<table\b[^>]*edu-table.*?</table>', edu_text, re.S)
        if edu_table_match and 'edu-empty' in edu_table_match.group(0):
            err("edu/index.html 빈 결과 안내(edu-empty)가 표 안에 남아 있음 — 표 밖으로 빼야 함")
        if '<tr id="edu-empty"' in edu_text:
            err("edu/index.html에 빈 결과 안내 행(<tr id=\"edu-empty\">)이 남아 있음")
        edu_cat_count = edu_text.count('<td class="col-cat">')
        edu_mobile_date_count = edu_text.count('class="cat-date-mobile"')
        if edu_cat_count != edu_mobile_date_count:
            err("edu/index.html 목록 행의 분류 칸에 작은 화면용 날짜(span.cat-date-mobile)가 빠짐: 분류 칸 %d개 / 날짜 %d개" % (
                edu_cat_count, edu_mobile_date_count))
        edu_hidden_comma_count = edu_text.count('<span class="cat-date-mobile"><span aria-hidden="true">, </span>')
        if edu_hidden_comma_count != edu_cat_count:
            err("edu/index.html 목록 행의 작은 화면용 날짜 앞 쉼표가 aria-hidden 안에 있지 않음: 분류 칸 %d개 / aria-hidden 쉼표 %d개" % (
                edu_cat_count, edu_hidden_comma_count))
        if 'how-to-upload.html' in edu_text:
            err("edu/index.html에 운영자용 올리기 안내 링크(how-to-upload.html)가 남아 있음 — 공개 게시판에서는 링크하지 않음")
        for removed_text in ("화면낭독기와 키보드로 따라 할 수 있도록 자료는", "이 게시판에 자료를 올리는 방법은"):
            if removed_text in edu_text:
                err("edu/index.html에 정리해 뺀 올리기 안내 문구가 남아 있음: " + removed_text)
        row_count = len(re.findall(r'<tr data-category="', edu_text))
        if row_count != len(edu_materials):
            err("edu/index.html 목록 행 %d개가 edu/materials.json %d건과 다름 — python3 tools/add_edu.py render 로 다시 그리세요" % (row_count, len(edu_materials)))
        notes.append("교육자료 게시판: 자료 %d건, 목록 행 %d개" % (len(edu_materials), row_count))

    # ---------- feed.xml ----------
    feed_path = os.path.join(ROOT, "feed.xml")
    if os.path.isfile(feed_path):
        try:
            tree = ET.parse(feed_path)
            root_el = tree.getroot()
            ns = "{http://www.w3.org/2005/Atom}"
            if root_el.tag != ns + "feed":
                err("feed.xml 루트가 Atom feed가 아님")
            title_el = root_el.find(ns + "title")
            if title_el is None or (title_el.text or "").strip() != SITE_NAME:
                err("feed.xml title이 '세 번째 렌즈'가 아님")
            if root_el.find(ns + "updated") is None:
                err("feed.xml updated 없음")
            entries = root_el.findall(ns + "entry")
            if not entries:
                err("feed.xml entry 없음")
            for entry in entries:
                link_el = entry.find(ns + "link")
                href = link_el.get("href") if link_el is not None else ""
                if not href.startswith(BASE_URL):
                    err("feed.xml entry 링크가 사이트 주소가 아님: " + href)
                    continue
                rel = href[len(BASE_URL):]
                if rel.endswith("/"):
                    rel = rel + "index.html"
                if rel and not os.path.isfile(os.path.join(ROOT, rel)):
                    err("feed.xml entry 링크 파일 없음: " + href)
            edu_entry_links = []
            for entry in entries:
                link_el = entry.find(ns + "link")
                if link_el is not None:
                    edu_entry_links.append(link_el.get("href") or "")
            if not any(h.startswith(BASE_URL + "edu/") for h in edu_entry_links):
                err("feed.xml에 교육자료(/edu/) entry 없음")
            notes.append("feed.xml: entry %d개, Atom 형식 정상" % len(entries))
        except ET.ParseError as exc:
            err("feed.xml XML 오류: " + str(exc))

    # ---------- sitemap.xml ----------
    sitemap_path = os.path.join(ROOT, "sitemap.xml")
    if os.path.isfile(sitemap_path):
        try:
            tree = ET.parse(sitemap_path)
            root_el = tree.getroot()
            ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
            locs = [e.text.strip() for e in root_el.findall(ns + "url/" + ns + "loc") if e.text]
            if not locs:
                err("sitemap.xml loc 없음")
            for loc in locs:
                if not loc.startswith(BASE_URL):
                    err("sitemap.xml 주소가 사이트 기준이 아님: " + loc)
                    continue
                rel = loc[len(BASE_URL):]
                if rel.endswith("/"):
                    rel = rel + "index.html"
                if rel and not os.path.isfile(os.path.join(ROOT, rel)):
                    err("sitemap.xml 파일 없음: " + loc)
            for required in [BASE_URL + "edu/", BASE_URL + "edu/2026-12-26-brainy-cleaner-guide.html"]:
                if required not in locs:
                    err("sitemap.xml에 빠진 주소: " + required)
            if any(loc.endswith("/edu/how-to-upload.html") for loc in locs):
                err("sitemap.xml에 운영자용 edu/how-to-upload.html이 남아 있음 — 공개 목록에서 뺌")
            for item in edu_materials:
                if isinstance(item, dict):
                    href = str(item.get("href", ""))
                    if href.endswith(".html") and not href.startswith("https://"):
                        need = BASE_URL + "edu/" + href
                        if need not in locs:
                            err("sitemap.xml에 빠진 교육자료 주소: " + need)
            notes.append("sitemap.xml: URL %d개 정상" % len(locs))
        except ET.ParseError as exc:
            err("sitemap.xml XML 오류: " + str(exc))

    # ---------- robots.txt ----------
    robots_path = os.path.join(ROOT, "robots.txt")
    if os.path.isfile(robots_path):
        with open(robots_path, "r", encoding="utf-8") as fh:
            robots = fh.read()
        if "Allow: /" not in robots:
            err("robots.txt에 Allow: / 없음")
        if "Sitemap: " + BASE_URL + "sitemap.xml" not in robots:
            err("robots.txt에 Sitemap 주소 없음")

    # ---------- 개인정보 패턴 (사이트 파일 전체) ----------
    scan_exts = {".html", ".css", ".js", ".xml", ".txt", ".md", ".py", ".json"}
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if not d.startswith(".")]
        for name in filenames:
            if os.path.splitext(name)[1].lower() not in scan_exts:
                continue
            if name == "check_site.py":
                continue
            path = os.path.join(dirpath, name)
            with open(path, "r", encoding="utf-8", errors="ignore") as fh:
                content = fh.read()
            for pattern, label in [
                (r"[\w.+-]+@gmail\.com", "개인 지메일 주소"),
                (r"[\w.+-]+@naver\.com", "개인 네이버 메일 주소"),
                (r"\b01[0-9][-\s]?\d{3,4}[-\s]?\d{4}\b", "휴대폰 번호"),
            ]:
                for m in re.finditer(pattern, content):
                    found = m.group(0).strip()
                    if label == "개인 지메일 주소" and found.lower() in ALLOWED_PUBLIC_EMAILS:
                        continue
                    err("%s에 %s로 보이는 문자열: %s" % (rel_to_root(path), label, found))

    # ---------- 출력 ----------
    print("=" * 72)
    print("세 번째 렌즈 정적 블로그 자동 점검 결과 (" + ROOT + ")")
    print("=" * 72)
    for line in notes:
        print("  · " + line)
    print("-" * 72)
    if warnings:
        print("주의 %d개:" % len(warnings))
        for w in warnings:
            print("  ! " + w)
    if errors:
        print("오류 %d개:" % len(errors))
        for e in errors:
            print("  ✗ " + e)
        print("-" * 72)
        print("결과: 오류 %d개 — 수정 후 다시 실행하세요." % len(errors))
        return 1
    print("결과: 모든 점검 통과 (오류 0개, 페이지 %d개)" % len(html_pages))
    return 0


if __name__ == "__main__":
    sys.exit(main())
