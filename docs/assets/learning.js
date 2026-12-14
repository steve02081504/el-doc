/* Keep route visits separate from the scroll indicator on individual pages. */
(function () {
  "use strict";

  var STORE_KEY = "el-doc-progress-v1";
  var script = document.currentScript;
  var siteRoot = new URL("../", script ? script.src : window.location.href);

  function store() {
    try {
      var raw = window.localStorage.getItem(STORE_KEY);
      return raw ? JSON.parse(raw) : {};
    } catch (error) {
      return {};
    }
  }

  function remember(data) {
    try {
      window.localStorage.setItem(STORE_KEY, JSON.stringify(data));
    } catch (error) {
      /* private mode: progress is a nice-to-have, not a requirement */
    }
  }

  function siteRelativePath(url) {
    var path = new URL(url, window.location.href).pathname;
    var root = siteRoot.pathname;
    if (path.indexOf(root) === 0) path = path.slice(root.length);
    return path.replace(/index\.html$/, "");
  }

  var groups = {};
  var lessons = new Set();

  function visitCurrentPage() {
    var key = siteRelativePath(window.location.href);
    if (!lessons.has(key)) return;
    var heading = document.querySelector(".md-content h1");
    var data = store();
    data[key] = {
      title: (heading ? heading.textContent : document.title).replace(/¶/g, "").trim(),
      at: Date.now(),
    };
    remember(data);
  }

  function renderProgress() {
    var box = document.querySelector("[data-el-progress]");
    if (!box || !lessons.size) return;
    var data = store();
    var list = box.querySelector("[data-el-routes]");
    list.replaceChildren();
    Object.entries(groups).forEach(function ([name, pages]) {
      var count = pages.filter(function (page) { return data[page]; }).length;
      var link = document.createElement("a");
      link.href = new URL(pages.find(function (page) { return !data[page]; }) || pages[0], siteRoot).href;
      link.textContent = name + " · " + count + " / " + pages.length;
      var meter = document.createElement("progress");
      meter.setAttribute("aria-label", name);
      meter.max = pages.length;
      meter.value = count;
      list.append(link, meter);
    });
    var latest = Array.from(lessons).filter(function (page) { return data[page]; })
      .sort(function (a, b) { return data[b].at - data[a].at; })[0];
    var resume = box.querySelector("[data-el-progress-resume]");
    resume.replaceChildren();
    resume.hidden = !latest;
    if (latest) {
      var link = document.createElement("a");
      link.href = new URL(latest, siteRoot).href;
      link.textContent = data[latest].title;
      resume.append("上次打开的教程 · ", link);
    }
    box.querySelector("[data-el-progress-reset]").onclick = function () {
      remember({});
      renderProgress();
    };
    box.hidden = false;
  }

  var bar = null;
  function ensureBar() {
    if (!bar || !bar.isConnected) {
      bar = document.getElementById("el-readbar");
      if (!bar) {
        bar = document.createElement("div");
        bar.id = "el-readbar";
        bar.className = "el-readbar";
        bar.setAttribute("aria-hidden", "true");
        document.body.appendChild(bar);
      }
    }
    return bar;
  }

  var pending = false;
  function updateBar() {
    pending = false;
    var element = ensureBar();
    var root = document.documentElement;
    var room = root.scrollHeight - window.innerHeight;
    var ratio = room > 0 ? Math.min(1, Math.max(0, window.scrollY / room)) : 0;
    element.style.transform = "scaleX(" + ratio.toFixed(4) + ")";
  }

  function onScroll() {
    if (pending) return;
    pending = true;
    window.requestAnimationFrame(updateBar);
  }

  function render() {
    visitCurrentPage();
    updateBar();
    renderProgress();
  }

  function start() {
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", updateBar);
    if (window.document$ && typeof window.document$.subscribe === "function") {
      window.document$.subscribe(render);
    } else {
      document.addEventListener("DOMContentLoaded", render);
    }
  }

  start();
  fetch(new URL("assets/learning-groups.json", siteRoot))
    .then(function (response) {
      if (!response.ok) throw new Error("learning routes unavailable");
      return response.json();
    })
    .then(function (routes) {
      groups = routes;
      lessons = new Set(Object.values(groups).flat());
      render();
    })
    .catch(function () { /* Keep the scroll indicator usable offline. */ });
})();
