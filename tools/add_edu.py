#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
세 번째 렌즈 교육자료 게시판 등록 도구

표준 라이브러리만 사용합니다. 교육자료 폴더에서 실행하세요.

  python3 tools/add_edu.py list
      지금 등록된 교육자료를 출력합니다.

  python3 tools/add_edu.py add --title "제목" --category "접근성·보조기기" --format "PDF" \\
      --file "내려받은자료.pdf" --summary "한 줄 설명" --keywords "검색어, 검색어"
      파일을 edu/files/로 복사하고 목록·홈 최신 칸·사이트맵을 갱신한 뒤 자동 점검을 돌립니다.

  python3 tools/add_edu.py add --title "제목" --category "AI 활용" --format "HTML 문서" \\
      --href "2026-12-27-slug.html" --summary "한 줄 설명"
      edu 폴더 안에 이미 만든 HTML 페이지를 목록에 올립니다.

  python3 tools/add_edu.py add --title "제목" --category "개발·도구" --format "웹 페이지" \\
      --url "https://example.com/material"
      다른 곳에 공개된 자료를 링크로 올립니다.

  python3 tools/add_edu.py render
      edu/materials.json을 바탕으로 edu/index.html의 목록 표와
      index.html의 최신 교육자료 칸을 다시 그립니다.
"""

import argparse
import datetime
import html
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EDU_DIR = os.path.join(ROOT, "edu")
FILES_DIR = os.path.join(EDU_DIR, "files")
MATERIALS_PATH = os.path.join(EDU_DIR, "materials.json")
EDU_INDEX = os.path.join(EDU_DIR, "index.html")
HOME_INDEX = os.path.join(ROOT, "index.html")
SITEMAP = os.path.join(ROOT, "sitemap.xml")
BASE_URL = "https://brainy2357.github.io/"

# (화면에 보이는 분류 이름, 거르기 코드)
CATEGORIES = [
    ("AI 활용", "ai"),
    ("접근성·보조기기", "access"),
    ("개발·도구", "dev"),
    ("기타", "etc"),
]
CATEGORY_CODES = {name: code for name, code in CATEGORIES}
CODE_TO_CATEGORY = {code: name for name, code in CATEGORIES}

LIST_START = "<!-- EDU_LIST_START -->"
LIST_END = "<!-- EDU_LIST_END -->"
LATEST_START = "<!-- EDU_LATEST_START -->"
LATEST_END = "<!-- EDU_LATEST_END -->"

FORMAT_BY_EXT = {
    ".pdf": "PDF",
    ".hwp": "HWP",
    ".hwpx": "HWPX",
    ".txt": "TXT",
    ".zip": "ZIP",
    ".html": "HTML 문서",
    ".htm": "HTML 문서",
    ".docx": "DOCX",
    ".pptx": "PPTX",
    ".xlsx": "XLSX",
    ".mp3": "MP3",
}


def load_materials():
    if not os.path.isfile(MATERIALS_PATH):
        return []
    with open(MATERIALS_PATH, "r", encoding="utf-8") as fh:
        data = json.load(fh)
    if not isinstance(data, list):
        raise SystemExit("edu/materials.json의 뿌리는 목록([])이어야 합니다.")
    return data


def save_materials(materials):
    ordered = sorted(materials, key=lambda m: (m.get("date", ""), m.get("title", "")), reverse=True)
    with open(MATERIALS_PATH, "w", encoding="utf-8") as fh:
        json.dump(ordered, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    return ordered


def link_for(material, link_prefix):
    href = material.get("href", "")
    if href.startswith("https://"):
        return href
    return link_prefix + href


def summary_line(material):
    """제목 아래 한 줄 설명: '문서 형식 · 한 줄 설명'"""
    fmt = (material.get("format") or "").strip()
    summary = (material.get("summary") or "").strip()
    if fmt and summary:
        return fmt + " · " + summary
    return fmt or summary


def korean_date(iso_date):
    """'2026-12-26' → '2026년 12월 26일'. 작은 화면 카드에서 분류 옆에 붙는 날짜."""
    parts = str(iso_date).split("-")
    if len(parts) == 3 and all(p.isdigit() for p in parts):
        return "%d년 %d월 %d일" % (int(parts[0]), int(parts[1]), int(parts[2]))
    return str(iso_date)


def row_html(material, number):
    """게시판 표 한 행: 번호 | 분류 | 제목(+형식·설명) | 날짜

    분류 칸 안의 span.cat-date-mobile은 작은 화면(카드 모양)에서만 보이는 날짜다.
    PC의 표 모양에서는 숨겨져 날짜 칸(col-date)이 따로 읽히고,
    작은 화면에서는 분류와 날짜가 한 줄로 읽히도록 한다.
    분류와 날짜 사이의 쉼표는 눈으로만 구분하도록 aria-hidden 안에 두어
    화면낭독기가 읽지 않게 한다.
    """
    category = material["category"]
    code = CATEGORY_CODES[category]
    title = html.escape(material["title"], quote=True)
    sub = html.escape(summary_line(material), quote=True)
    href = html.escape(material["href"], quote=True)
    date = html.escape(material["date"], quote=True)
    date_mobile = html.escape(korean_date(material["date"]), quote=True)
    keywords = html.escape(
        ("%s %s %s" % (material.get("keywords", ""), category, material.get("format", ""))).lower(),
        quote=True,
    )
    return (
        '<tr data-category="%s" data-keywords="%s">\n'
        '  <td class="col-num">%d</td>\n'
        '  <td class="col-cat"><span class="badge">%s</span><span class="cat-date-mobile"><span aria-hidden="true">, </span>%s</span></td>\n'
        '  <td class="col-title"><a href="%s">%s</a><span class="row-summary">%s</span></td>\n'
        '  <td class="col-date"><time datetime="%s">%s</time></td>\n'
        "</tr>"
    ) % (code, keywords, number, html.escape(category, quote=True), date_mobile, href, title, sub, date, date)


def render_rows(materials):
    total = len(materials)
    rows = [row_html(m, total - i) for i, m in enumerate(materials)]
    return "\n".join(rows)


def render_latest(materials, link_prefix="edu/"):
    """홈의 최신 교육자료 게시판 표 (최신 2건, 번호는 전체 기준)"""
    latest = materials[:2]
    if not latest:
        return '      <p>아직 등록된 교육자료가 없습니다.</p>'
    total = len(materials)
    lines = [
        '      <div class="board-wrap">',
        '        <table class="board-table">',
        '          <caption>교육자료 최신 글 — 번호, 분류, 제목, 날짜 순</caption>',
        '          <thead>',
        '            <tr>',
        '              <th scope="col">번호</th>',
        '              <th scope="col">분류</th>',
        '              <th scope="col">제목</th>',
        '              <th scope="col">날짜</th>',
        '            </tr>',
        '          </thead>',
        '          <tbody>',
    ]
    for i, m in enumerate(latest):
        date = html.escape(m["date"], quote=True)
        date_mobile = html.escape(korean_date(m["date"]), quote=True)
        lines.append('            <tr>')
        lines.append('              <td class="col-num">%d</td>' % (total - i))
        lines.append(
            '              <td class="col-cat"><span class="badge">%s</span><span class="cat-date-mobile"><span aria-hidden="true">, </span>%s</span></td>'
            % (html.escape(m["category"], quote=True), date_mobile)
        )
        lines.append(
            '              <td class="col-title"><a href="%s">%s</a><span class="row-summary">%s</span></td>'
            % (
                html.escape(link_for(m, link_prefix), quote=True),
                html.escape(m["title"], quote=True),
                html.escape(summary_line(m), quote=True),
            )
        )
        lines.append(
            '              <td class="col-date"><time datetime="%s">%s</time></td>' % (date, date)
        )
        lines.append('            </tr>')
    lines += [
        '          </tbody>',
        '        </table>',
        '      </div>',
    ]
    return "\n".join(lines)


def replace_marked(path, start, end, inner):
    with open(path, "r", encoding="utf-8") as fh:
        text = fh.read()
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.S)
    if not pattern.search(text):
        raise SystemExit("표시를 찾지 못했습니다: %s (%s)" % (path, start))
    text = pattern.sub(lambda _m: start + "\n" + inner + "\n" + end, text)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


def update_count(materials):
    with open(EDU_INDEX, "r", encoding="utf-8") as fh:
        text = fh.read()
    pattern = re.compile(
        r'(<p id="edu-count"[^>]*>).*?(</p>)', re.S
    )
    if not pattern.search(text):
        raise SystemExit("edu/index.html에서 edu-count 안내 줄을 찾지 못했습니다.")
    if 'id="edu-empty"' not in text:
        raise SystemExit("edu/index.html에서 빈 결과 안내(p id=\"edu-empty\")를 찾지 못했습니다. 표 밖에 두어야 합니다.")
    message = "전체 %d건을 모두 보여 주고 있습니다." % len(materials)
    text = pattern.sub(lambda m: m.group(1) + message + m.group(2), text, count=1)
    with open(EDU_INDEX, "w", encoding="utf-8") as fh:
        fh.write(text)


def update_marked_blocks(materials):
    replace_marked(EDU_INDEX, LIST_START, LIST_END, render_rows(materials))
    replace_marked(HOME_INDEX, LATEST_START, LATEST_END, render_latest(materials, "edu/"))
    update_count(materials)


def update_sitemap(material):
    href = material.get("href", "")
    if href.startswith("https://") or not href.endswith(".html"):
        return False
    loc = BASE_URL + "edu/" + urllib.parse.quote(href)
    with open(SITEMAP, "r", encoding="utf-8") as fh:
        text = fh.read()
    if "<loc>%s</loc>" % loc in text:
        return False
    date = html.escape(material["date"], quote=True)
    block = (
        "  <url>\n"
        "    <loc>%s</loc>\n"
        "    <lastmod>%s</lastmod>\n"
        "  </url>\n" % (loc, date)
    )
    text = text.replace("</urlset>", block + "</urlset>")
    with open(SITEMAP, "w", encoding="utf-8") as fh:
        fh.write(text)
    return True


def normalize_category(value):
    value = (value or "").strip()
    if value in CATEGORY_CODES:
        return value
    if value in CODE_TO_CATEGORY:
        return CODE_TO_CATEGORY[value]
    raise SystemExit(
        "분류는 다음 중 하나여야 합니다: " + ", ".join(name for name, _ in CATEGORIES)
    )


def slugify_filename(name):
    base = os.path.basename(name).strip().replace(" ", "-")
    return re.sub(r"[^\w.\-가-힣]", "", base)


def cmd_list(_args):
    materials = load_materials()
    if not materials:
        print("등록된 교육자료가 없습니다.")
        return 0
    print("등록된 교육자료 %d건" % len(materials))
    for i, m in enumerate(materials, 1):
        print("  %d. [%s] %s (%s, %s, %s) -> %s" % (
            i, m["category"], m["title"], m["date"], m.get("format", ""), m.get("id", ""), m["href"]))
    return 0


def cmd_render(_args):
    materials = load_materials()
    update_marked_blocks(materials)
    print("목록을 다시 그렸습니다: edu/index.html, index.html (교육자료 %d건)" % len(materials))
    return 0


def cmd_add(args):
    materials = load_materials()
    title = args.title.strip()
    if not title:
        raise SystemExit("--title을 적어 주세요.")
    category = normalize_category(args.category)
    date = args.date or datetime.date.today().isoformat()
    try:
        datetime.date.fromisoformat(date)
    except ValueError:
        raise SystemExit("--date는 YYYY-MM-DD 형식이어야 합니다: " + date)

    href = ""
    if args.file:
        if not os.path.isfile(args.file):
            raise SystemExit("파일을 찾을 수 없습니다: " + args.file)
        os.makedirs(FILES_DIR, exist_ok=True)
        filename = slugify_filename(args.file)
        if not filename:
            raise SystemExit("파일 이름을 쓸 수 없습니다: " + args.file)
        target = os.path.join(FILES_DIR, filename)
        if os.path.exists(target) and not args.force:
            raise SystemExit("같은 이름의 파일이 이미 있습니다(--force로 덮어쓰기): edu/files/" + filename)
        shutil.copyfile(args.file, target)
        href = "files/" + filename
    elif args.url:
        if not args.url.startswith("https://"):
            raise SystemExit("--url은 https:// 주소여야 합니다.")
        href = args.url.strip()
    elif args.href:
        href = args.href.strip().lstrip("/")
        if href.startswith("edu/"):
            href = href[len("edu/"):]
        if href.startswith("https://"):
            raise SystemExit("외부 주소는 --url로 적어 주세요.")
        if not os.path.isfile(os.path.join(EDU_DIR, href)):
            raise SystemExit("edu 폴더에 그 파일이 없습니다: edu/" + href)
    else:
        raise SystemExit("--file, --url, --href 중 하나를 적어 주세요.")

    if any(m.get("href") == href for m in materials):
        raise SystemExit("이미 같은 주소로 등록된 자료가 있습니다: " + href)

    fmt = (args.format or "").strip()
    if not fmt:
        fmt = FORMAT_BY_EXT.get(os.path.splitext(href)[1].lower(), "문서")
    if not args.summary.strip():
        raise SystemExit("--summary(한 줄 설명)를 적어 주세요. 목록과 검색에 쓰입니다.")

    base_id = os.path.splitext(os.path.basename(href))[0]
    base_id = re.sub(r"[^a-z0-9\-가-힣]+", "-", base_id.lower()).strip("-") or "material"
    material_id = base_id
    n = 2
    existing_ids = {m.get("id") for m in materials}
    while material_id in existing_ids:
        material_id = "%s-%d" % (base_id, n)
        n += 1

    material = {
        "id": material_id,
        "title": title,
        "category": category,
        "date": date,
        "format": fmt,
        "href": href,
        "summary": args.summary.strip(),
        "keywords": args.keywords.strip(),
    }
    materials.append(material)
    materials = save_materials(materials)
    update_marked_blocks(materials)
    sitemap_updated = update_sitemap(material)

    print("등록 완료: [%s] %s" % (category, title))
    print("  주소: edu/%s" % href if not href.startswith("https://") else "  주소: %s" % href)
    print("  날짜: %s, 형식: %s" % (date, fmt))
    print("  edu/materials.json, edu/index.html, index.html 갱신%s" % (
        ", sitemap.xml 갱신" if sitemap_updated else ""))

    if args.no_check:
        return 0
    checker = os.path.join(ROOT, "tools", "check_site.py")
    print("자동 점검 실행: python3 tools/check_site.py")
    return subprocess.call([sys.executable, checker], cwd=ROOT)


def build_parser():
    parser = argparse.ArgumentParser(description="세 번째 렌즈 교육자료 게시판 등록 도구")
    sub = parser.add_subparsers(dest="command")

    p_list = sub.add_parser("list", help="등록된 교육자료 출력")
    p_list.set_defaults(func=cmd_list)

    p_render = sub.add_parser("render", help="목록 표와 홈 최신 칸을 다시 그림")
    p_render.set_defaults(func=cmd_render)

    p_add = sub.add_parser("add", help="새 교육자료 등록")
    p_add.add_argument("--title", required=True, help="자료 제목")
    p_add.add_argument("--category", required=True, help="분류: " + " / ".join(n for n, _ in CATEGORIES))
    p_add.add_argument("--format", default="", help="형식 표시 (예: PDF, HTML 문서). 생략하면 확장자로 정합니다.")
    p_add.add_argument("--date", default="", help="등록일 YYYY-MM-DD (기본: 오늘)")
    p_add.add_argument("--summary", required=True, help="목록에 보일 한 줄 설명")
    p_add.add_argument("--keywords", default="", help="검색에 쓰일 낱말 (쉼표로 구분)")
    p_add.add_argument("--file", default="", help="올릴 파일 경로 (edu/files/로 복사)")
    p_add.add_argument("--url", default="", help="다른 곳의 공개 https 주소")
    p_add.add_argument("--href", default="", help="edu 폴더 안의 HTML 페이지 파일 이름")
    p_add.add_argument("--force", action="store_true", help="같은 이름 파일 덮어쓰기")
    p_add.add_argument("--no-check", action="store_true", help="등록 뒤 자동 점검을 건너뛰기")
    p_add.set_defaults(func=cmd_add)

    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if not getattr(args, "func", None):
        parser.print_help()
        return 1
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
