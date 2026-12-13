/* =========================================================================
   VISHWAKART — interaction layer
   Guarded throughout, so one script serves every page.
   ========================================================================= */
(function () {
  "use strict";

  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* ---------- sticky header ---------- */
  var header = $(".header");
  if (header) {
    var onScroll = function () { header.classList.toggle("is-stuck", window.scrollY > 8); };
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  /* ---------- institute switcher ---------- */
  var instBtn = $("[data-inst-btn]");
  var instPanel = $("[data-inst-panel]");
  if (instBtn && instPanel) {
    var closeInst = function () {
      instPanel.classList.remove("is-open");
      instBtn.setAttribute("aria-expanded", "false");
    };
    instBtn.addEventListener("click", function (e) {
      e.stopPropagation();
      var open = instPanel.classList.toggle("is-open");
      instBtn.setAttribute("aria-expanded", String(open));
    });
    document.addEventListener("click", function (e) {
      if (!instPanel.contains(e.target)) closeInst();
    });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") closeInst(); });

    $$("[data-inst-opt]", instPanel).forEach(function (opt) {
      opt.addEventListener("click", function () {
        $$("[data-inst-opt]", instPanel).forEach(function (o) { o.setAttribute("aria-pressed", "false"); });
        opt.setAttribute("aria-pressed", "true");
        var label = $("[data-inst-label]");
        if (label) label.textContent = opt.dataset.instOpt;
        closeInst();
        toast("Showing " + opt.dataset.instOpt);
      });
    });
  }

  /* ---------- horizontal rails ---------- */
  $$("[data-rail]").forEach(function (rail) {
    var group = rail.closest("[data-rail-group]") || document;
    var prev = $("[data-rail-prev]", group);
    var next = $("[data-rail-next]", group);
    if (!prev || !next) return;
    var step = function () { return rail.clientWidth * 0.75; };
    var sync = function () {
      prev.disabled = rail.scrollLeft < 8;
      next.disabled = rail.scrollLeft + rail.clientWidth >= rail.scrollWidth - 8;
    };
    prev.addEventListener("click", function () { rail.scrollBy({ left: -step(), behavior: "smooth" }); });
    next.addEventListener("click", function () { rail.scrollBy({ left: step(), behavior: "smooth" }); });
    rail.addEventListener("scroll", sync, { passive: true });
    window.addEventListener("resize", sync);
    sync();
  });

  /* ---------- tab groups ---------- */
  $$("[data-tabs]").forEach(function (group) {
    var tabs = $$("[data-tab]", group);
    var target = group.dataset.tabs;
    tabs.forEach(function (tab) {
      tab.addEventListener("click", function () {
        tabs.forEach(function (t) { t.setAttribute("aria-selected", "false"); });
        tab.setAttribute("aria-selected", "true");
        var key = tab.dataset.tab;
        $$(target + " [data-cat]").forEach(function (item) {
          item.style.display = key === "all" || item.dataset.cat === key ? "" : "none";
        });
      });
    });
  });

  /* ---------- accordions ---------- */
  $$("[data-acc]").forEach(function (head) {
    var panel = head.nextElementSibling;
    if (!panel) return;
    head.addEventListener("click", function () {
      var open = head.getAttribute("aria-expanded") === "true";
      head.setAttribute("aria-expanded", String(!open));
      panel.classList.toggle("is-open", !open);
    });
  });

  /* ---------- wishlist ---------- */
  var wishCount = $("[data-wish-count]");
  var wishes = 0;
  $$("[data-fav]").forEach(function (btn) {
    btn.addEventListener("click", function (e) {
      e.preventDefault(); e.stopPropagation();
      var on = btn.getAttribute("aria-pressed") === "true";
      btn.setAttribute("aria-pressed", String(!on));
      btn.setAttribute("aria-label", on ? "Save to saved items" : "Remove from saved items");
      wishes = Math.max(0, wishes + (on ? -1 : 1));
      if (wishCount) wishCount.textContent = String(wishes);
      if (!on) toast("Saved");
    });
  });

  /* ---------- bag ---------- */
  var bagCount = $("[data-bag-count]");
  var bag = bagCount ? parseInt(bagCount.textContent, 10) || 0 : 0;
  $$("[data-add]").forEach(function (btn) {
    btn.addEventListener("click", function (e) {
      e.preventDefault(); e.stopPropagation();
      var qtyEl = $("[data-qty-value]");
      var n = btn.hasAttribute("data-add-qty") && qtyEl ? parseInt(qtyEl.value, 10) || 1 : 1;
      bag += n;
      if (bagCount) bagCount.textContent = String(bag);
      toast(btn.dataset.add ? btn.dataset.add + " added to bag" : "Added to bag");
    });
  });

  /* ---------- quantity ---------- */
  var qtyValue = $("[data-qty-value]");
  if (qtyValue) {
    $$("[data-qty]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var d = btn.dataset.qty === "up" ? 1 : -1;
        var n = Math.min(20, Math.max(1, (parseInt(qtyValue.value, 10) || 1) + d));
        qtyValue.value = n; qtyValue.textContent = n;
      });
    });
  }

  /* ---------- gallery ---------- */
  var stage = $("[data-gallery-stage]");
  if (stage) {
    $$("[data-thumb]").forEach(function (thumb) {
      thumb.addEventListener("click", function () {
        $$("[data-thumb]").forEach(function (t) { t.setAttribute("aria-selected", "false"); });
        thumb.setAttribute("aria-selected", "true");
        stage.src = thumb.dataset.thumb;
        stage.style.animation = "none";
        void stage.offsetWidth;
        stage.style.animation = "";
      });
    });
  }

  /* ---------- single-choice groups ---------- */
  $$("[data-choice-group]").forEach(function (group) {
    var opts = $$("[data-choice]", group);
    opts.forEach(function (opt) {
      opt.addEventListener("click", function () {
        opts.forEach(function (o) { o.setAttribute("aria-pressed", "false"); });
        opt.setAttribute("aria-pressed", "true");
        var out = $(group.dataset.choiceGroup);
        if (out && opt.dataset.choice) out.textContent = opt.dataset.choice;
      });
    });
  });

  /* ---------- mobile filters ---------- */
  var fToggle = $("[data-filter-toggle]");
  var fPanel = $("[data-filters]");
  if (fToggle && fPanel) {
    fToggle.addEventListener("click", function () {
      var open = fPanel.classList.toggle("is-open");
      fToggle.setAttribute("aria-expanded", String(open));
    });
  }

  /* ---------- demo forms ---------- */
  $$("[data-demo-form]").forEach(function (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault(); form.reset();
      toast(form.dataset.demoForm || "Thanks");
    });
  });

  /* ---------- toast ---------- */
  var toastTimer;
  function toast(message) {
    var el = $(".toast");
    if (!el) {
      el = document.createElement("div");
      el.className = "toast";
      el.setAttribute("role", "status");
      el.innerHTML = '<i></i><span data-toast-text></span>';
      document.body.appendChild(el);
    }
    $("[data-toast-text]", el).textContent = message;
    el.classList.add("is-visible");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { el.classList.remove("is-visible"); }, 2500);
  }

  /* ---------- reveal ---------- */
  var revealables = $$(".reveal");
  if (revealables.length && "IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) { entry.target.classList.add("is-in"); io.unobserve(entry.target); }
      });
    }, { rootMargin: "0px 0px -6% 0px", threshold: 0.06 });
    revealables.forEach(function (el) { io.observe(el); });
  } else {
    revealables.forEach(function (el) { el.classList.add("is-in"); });
  }

  /* ---------- marquee loop ---------- */
  $$(".marquee").forEach(function (m) {
    var track = $(".marquee__track", m);
    if (track) m.appendChild(track.cloneNode(true));
  });
})();
