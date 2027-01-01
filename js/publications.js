(function () {
  var root = document.getElementById("pub-app");
  if (!root) return;

  var lang = root.getAttribute("data-lang") === "en" ? "en" : "zh";
  var empty = document.getElementById("pub-empty");
  var search = document.getElementById("pub-search");
  var yearSelect = document.getElementById("pub-year");
  var clearBtn = document.getElementById("pub-clear");
  var categories = Array.prototype.slice.call(root.querySelectorAll("details.publication-category"));
  var copy = lang === "en" ? { allYears: "All years" } : { allYears: "全部年份" };

  function fillYears() {
    var years = [];
    root.querySelectorAll("li[data-year]").forEach(function (item) {
      var year = item.getAttribute("data-year");
      if (years.indexOf(year) === -1) years.push(year);
    });
    years.sort(function (a, b) { return Number(b) - Number(a); });
    yearSelect.innerHTML = '<option value="">' + copy.allYears + "</option>" + years.map(function (year) {
      return '<option value="' + year + '">' + year + "</option>";
    }).join("");
  }

  function render() {
    var query = search.value.trim().toLowerCase();
    var year = yearSelect.value;
    var filtering = Boolean(query || year);
    var shown = 0;
    categories.forEach(function (category) {
      var visible = 0;
      category.querySelectorAll("li[data-year]").forEach(function (item) {
        var ok = true;
        if (year && item.getAttribute("data-year") !== year) ok = false;
        if (ok && query && (item.getAttribute("data-search") || "").indexOf(query) === -1) ok = false;
        item.hidden = !ok;
        if (ok) visible += 1;
      });
      category.hidden = visible === 0;
      if (filtering) category.open = visible > 0;
      shown += visible;
      var count = category.querySelector(".publication-count");
      if (count) {
        count.textContent = lang === "en" ? "(" + visible + ")" : "（" + visible + "）";
      }
    });
    empty.hidden = shown !== 0;
  }

  fillYears();
  search.addEventListener("input", render);
  yearSelect.addEventListener("change", render);
  clearBtn.addEventListener("click", function () {
    search.value = "";
    yearSelect.value = "";
    categories.forEach(function (category) { category.open = false; });
    render();
  });
})();
