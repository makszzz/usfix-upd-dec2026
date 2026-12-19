(() => {
  "use strict";

  const prefersReduced =
    window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Mobile navigation toggle
  const navToggle = document.querySelector("[data-nav-toggle]");
  const nav = document.getElementById("site-nav");
  if (navToggle && nav) {
    navToggle.addEventListener("click", () => {
      const open = document.body.classList.toggle("nav-open");
      navToggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape" && document.body.classList.contains("nav-open")) {
        document.body.classList.remove("nav-open");
        navToggle.setAttribute("aria-expanded", "false");
        navToggle.focus();
      }
    });
  }

  // Close open desktop nav dropdowns when clicking outside
  document.addEventListener("click", (event) => {
    if (!(event.target instanceof Element)) return;
    document.querySelectorAll(".nav-drop[open]").forEach((details) => {
      if (!details.contains(event.target)) {
        details.removeAttribute("open");
      }
    });
  });

  // Pause / Play controls for carousels
  document.querySelectorAll("[data-pause]").forEach((button) => {
    const targetId = button.getAttribute("aria-controls");
    const target = targetId ? document.getElementById(targetId) : null;
    if (!target) return;
    button.addEventListener("click", () => {
      const paused = target.classList.toggle("is-paused");
      button.setAttribute("aria-pressed", paused ? "true" : "false");
      button.textContent = paused ? "Play" : "Pause";
    });
  });

  // Review carousel manual Prev/Next + auto-scroll (when real reviews are present)
  document.querySelectorAll("[data-review-carousel]").forEach((wrapper) => {
    const track = wrapper.querySelector(".reviews-track");
    if (!track) return;
    const prevBtn = wrapper.querySelector("[data-review-prev]");
    const nextBtn = wrapper.querySelector("[data-review-next]");
    const step = () => Math.max(300, Math.round(track.clientWidth * 0.8));

    if (prevBtn) {
      prevBtn.addEventListener("click", () => {
        track.scrollBy({ left: -step(), behavior: prefersReduced ? "auto" : "smooth" });
      });
    }
    if (nextBtn) {
      nextBtn.addEventListener("click", () => {
        const atEnd = track.scrollLeft + track.clientWidth >= track.scrollWidth - 16;
        if (atEnd) {
          track.scrollTo({ left: 0, behavior: prefersReduced ? "auto" : "smooth" });
        } else {
          track.scrollBy({ left: step(), behavior: prefersReduced ? "auto" : "smooth" });
        }
      });
    }

    if (!prefersReduced && track.children.length > 1) {
      setInterval(() => {
        if (track.classList.contains("is-paused") || track.matches(":hover")) return;
        const atEnd = track.scrollLeft + track.clientWidth >= track.scrollWidth - 16;
        track.scrollTo({
          left: atEnd ? 0 : track.scrollLeft + 380,
          behavior: "smooth",
        });
      }, 5500);
    }
  });

  // ScrewFast-style interactive feature tabs
  document.querySelectorAll("[data-tabs]").forEach((container) => {
    const buttons = Array.from(container.querySelectorAll("[data-tab-btn]"));
    const panels = Array.from(container.querySelectorAll("[data-tab-panel]"));
    if (!buttons.length || !panels.length) return;

    const activate = (id) => {
      buttons.forEach((btn) => {
        const active = btn.getAttribute("data-tab-btn") === id;
        btn.classList.toggle("is-active", active);
        btn.setAttribute("aria-selected", active ? "true" : "false");
      });
      panels.forEach((panel) => {
        const active = panel.getAttribute("data-tab-panel") === id;
        panel.classList.toggle("is-active", active);
        panel.hidden = !active;
      });
    };

    buttons.forEach((btn) => {
      btn.addEventListener("click", () => activate(btn.getAttribute("data-tab-btn")));
    });
  });

  // GA4 conversion click tracking (does not claim booking completion)
  function track(name, params) {
    if (typeof window.gtag !== "function") return;
    window.gtag("event", name, params || {});
  }

  document.addEventListener("click", (event) => {
    const link = event.target instanceof Element ? event.target.closest("a") : null;
    if (!link) return;
    const href = link.getAttribute("href") || "";
    if (href.startsWith("tel:")) {
      track("phone_click", { link_url: href, page_path: location.pathname });
    }
    if (link.hasAttribute("data-usfix-booking")) {
      track("book_online_click", { link_url: link.href, page_path: location.pathname });
    }
  });

  // Contact lead form interaction tracking
  const leadFrame = document.getElementById("hcp-lead-iframe");
  if (leadFrame) {
    let sent = false;
    const mark = () => {
      if (sent) return;
      sent = true;
      track("contact_form_interaction", { page_path: location.pathname });
    };
    leadFrame.addEventListener("focus", mark);
    leadFrame.addEventListener("pointerdown", mark);
  }

  // Cost estimator interactive selector
  const estimator = document.querySelector("[data-estimator]");
  if (estimator) {
    const select = estimator.querySelector("select");
    const panels = estimator.querySelectorAll("[data-panel]");
    const render = () => {
      panels.forEach((panel) => {
        panel.hidden = panel.getAttribute("data-panel") !== select.value;
      });
    };
    select.addEventListener("change", render);
    render();
  }

  // WebMCP read-only diagnostic fee tool (flat $99 for all residential appliances, including luxury brands)
  const schema = {
    type: "object",
    properties: {
      appliance: {
        type: "string",
        description: "Optional residential appliance type (e.g., refrigerator, freezer, washer, dryer, dishwasher, oven, range, stove, cooktop).",
      },
      highEnd: {
        type: "boolean",
        description: "Optional flag for luxury brands (Sub-Zero, Wolf, Viking, Thermador, GE Monogram, Jenn-Air). The flat $99 diagnostic fee applies to all supported residential appliances.",
      },
    },
    additionalProperties: false,
  };
  if (navigator.modelContext && typeof navigator.modelContext.registerTool === "function") {
    try {
      navigator.modelContext.registerTool({
        name: "appliance_diagnostic_fee",
        description:
          "Look up USFix Appliance Repair's flat $99 residential diagnostic fee in USD (applies to standard and luxury brands; applied toward an approved repair). Informational only — cannot book service.",
        inputSchema: schema,
        execute: async (input = {}) => {
          if (input.highEnd !== undefined && typeof input.highEnd !== "boolean") {
            throw new TypeError("highEnd must be boolean");
          }
          return {
            content: [
              {
                type: "text",
                text: JSON.stringify({
                  price: 99,
                  priceCurrency: "USD",
                  appliesTo: "All supported residential appliances, including luxury brands (Sub-Zero, Wolf, Viking, Thermador, GE Monogram, Jenn-Air).",
                  note: "$99 Diagnostic Fee — Applied Toward Your Approved Repair. Not the total repair price; final quote depends on diagnosis, parts, and labor.",
                  bookingUrl: "https://usfixservices.com/get-a-quote",
                  telephone: "+13608360409",
                }),
              },
            ],
          };
        },
      });
    } catch (error) {
      console.warn("USFix browser tool could not be registered", error);
    }
  }
  const brandSearch = document.querySelector("[data-brand-search]");
  if (brandSearch) {
    brandSearch.addEventListener("input", () => {
      const query = brandSearch.value.trim().toLowerCase();
      document.querySelectorAll("[data-brand-name]").forEach((card) => {
        const name = card.getAttribute("data-brand-name") || "";
        card.classList.toggle("is-hidden", query.length > 0 && !name.includes(query));
      });
    });
  }
})();
