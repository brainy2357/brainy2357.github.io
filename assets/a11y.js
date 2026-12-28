/* =========================================================
   세 번째 렌즈 — 접근성 도구 (의존성 없음, 소형 스크립트)
   · 고대비 다크/라이트 전환 버튼 (aria-pressed)
   · 글자 크기 3단계 버튼 (기본 / 크게 / 아주 크게)
   · 설정은 localStorage에 저장 (실패해도 기본 열람에는 영향 없음)
   · 상태 변경 시 aria-live="polite" 영역으로 짧게 안내
   ========================================================= */
(function () {
  "use strict";

  var THEME_KEY = "third-lens-theme";
  var SIZE_KEY = "third-lens-text-size";
  var root = document.documentElement;
  var statusEl = document.getElementById("a11y-status");
  var themeBtn = document.getElementById("theme-toggle");
  var sizeButtons = Array.prototype.slice.call(
    document.querySelectorAll("[data-text-size]")
  );
  var announceTimer = null;

  function storageGet(key) {
    try {
      return window.localStorage.getItem(key);
    } catch (e) {
      return null;
    }
  }

  function storageSet(key, value) {
    try {
      window.localStorage.setItem(key, value);
    } catch (e) {
      /* 저장이 막힌 환경에서도 화면 전환은 그대로 동작한다. */
    }
  }

  var media =
    typeof window.matchMedia === "function"
      ? window.matchMedia("(prefers-color-scheme: dark)")
      : null;

  function currentTheme() {
    var attr = root.getAttribute("data-theme");
    if (attr === "dark" || attr === "light") {
      return attr;
    }
    return media && media.matches ? "dark" : "light";
  }

  function applyTheme(theme) {
    root.setAttribute("data-theme", theme);
    if (themeBtn) {
      themeBtn.setAttribute("aria-pressed", theme === "dark" ? "true" : "false");
    }
  }

  function announce(message) {
    if (!statusEl) {
      return;
    }
    statusEl.textContent = "";
    if (announceTimer) {
      window.clearTimeout(announceTimer);
    }
    announceTimer = window.setTimeout(function () {
      statusEl.textContent = message;
    }, 60);
  }

  /* ---------- 테마 ---------- */
  var savedTheme = storageGet(THEME_KEY);
  if (savedTheme === "dark" || savedTheme === "light") {
    applyTheme(savedTheme);
  } else if (themeBtn) {
    themeBtn.setAttribute("aria-pressed", currentTheme() === "dark" ? "true" : "false");
  }

  if (themeBtn) {
    themeBtn.addEventListener("click", function () {
      var next = currentTheme() === "dark" ? "light" : "dark";
      applyTheme(next);
      storageSet(THEME_KEY, next);
      announce(
        next === "dark"
          ? "고대비 다크 모드로 전환했습니다."
          : "고대비 라이트 모드로 전환했습니다."
      );
    });
  }

  if (media) {
    var handleSystemChange = function () {
      if (!storageGet(THEME_KEY) && themeBtn) {
        themeBtn.setAttribute(
          "aria-pressed",
          media.matches ? "true" : "false"
        );
      }
    };
    if (typeof media.addEventListener === "function") {
      media.addEventListener("change", handleSystemChange);
    } else if (typeof media.addListener === "function") {
      media.addListener(handleSystemChange);
    }
  }

  /* ---------- 글자 크기 ---------- */
  function normalizeSize(size) {
    return size === "large" || size === "xlarge" ? size : "normal";
  }

  function applyTextSize(size) {
    var next = normalizeSize(size);
    if (next === "normal") {
      root.removeAttribute("data-text-size");
    } else {
      root.setAttribute("data-text-size", next);
    }
    sizeButtons.forEach(function (btn) {
      var value = normalizeSize(btn.getAttribute("data-text-size"));
      btn.setAttribute("aria-pressed", value === next ? "true" : "false");
    });
  }

  if (sizeButtons.length > 0) {
    applyTextSize(storageGet(SIZE_KEY));
    sizeButtons.forEach(function (btn) {
      btn.addEventListener("click", function () {
        var size = normalizeSize(btn.getAttribute("data-text-size"));
        applyTextSize(size);
        storageSet(SIZE_KEY, size);
        if (size === "large") {
          announce("글자 크기를 크게로 바꿨습니다.");
        } else if (size === "xlarge") {
          announce("글자 크기를 아주 크게로 바꿨습니다.");
        } else {
          announce("글자 크기를 기본으로 되돌렸습니다.");
        }
      });
    });
  }

  /* ---------- 작은 화면 게시판 표: 카드 묶음 목록으로 읽히게 역할을 바꾼다 ----------
     마크업은 표 그대로 두고, PC 폭에서는 표 탐색(열 머리글·셀 이동)을 유지한다.
     좁은 화면(40rem 이하)에서는 CSS가 행을 카드로 쌓으므로 표 역할과
     열 머리글(thead)을 낭독에서도 숨기고, 표를 감싼 .board-wrap을 목록(list),
     각 행을 항목(listitem)으로 바꿔 VoiceOver·TalkBack이 목록 탐색으로 건너뛰고
     분류·날짜 → 제목 링크 → 한 줄 설명 순서로 적게 스와이프하게 한다.
     (tbody는 Chrome·Safari 접근성 트리에 내보내지 않는 요소라 tbody 대신
     바깥 묶음에 list 역할을 준다.) 칸(td)은 role="none"으로 두어
     '셀'이라는 안내가 끼어들지 않게 한다. */
  var narrowQuery =
    typeof window.matchMedia === "function"
      ? window.matchMedia("(max-width: 40rem)")
      : null;
  var boardTables = Array.prototype.slice.call(
    document.querySelectorAll("table.board-table")
  );

  function findBoardWrap(table) {
    for (var node = table.parentNode; node && node !== document.body; node = node.parentNode) {
      if (node.className && (" " + node.className + " ").indexOf(" board-wrap ") !== -1) {
        return node;
      }
    }
    return null;
  }

  function setRowRoles(row, mobile) {
    var cells = Array.prototype.slice.call(row.children);
    if (mobile) {
      row.setAttribute("role", "listitem");
      cells.forEach(function (cell) {
        cell.setAttribute("role", "none");
      });
    } else {
      row.removeAttribute("role");
      cells.forEach(function (cell) {
        cell.removeAttribute("role");
      });
    }
  }

  function syncBoardTables() {
    var mobile = !!(narrowQuery && narrowQuery.matches);
    boardTables.forEach(function (table) {
      var head = table.querySelector("thead");
      var body = table.querySelector("tbody");
      var rows = body ? Array.prototype.slice.call(body.querySelectorAll("tr")) : [];
      var wrap = findBoardWrap(table);
      if (mobile) {
        table.setAttribute("role", "presentation");
        if (head) {
          head.setAttribute("aria-hidden", "true");
        }
        if (wrap) {
          wrap.setAttribute("role", "list");
        }
      } else {
        table.removeAttribute("role");
        if (head) {
          head.removeAttribute("aria-hidden");
        }
        if (wrap) {
          wrap.removeAttribute("role");
        }
      }
      rows.forEach(function (row) {
        setRowRoles(row, mobile);
      });
    });
  }

  if (boardTables.length > 0 && narrowQuery) {
    syncBoardTables();
    if (typeof narrowQuery.addEventListener === "function") {
      narrowQuery.addEventListener("change", syncBoardTables);
    } else if (typeof narrowQuery.addListener === "function") {
      narrowQuery.addListener(syncBoardTables);
    }
  }
})();
