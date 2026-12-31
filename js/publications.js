(function () {
  var root = document.getElementById("pub-app");
  if (!root) return;

  var lang = root.getAttribute("data-lang") === "en" ? "en" : "zh";
  var list = document.getElementById("pub-list");
  var empty = document.getElementById("pub-empty");
  var more = document.getElementById("pub-more");
  var search = document.getElementById("pub-search");
  var yearSelect = document.getElementById("pub-year");
  var memberSelect = document.getElementById("pub-member");
  var clearBtn = document.getElementById("pub-clear");
  var mobileQuery = window.matchMedia("(max-width: 680px)");
  function initialYears() {
    return mobileQuery.matches ? 1 : 2;
  }
  var visibleYears = initialYears();
  var papers = [];
  var doctors = [];

  var copy = lang === "en" ? {
    allYears: "All years",
    allMembers: "All physicians",
    doi: "DOI",
    pubmed: "PubMed"
  } : {
    allYears: "全部年份",
    allMembers: "全部醫師",
    doi: "DOI",
    pubmed: "PubMed"
  };

  function escapeHtml(value) {
    return String(value)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function citation(paper) {
    var loc = String(paper.year);
    if (paper.volume) {
      loc += ";" + paper.volume;
      if (paper.issue) loc += "(" + paper.issue + ")";
    } else if (paper.issue) {
      loc += ";(" + paper.issue + ")";
    }
    if (paper.pages) loc += ":" + paper.pages;
    return paper.journal + ". " + loc + ".";
  }

  function authorsHtml(marked) {
    return marked.split(";").map(function (part) {
      var raw = part.trim();
      var member = raw.slice(-1) === "*";
      var name = member ? raw.slice(0, -1) : raw;
      var safe = escapeHtml(name);
      return member ? '<span class="division-author">' + safe + "</span>" : safe;
    }).join(", ");
  }

  function linkHtml(paper) {
    if (paper.doi) {
      return '<a href="https://doi.org/' + encodeURI(paper.doi) + '">' + copy.doi + "</a>";
    }
    return '<a href="' + escapeHtml(paper.pubmed_url) + '">' + copy.pubmed + "</a>";
  }

  function matches(paper) {
    var query = search.value.trim().toLowerCase();
    var year = yearSelect.value;
    var member = memberSelect.value;
    if (year && String(paper.year) !== year) return false;
    if (member && paper.division_authors_en.indexOf(member) === -1) return false;
    if (!query) return true;
    var haystack = [
      paper.title,
      paper.authors,
      paper.journal,
      String(paper.year),
      paper.doi,
      paper.pmid,
      paper.division_authors.join(" "),
      paper.division_authors_en.join(" ")
    ].join(" ").toLowerCase();
    return haystack.indexOf(query) !== -1;
  }

  function grouped(items) {
    var groups = [];
    var current = null;
    items.forEach(function (paper) {
      if (!current || current.year !== paper.year) {
        current = { year: paper.year, papers: [] };
        groups.push(current);
      }
      current.papers.push(paper);
    });
    return groups;
  }

  function render() {
    var filtered = papers.filter(matches);
    var groups = grouped(filtered);
    var shown = groups.slice(0, visibleYears);
    list.innerHTML = shown.map(function (group) {
      var items = group.papers.map(function (paper) {
        return "<li>" +
          '<p class="pub-authors">' + authorsHtml(paper.authors_marked) + "</p>" +
          '<p class="pub-title">' + escapeHtml(paper.title) + "</p>" +
          '<p class="pub-meta">' + escapeHtml(citation(paper)) + " " + linkHtml(paper) + "</p>" +
          "</li>";
      }).join("");
      return '<section class="pub-year"><h3>' + group.year + '</h3><ul class="pub-list">' + items + "</ul></section>";
    }).join("");
    empty.hidden = filtered.length !== 0;
    more.hidden = shown.length >= groups.length;
  }

  function resetAndRender() {
    visibleYears = initialYears();
    render();
  }

  function fillFilters() {
    var years = [];
    papers.forEach(function (paper) {
      if (years.indexOf(paper.year) === -1) years.push(paper.year);
    });
    yearSelect.innerHTML = '<option value="">' + copy.allYears + "</option>" + years.map(function (year) {
      return '<option value="' + year + '">' + year + "</option>";
    }).join("");
    memberSelect.innerHTML = '<option value="">' + copy.allMembers + "</option>" + doctors.map(function (doctor) {
      var label = lang === "en" ? doctor.en : doctor.zh;
      return '<option value="' + escapeHtml(doctor.en) + '">' + escapeHtml(label) + "</option>";
    }).join("");
  }

  fetch(root.getAttribute("data-src")).then(function (response) {
    if (!response.ok) throw new Error("publications");
    return response.json();
  }).then(function (data) {
    papers = data.papers;
    doctors = data.doctors;
    fillFilters();
    render();
  }).catch(function () {
    empty.hidden = false;
  });

  search.addEventListener("input", resetAndRender);
  yearSelect.addEventListener("change", resetAndRender);
  memberSelect.addEventListener("change", resetAndRender);
  clearBtn.addEventListener("click", function () {
    search.value = "";
    yearSelect.value = "";
    memberSelect.value = "";
    resetAndRender();
  });
  more.addEventListener("click", function () {
    visibleYears += 1;
    render();
  });
})();
