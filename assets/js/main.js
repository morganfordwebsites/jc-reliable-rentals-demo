/* JC Reliable Rentals — interactions */
(function () {
  "use strict";

  var BUSINESS = {
    phone: "3309573558",
    phonePretty: "(330) 957-3558",
    whatsapp: "13309573558"
  };

  /* ---------- sticky header ---------- */
  var header = document.querySelector(".header");
  if (header) {
    var onScroll = function () {
      header.classList.toggle("is-stuck", window.scrollY > 12);
    };
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  /* ---------- mobile nav ---------- */
  var burger = document.querySelector(".burger");
  var mobileNav = document.querySelector(".mobile-nav");
  if (burger && mobileNav) {
    burger.addEventListener("click", function () {
      var open = mobileNav.classList.toggle("is-open");
      burger.classList.toggle("is-open", open);
      burger.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  /* ---------- reveal on scroll ---------- */
  var reveals = document.querySelectorAll(".reveal");
  if (reveals.length) {
    if ("IntersectionObserver" in window) {
      var io = new IntersectionObserver(
        function (entries) {
          entries.forEach(function (e) {
            if (e.isIntersecting) {
              e.target.classList.add("is-in");
              io.unobserve(e.target);
            }
          });
        },
        { rootMargin: "0px 0px -8% 0px", threshold: 0.08 }
      );
      reveals.forEach(function (el, i) {
        el.style.transitionDelay = (Math.min(i % 4, 3) * 70) + "ms";
        io.observe(el);
      });
    } else {
      reveals.forEach(function (el) { el.classList.add("is-in"); });
    }
  }

  /* ---------- daily / weekly / monthly price toggle ---------- */
  document.querySelectorAll("[data-ptabs]").forEach(function (group) {
    var card = group.closest(".car") || group.parentElement;
    group.querySelectorAll("button").forEach(function (btn) {
      btn.addEventListener("click", function () {
        group.querySelectorAll("button").forEach(function (b) { b.classList.remove("is-on"); });
        btn.classList.add("is-on");
        var mode = btn.dataset.mode;
        card.querySelectorAll("[data-price]").forEach(function (el) {
          var v = el.dataset[mode] || el.dataset.daily;
          el.innerHTML = v;
        });
        card.querySelectorAll("[data-rate-label]").forEach(function (el) {
          el.textContent = mode === "weekly" ? "/week" : mode === "monthly" ? "/month" : "/day";
        });
      });
    });
  });

  /* ---------- FAQ tabs + accordions ---------- */
  var faqTabs = document.querySelectorAll(".faq-tabs button");
  faqTabs.forEach(function (tab) {
    tab.addEventListener("click", function () {
      faqTabs.forEach(function (t) { t.classList.remove("is-on"); });
      tab.classList.add("is-on");
      document.querySelectorAll(".faq-panel").forEach(function (p) {
        p.classList.toggle("is-on", p.id === tab.dataset.panel);
      });
    });
  });

  document.querySelectorAll(".faq-q").forEach(function (q) {
    q.addEventListener("click", function () {
      var item = q.closest(".faq-item");
      var panel = item.querySelector(".faq-a");
      var isOpen = item.classList.contains("is-open");
      var parent = item.parentElement;
      parent.querySelectorAll(".faq-item.is-open").forEach(function (other) {
        other.classList.remove("is-open");
        other.querySelector(".faq-a").style.maxHeight = "0px";
      });
      if (!isOpen) {
        item.classList.add("is-open");
        panel.style.maxHeight = panel.scrollHeight + 40 + "px";
      }
    });
  });

  /* ---------- fleet filters ---------- */
  var filterBar = document.querySelector("[data-filters]");
  if (filterBar) {
    filterBar.addEventListener("click", function (e) {
      var btn = e.target.closest("button");
      if (!btn) return;
      filterBar.querySelectorAll("button").forEach(function (b) { b.classList.remove("is-on"); });
      btn.classList.add("is-on");
      var f = btn.dataset.filter;
      document.querySelectorAll("[data-cat]").forEach(function (card) {
        card.style.display = f === "all" || card.dataset.cat === f ? "" : "none";
      });
    });
  }

  /* ---------- booking modal ---------- */
  var modal = document.querySelector("#bookModal");
  var modalCar = document.querySelector("#modalCarName");
  var modalInput = document.querySelector("#m_car");
  var lastFocus = null;

  function openModal(car) {
    if (!modal) return;
    lastFocus = document.activeElement;
    if (car) {
      if (modalCar) modalCar.textContent = car;
      if (modalInput) modalInput.value = car;
    }
    modal.classList.add("is-open");
    document.body.style.overflow = "hidden";
    var first = modal.querySelector("input");
    if (first) setTimeout(function () { first.focus(); }, 120);
  }
  function closeModal() {
    if (!modal) return;
    modal.classList.remove("is-open");
    document.body.style.overflow = "";
    if (lastFocus) lastFocus.focus();
  }

  document.addEventListener("click", function (e) {
    var trigger = e.target.closest("[data-book]");
    if (trigger) {
      e.preventDefault();
      openModal(trigger.dataset.book || "");
      return;
    }
    if (e.target.closest("[data-close]") || e.target === modal) closeModal();
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") closeModal();
  });

  /* ---------- forms -> WhatsApp handoff ---------- */
  function collect(form) {
    var data = {};
    form.querySelectorAll("input, select, textarea").forEach(function (el) {
      if (el.name) data[el.name] = el.value.trim();
    });
    return data;
  }

  document.querySelectorAll("[data-request-form]").forEach(function (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var d = collect(form);
      var lines = ["Hi JC Reliable Rentals, I'd like to book a car."];
      if (d.name) lines.push("Name: " + d.name);
      if (d.car) lines.push("Vehicle: " + d.car);
      if (d.car_type) lines.push("Vehicle type: " + d.car_type);
      if (d.pickup) lines.push("Pickup: " + d.pickup);
      if (d.return) lines.push("Return: " + d.return);
      if (d.location) lines.push("Location: " + d.location);
      if (d.email) lines.push("Email: " + d.email);
      if (d.notes) lines.push("Notes: " + d.notes);
      var text = encodeURIComponent(lines.join("\n"));
      var status = form.querySelector(".form-status");
      if (status) {
        status.textContent = "Opening WhatsApp so you can send this to (330) 957-3558…";
        status.classList.add("is-on");
      }
      window.open("https://wa.me/" + BUSINESS.whatsapp + "?text=" + text, "_blank");
    });
  });

  /* ---------- year ---------- */
  document.querySelectorAll("[data-year]").forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });
})();
