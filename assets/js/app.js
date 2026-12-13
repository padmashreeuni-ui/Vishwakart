/* =========================================================================
   VISHWAKART — interaction layer

   One script serves every page. Every block checks for its own markup first,
   so a page that lacks a feature simply skips it.
   ========================================================================= */
(function () {
  "use strict";

  var $ = function (sel, root) { return (root || document).querySelector(sel); };
  var $$ = function (sel, root) {
    return Array.prototype.slice.call((root || document).querySelectorAll(sel));
  };

  /* ------------------------------------------------------------------ *
   * Toast
   * ------------------------------------------------------------------ */
  var toastTimer;

  function toast(message, icon) {
    var el = $(".toast");
    if (!el) {
      el = document.createElement("div");
      el.className = "toast";
      el.setAttribute("role", "status");
      el.innerHTML =
        '<svg width="15" height="15" aria-hidden="true"><use href="#i-check"/></svg>' +
        '<span data-toast-text></span>';
      document.body.appendChild(el);
    }
    $("use", el).setAttribute("href", "#" + (icon || "i-check"));
    $("[data-toast-text]", el).textContent = message;
    el.classList.add("is-visible");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { el.classList.remove("is-visible"); }, 2600);
  }

  /* ------------------------------------------------------------------ *
   * Header counters
   * One helper owns the number, the filled state and the bump, so the
   * three can never drift apart.
   * ------------------------------------------------------------------ */
  function makeCounter(valueSelector, toolName) {
    var out = $(valueSelector);
    var tool = $('[data-tool="' + toolName + '"]');
    var count = out ? parseInt(out.textContent, 10) || 0 : 0;

    function render(bump) {
      if (out) out.textContent = String(count);
      if (tool) tool.classList.toggle("is-filled", count > 0);
      if (bump && out) {
        out.classList.remove("is-bumped");
        void out.offsetWidth;            // restart the animation
        out.classList.add("is-bumped");
      }
    }

    render(false);
    return {
      add: function (delta) {
        count = Math.max(0, count + delta);
        render(true);
        return count;
      }
    };
  }

  var savedCount = makeCounter("[data-wish-count]", "saved");
  var bagCount = makeCounter("[data-bag-count]", "bag");

  /* Brief confirmation on the button that was clicked, so the feedback
     appears where the eye already is rather than only in the corner. */
  function confirmOn(btn) {
    if (btn.dataset.busy) return;
    var original = btn.textContent;
    btn.dataset.busy = "1";
    btn.classList.add("is-done");
    btn.textContent = "Added";
    setTimeout(function () {
      btn.textContent = original;
      btn.classList.remove("is-done");
      delete btn.dataset.busy;
    }, 1400);
  }

  /* ------------------------------------------------------------------ *
   * Save for later
   * ------------------------------------------------------------------ */
  $$("[data-fav]").forEach(function (btn) {
    btn.addEventListener("click", function (e) {
      e.preventDefault();
      e.stopPropagation();
      var wasSaved = btn.getAttribute("aria-pressed") === "true";
      var name = btn.dataset.fav || "Item";
      btn.setAttribute("aria-pressed", String(!wasSaved));
      btn.setAttribute(
        "aria-label",
        wasSaved ? "Save " + name + " for later" : "Remove " + name + " from saved"
      );
      savedCount.add(wasSaved ? -1 : 1);
      toast(wasSaved ? "Removed from saved" : name + " saved for later", "i-save");
    });
  });

  /* ------------------------------------------------------------------ *
   * Add to bag
   * ------------------------------------------------------------------ */
  $$("[data-add]").forEach(function (btn) {
    btn.addEventListener("click", function (e) {
      e.preventDefault();
      e.stopPropagation();
      var qty = $("[data-qty-value]");
      var n = btn.hasAttribute("data-add-qty") && qty ? parseInt(qty.value, 10) || 1 : 1;
      bagCount.add(n);
      confirmOn(btn);
      toast((btn.dataset.add || "Item") + " added to bag", "i-bag");
    });
  });

  /* ------------------------------------------------------------------ *
   * Sticky header
   * ------------------------------------------------------------------ */
  var header = $(".header");
  if (header) {
    var onScroll = function () { header.classList.toggle("is-stuck", window.scrollY > 8); };
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  /* ------------------------------------------------------------------ *
   * Institute switcher
   * ------------------------------------------------------------------ */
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
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") closeInst();
    });

    $$("[data-inst-opt]", instPanel).forEach(function (opt) {
      opt.addEventListener("click", function () {
        $$("[data-inst-opt]", instPanel).forEach(function (o) {
          o.setAttribute("aria-pressed", "false");
        });
        opt.setAttribute("aria-pressed", "true");
        var label = $("[data-inst-label]");
        if (label) label.textContent = opt.dataset.instOpt;
        closeInst();
        toast("Showing " + opt.dataset.instOpt, "i-pin");
      });
    });
  }

  /* ------------------------------------------------------------------ *
   * Horizontal rails
   * ------------------------------------------------------------------ */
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
    prev.addEventListener("click", function () {
      rail.scrollBy({ left: -step(), behavior: "smooth" });
    });
    next.addEventListener("click", function () {
      rail.scrollBy({ left: step(), behavior: "smooth" });
    });
    rail.addEventListener("scroll", sync, { passive: true });
    window.addEventListener("resize", sync);
    sync();
  });

  /* ------------------------------------------------------------------ *
   * Tab groups — filter the target grid or rail by data-cat
   * ------------------------------------------------------------------ */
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

  /* ------------------------------------------------------------------ *
   * Accordions
   * ------------------------------------------------------------------ */
  $$("[data-acc]").forEach(function (head) {
    var panel = head.nextElementSibling;
    if (!panel) return;
    head.addEventListener("click", function () {
      var open = head.getAttribute("aria-expanded") === "true";
      head.setAttribute("aria-expanded", String(!open));
      panel.classList.toggle("is-open", !open);
    });
  });

  /* ------------------------------------------------------------------ *
   * Quantity stepper
   * ------------------------------------------------------------------ */
  var qtyValue = $("[data-qty-value]");
  if (qtyValue) {
    $$("[data-qty]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var delta = btn.dataset.qty === "up" ? 1 : -1;
        var next = Math.min(20, Math.max(1, (parseInt(qtyValue.value, 10) || 1) + delta));
        qtyValue.value = next;
        qtyValue.textContent = next;
      });
    });
  }

  /* ------------------------------------------------------------------ *
   * Product gallery
   * ------------------------------------------------------------------ */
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

  /* ------------------------------------------------------------------ *
   * Single-choice groups — variants, terms, swatches
   * ------------------------------------------------------------------ */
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

  /* ------------------------------------------------------------------ *
   * Mobile filters
   * ------------------------------------------------------------------ */
  var filterToggle = $("[data-filter-toggle]");
  var filterPanel = $("[data-filters]");
  if (filterToggle && filterPanel) {
    filterToggle.addEventListener("click", function () {
      var open = filterPanel.classList.toggle("is-open");
      filterToggle.setAttribute("aria-expanded", String(open));
    });
  }

  /* ------------------------------------------------------------------ *
   * Prototype forms
   * ------------------------------------------------------------------ */
  $$("[data-demo-form]").forEach(function (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      form.reset();
      toast(form.dataset.demoForm || "Thanks", "i-check");
    });
  });

  /* ------------------------------------------------------------------ *
   * Reveal on scroll
   * ------------------------------------------------------------------ */
  var revealables = $$(".reveal");
  if (revealables.length && "IntersectionObserver" in window) {
    var io = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-in");
            io.unobserve(entry.target);
          }
        });
      },
      { rootMargin: "0px 0px -6% 0px", threshold: 0.06 }
    );
    revealables.forEach(function (el) { io.observe(el); });
  } else {
    revealables.forEach(function (el) { el.classList.add("is-in"); });
  }

  /* ------------------------------------------------------------------ *
   * Marquee — duplicate the track so the loop is seamless
   * ------------------------------------------------------------------ */
  $$(".marquee").forEach(function (m) {
    var track = $(".marquee__track", m);
    if (track) m.appendChild(track.cloneNode(true));
  });
})();
