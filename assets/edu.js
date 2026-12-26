/* =========================================================
   세 번째 렌즈 — 교육자료 게시판 거르기·검색 (의존성 없음)
   · 분류 버튼(aria-pressed)과 검색어 입력으로 목록 행을 거릅니다.
   · 결과 건수는 aria-live="polite" 영역에 글로 안내합니다.
   · JavaScript가 꺼지면 이 도구는 숨겨지고 전체 목록이 그대로 보입니다.
   ========================================================= */
(function () {
  "use strict";

  var buttons = Array.prototype.slice.call(
    document.querySelectorAll("[data-filter]")
  );
  var input = document.getElementById("edu-search");
  var countEl = document.getElementById("edu-count");
  var tbody = document.getElementById("edu-list");

  if (!buttons.length || !input || !countEl || !tbody) {
    return;
  }

  var rows = Array.prototype.slice.call(
    tbody.querySelectorAll("tr[data-category]")
  );
  var emptyRow = document.getElementById("edu-empty");
  var state = { filter: "all", query: "" };

  function normalize(text) {
    return (text || "").toLowerCase().replace(/\s+/g, " ").trim();
  }

  function apply() {
    var query = normalize(state.query);
    var shown = 0;

    rows.forEach(function (row) {
      var category = row.getAttribute("data-category") || "";
      var haystack = normalize(
        row.textContent + " " + (row.getAttribute("data-keywords") || "")
      );
      var matchCategory =
        state.filter === "all" || category === state.filter;
      var matchQuery = query === "" || haystack.indexOf(query) !== -1;

      if (matchCategory && matchQuery) {
        row.removeAttribute("hidden");
        shown += 1;
      } else {
        row.setAttribute("hidden", "");
      }
    });

    if (emptyRow) {
      if (shown === 0) {
        emptyRow.removeAttribute("hidden");
      } else {
        emptyRow.setAttribute("hidden", "");
      }
    }

    var total = rows.length;
    if (shown === total) {
      countEl.textContent =
        "전체 " + total + "건을 모두 보여 주고 있습니다.";
    } else {
      countEl.textContent =
        "전체 " + total + "건 중 " + shown + "건을 보여 주고 있습니다.";
    }
  }

  buttons.forEach(function (button) {
    button.addEventListener("click", function () {
      state.filter = button.getAttribute("data-filter") || "all";
      buttons.forEach(function (other) {
        other.setAttribute(
          "aria-pressed",
          other === button ? "true" : "false"
        );
      });
      apply();
    });
  });

  input.addEventListener("input", function () {
    state.query = input.value;
    apply();
  });

  apply();
})();
