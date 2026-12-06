/* Lumen Studio. Each block maps to one Webflow interaction or a small embed (see docs/webflow-port.md §6). */
(() => {
  const d = document;
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const fine = matchMedia("(hover: hover) and (pointer: fine)").matches;

  /* 1. Hero: the dot drops in from the top-left with gravity, bounces off "Brands", then "people", and lands as the full stop. */
  const hero = d.querySelector(".home-hero_component");
  if (hero) {
    const words = [...hero.querySelectorAll(".home-hero_word")];
    const slot = hero.querySelector(".home-hero_dot-slot");
    const slotDot = slot.querySelector(".home-hero_dot");
    const meta = hero.querySelector(".home-hero_meta");
    const finish = () => { words.forEach(w => w.classList.add("is-in")); slotDot.classList.add("is-on"); meta.classList.add("is-in"); };
    hero.classList.add("hero-running");
    // the full drop plays once per visit; coming back (Back button, nav) shows the finished line with a small settle
    let seen = false;
    try { seen = sessionStorage.getItem("lumen-hero") === "1"; sessionStorage.setItem("lumen-hero", "1"); } catch (e) {}
    if (reduce) finish();
    else if (seen) { finish(); slotDot.classList.add("is-settle"); }
    else {
      const fontsReady = d.fonts && d.fonts.ready ? Promise.race([d.fonts.ready, new Promise(r => setTimeout(r, 700))]) : Promise.resolve();
      fontsReady.then(() => requestAnimationFrame(bounce));
    }

    function bounce() {
      const H = hero.getBoundingClientRect();
      // Resting positions, read with offset* (they ignore the reveal transform, so no style flip and no extra layout).
      const off = el => { let x = 0, y = 0; for (let n = el; n && n !== hero; n = n.offsetParent) { x += n.offsetLeft; y += n.offsetTop; } return { x, y }; };
      const R = words.map(w => { const o = off(w); return { left: o.x, top: o.y, right: o.x + w.offsetWidth }; });
      const so = off(slot);
      const S = { left: so.x, top: so.y, bottom: so.y + slot.offsetHeight, width: slot.offsetWidth };
      const em = parseFloat(getComputedStyle(words[0]).fontSize);
      const size = S.width;
      const toBase = S.bottom - R[2].top;            // word top -> baseline (same for every line)
      const base = R.map(r => r.top + toBase);
      const xh = 0.55 * em;                           // Inter Tight x-height
      // Contact points: the ball's top-left corner when it touches each surface.
      let c1 = R[0].right - 0.3 * em;
      let c2 = Math.max(R[1].right - 0.27 * em, R[0].right + 0.55 * size);
      const P1 = { x: c1 - size / 2, y: base[0] - xh - size };
      const P2 = { x: c2 - size / 2, y: base[1] - xh - size };
      const PF = { x: S.left, y: S.top };
      const P0 = { x: -H.left - size * 1.5, y: -H.top - size * 2 };

      // One gravity for the whole flight, tuned so the first drop takes ~0.46 s.
      const g = (2 * (P1.y - P0.y)) / (0.46 * 0.46);
      const seg = (a, b, apex) => {                     // ballistic arc from a to b peaking at y = apex
        const up = Math.sqrt(Math.max(0, 2 * (a.y - apex) / g)), dn = Math.sqrt(Math.max(0, 2 * (b.y - apex) / g));
        return { a, b, T: up + dn, v0: g * up };
      };
      const segs = [
        seg(P0, P1, P0.y),
        seg(P1, P2, Math.min(P1.y, P2.y) - 0.34 * em),
        seg(P2, PF, P2.y - 0.26 * em),
        seg(PF, PF, PF.y - 0.06 * em),
        seg(PF, PF, PF.y - 0.018 * em),
      ];
      const impacts = []; let acc = 0;
      segs.forEach(s => { s.t0 = acc; acc += s.T; impacts.push(acc); });
      const total = acc;
      // Word 1 rises to meet the first drop; every bounce then kicks the next word up into place.
      const lead = 0.04;
      const wordAt = [Math.max(0, impacts[0] - 0.62), impacts[0], impacts[1]].map(t => t + lead);
      const wordDur = [Math.min(0.62, impacts[0] + lead), impacts[1] - impacts[0] - 0.04, impacts[2] - impacts[1] - 0.04];
      const hitAt = [impacts[0], impacts[1], impacts[2]].map(t => t + lead);
      hero.dataset.impacts = hitAt.map(t => t.toFixed(3)).join(",");

      const ball = d.createElement("span");
      ball.className = "home-hero_ball";
      ball.style.width = ball.style.height = size + "px";
      ball.style.transformOrigin = "50% 100%";
      hero.appendChild(ball);

      const fired = new Set();
      const hit = i => {
        const w = words[i];
        w.classList.remove("is-hit"); void w.offsetWidth; w.classList.add("is-hit");
        w.addEventListener("animationend", () => w.classList.remove("is-hit"), { once: true });
      };
      let start = null;
      const frame = now => {
        if (start === null) start = now;
        const t = (now - start) / 1000;
        wordAt.forEach((wt, i) => { if (t >= wt && !fired.has("w" + i)) { fired.add("w" + i); words[i].style.transitionDuration = wordDur[i].toFixed(3) + "s"; words[i].classList.add("is-in"); } });
        hitAt.forEach((ht, i) => { if (t >= ht && !fired.has("h" + i)) { fired.add("h" + i); hit(i); if (i === 1) meta.classList.add("is-in"); } });
        const tb = t - lead;                                    // ball clock
        if (tb >= total) {
          ball.remove(); slotDot.classList.add("is-on"); meta.classList.add("is-in");
          return;
        }
        if (tb >= 0) {
          const s = segs.find(q => tb < q.t0 + q.T) || segs[segs.length - 1];
          const u = Math.min(tb - s.t0, s.T);
          const x = s.a.x + (s.b.x - s.a.x) * (s.T ? u / s.T : 1);
          const y = s.a.y - s.v0 * u + 0.5 * g * u * u;
          const vy = -s.v0 + g * u;
          // squash on contact, stretch with speed in the air
          let near = 1;
          impacts.forEach(it => (near = Math.min(near, Math.abs(tb - it) / 0.075)));
          const k = Math.max(0, 1 - near);
          const stretch = Math.min(Math.abs(vy) / (g * 0.55), 1) * 0.16;
          const sy = (1 + stretch) * (1 - k) + (1 - 0.32 * k) * k;
          const sx = (1 / (1 + stretch)) * (1 - k) + (1 + 0.36 * k) * k;
          ball.style.visibility = "visible";
          ball.style.transform = `translate3d(${x.toFixed(2)}px, ${y.toFixed(2)}px, 0) scale(${sx.toFixed(3)}, ${sy.toFixed(3)})`;
        }
        requestAnimationFrame(frame);
      };
      requestAnimationFrame(frame);
    }
  }

  /* 2. Navbar: hairline once scrolled; mobile menu. */
  const nav = d.querySelector(".navbar_component");
  const onScroll = () => nav && nav.classList.toggle("is-scrolled", scrollY > 8);
  addEventListener("scroll", onScroll, { passive: true }); onScroll();
  const menuBtn = d.querySelector(".navbar_menu-button"), menu = d.querySelector(".navbar_menu");
  if (menuBtn) {
    // the page behind is locked (iOS-safe: body fixed at the scroll offset, restored on close) and inert
    let lockY = 0;
    const setMenu = open => {
      if (open === menu.classList.contains("is-open")) return;
      menu.classList.toggle("is-open", open); menuBtn.setAttribute("aria-expanded", open);
      menuBtn.setAttribute("aria-label", open ? "Close menu" : "Open menu");
      d.querySelectorAll("main, footer").forEach(el => { el.inert = open; });
      if (open) { lockY = scrollY; Object.assign(d.body.style, { position: "fixed", top: -lockY + "px", left: "0", right: "0", overflow: "hidden" }); }
      else { Object.assign(d.body.style, { position: "", top: "", left: "", right: "", overflow: "" }); scrollTo({ top: lockY, behavior: "instant" }); }
    };
    matchMedia("(min-width: 768px)").addEventListener("change", e => { if (e.matches) setMenu(false); });
    menu.querySelectorAll("a").forEach(a => a.addEventListener("click", () => setMenu(false)));
    menuBtn.addEventListener("click", () => setMenu(menuBtn.getAttribute("aria-expanded") !== "true"));
    d.addEventListener("keydown", e => { if (e.key === "Escape" && menu.classList.contains("is-open")) { setMenu(false); menuBtn.focus(); } });
  }

  /* 3. Scroll reveal (Webflow: "While scrolling in view"). */
  const reveals = [...d.querySelectorAll("[data-reveal]")];
  if (reduce || !("IntersectionObserver" in window)) reveals.forEach(el => el.classList.add("is-revealed"));
  else {
    const io = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) { e.target.classList.add("is-revealed"); io.unobserve(e.target); }
    }), { rootMargin: "0px 0px -6% 0px", threshold: 0 });
    reveals.forEach(el => io.observe(el));
    // anything already above the fold on load (e.g. restored scroll) shows at once
    addEventListener("load", () => reveals.forEach(el => { if (el.getBoundingClientRect().bottom < 0) el.classList.add("is-revealed"); }));
  }

  /* 4. Cursor: the accent dot grows into a label over projects. */
  const cursor = d.querySelector(".cursor");
  if (cursor && fine && !reduce) {
    d.documentElement.classList.add("has-cursor");
    const label = cursor.querySelector(".cursor_label");
    let x = innerWidth / 2, y = innerHeight / 2, cx = x, cy = y, raf = 0;
    const loop = () => {
      cx += (x - cx) * 0.2; cy += (y - cy) * 0.2;
      cursor.style.transform = `translate3d(${cx}px, ${cy}px, 0)`;
      raf = Math.abs(x - cx) + Math.abs(y - cy) > 0.3 ? requestAnimationFrame(loop) : 0;
    };
    addEventListener("pointermove", e => { x = e.clientX; y = e.clientY; const inField = e.target.closest && e.target.closest("input, textarea, select, label, .form_component, .calc_component, .wave_component"); cursor.classList.toggle("is-live", !inField); if (!raf) raf = requestAnimationFrame(loop); }, { passive: true });
    d.documentElement.addEventListener("pointerleave", () => cursor.classList.remove("is-live"));
    d.querySelectorAll("[data-cursor]").forEach(el => {
      el.addEventListener("pointerenter", () => { label.textContent = el.dataset.cursor; cursor.classList.add("is-on"); });
      el.addEventListener("pointerleave", () => cursor.classList.remove("is-on"));
    });
  }

  /* 5. Work index filter (the sticky image lives in the floor-pass block below). */
  d.querySelectorAll(".work-filter_button").forEach(btn => btn.addEventListener("click", () => {
    const f = btn.dataset.filter;
    d.querySelectorAll(".work-filter_button").forEach(b => { b.classList.toggle("is-active", b === btn); b.setAttribute("aria-pressed", b === btn); });
    d.querySelectorAll(".index-row_component").forEach(row => {
      const show = f === "all" || row.dataset.category === f;
      row.classList.toggle("is-hidden", !show);
      if (show) row.classList.add("is-revealed");
    });
  }));

  /* 6. FAQ accordion. */
  d.querySelectorAll(".faq_question").forEach(q => q.addEventListener("click", () => {
    const item = q.closest(".faq_item"), open = !item.classList.contains("is-open");
    item.classList.toggle("is-open", open); q.setAttribute("aria-expanded", open);
  }));

  /* 7. Portland clock in the footer. */
  const clock = d.querySelector("[data-clock]");
  if (clock) {
    const fmt = new Intl.DateTimeFormat("en-US", { hour: "numeric", minute: "2-digit", timeZone: "America/Los_Angeles" });
    const tick = () => (clock.textContent = fmt.format(new Date()));
    tick(); setInterval(tick, 30000);
  }

  /* 8. Inquiry form: designed validation, then the note opens in the visitor's email app (Webflow's form handler replaces this). */
  const form = d.querySelector(".form_component");
  if (form) {
    const field = id => form.querySelector("#" + id);
    const checks = { name: v => v.trim().length > 1, email: v => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v.trim()), message: v => v.trim().length > 2 };
    const validate = id => {
      const v = field(id).value, ok = checks[id](v), err = form.querySelector("#" + id + "-error");
      if (err && err.dataset.empty) err.textContent = v.trim() ? err.dataset.bad : err.dataset.empty;
      field(id).closest(".form_field-wrapper").classList.toggle("is-invalid", !ok); field(id).setAttribute("aria-invalid", !ok); return ok;
    };
    Object.keys(checks).forEach(id => field(id).addEventListener("blur", () => { if (field(id).value) validate(id); }));
    Object.keys(checks).forEach(id => field(id).addEventListener("input", () => { if (field(id).closest(".is-invalid")) validate(id); }));
    form.addEventListener("submit", e => {
      e.preventDefault();
      const bad = Object.keys(checks).filter(id => !validate(id));
      if (bad.length) { field(bad[0]).focus(); return; }
      const v = n => { const el = form.querySelector(`[name="${n}"]`); if (el.type !== "radio") return el.value; const c = form.querySelector(`[name="${n}"]:checked`); return c ? c.value : "Not sure yet"; };
      const body = `${v("message")}\n\nName: ${v("name")}\nCompany: ${v("company") || "-"}\nService: ${v("service")}\nBudget: ${v("budget")}`;
      location.href = `mailto:hello@lumenstudio.co?subject=${encodeURIComponent("Project inquiry from " + v("name"))}&body=${encodeURIComponent(body)}`;
      const block = form.closest(".form_block"); block.classList.add("is-sent");
      block.querySelector(".form_success").focus();
    });
  }
})();

/* Case modules: scroll frames (Webflow: "Move" on scroll), Outset range calculator, Static wave generator. */
(() => {
  const d = document, reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const frames = [...d.querySelectorAll("[data-scroll-frame]")];
  if (frames.length) {
    let ticking = false;
    const update = () => {
      ticking = false;
      frames.forEach(f => {
        const win = f.querySelector(".scroll-frame_window"), img = f.querySelector(".scroll-frame_page");
        const r = f.getBoundingClientRect(), vh = innerHeight;
        if (r.bottom < 0 || r.top > vh) return;
        const p = Math.min(1, Math.max(0, (vh - r.top) / (vh + r.height)));
        const travel = Math.max(0, img.offsetHeight - win.offsetHeight);
        img.style.transform = `translate3d(0, ${(-travel * p).toFixed(1)}px, 0)`;
      });
    };
    if (!reduce) { addEventListener("scroll", () => { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true }); addEventListener("resize", update); update(); }
  }
  const calc = d.querySelector("[data-calc]");
  if (calc) {
    const miles = calc.querySelector("#calc-miles"), days = calc.querySelector("#calc-days");
    const out = k => calc.querySelector(`[data-out="${k}"]`);
    const run = () => {
      const m = +miles.value, dd = +days.value, week = m * 2 * dd, perDay = week / 7;
      const every = Math.max(1, Math.floor(62 / Math.max(perDay, 0.1)));
      out("miles").textContent = m + " mi"; out("days").textContent = dd;
      const weeks = Math.floor(every / 7);
      out("every").textContent = every === 1 ? "Every day" : every < 7 ? `Every ${every} days` : weeks === 1 ? "Once a week" : `Every ${weeks} weeks`;
      out("bar").style.width = Math.min(100, (perDay / 62) * 100 * Math.min(7, every)).toFixed(1) + "%"; // the share of one charge used before you plug in
      out("note").textContent = `${week.toFixed(week % 1 ? 1 : 0)} miles a week on a 62-mile battery.`;
      [miles, days].forEach(i => i.style.setProperty("--p", ((i.value - i.min) / (i.max - i.min) * 100).toFixed(1) + "%"));
    };
    miles.addEventListener("input", run); days.addEventListener("input", run); run();
  }
})();


/* Floor pass: the dot as a motion system, the systems slider, the sticky index, case modules, live dates. */
(() => {
  const d = document, reduce = matchMedia("(prefers-reduced-motion: reduce)").matches, fine = matchMedia("(hover: hover) and (pointer: fine)").matches;
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));

  /* dates that would otherwise go stale: next booking month, and the current month on "On the desk" */
  const now = new Date(), month = (dt) => dt.toLocaleString("en-US", { month: "long", year: "numeric" });
  const next = new Date(now.getFullYear(), now.getMonth() + 1, 1);
  d.querySelectorAll("[data-booking]").forEach(el => (el.textContent = "Booking " + month(next)));
  d.querySelectorAll("[data-booking-month]").forEach(el => (el.textContent = month(next)));
  d.querySelectorAll("[data-month]").forEach(el => (el.textContent = month(now)));

  /* page transitions: the dot grows from where you clicked and covers the page; the next page opens out of it */
  const dot = d.createElement("div"); dot.className = "page-dot"; dot.setAttribute("aria-hidden", "true"); d.body.appendChild(dot);
  const cover = (x, y) => Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y)) / 16 * 1.05;
  let arriving = false;
  try { arriving = sessionStorage.getItem("lumen-dot") === "1"; sessionStorage.removeItem("lumen-dot"); } catch (e) {}
  if (arriving && !reduce) {
    dot.style.left = "0px"; dot.style.top = "0px";
    const an = dot.animate([{ transform: `scale(${cover(0, 0)})` }, { transform: "scale(0)" }], { duration: 420, easing: "cubic-bezier(.65,0,.35,1)", fill: "forwards" });
    d.documentElement.classList.remove("is-arriving");
    an.onfinish = () => an.cancel();
  }
  d.documentElement.classList.remove("is-arriving");
  d.addEventListener("click", e => {
    const a = e.target.closest("a[href]");
    if (!a || reduce || e.defaultPrevented || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || a.target === "_blank" || a.hasAttribute("download")) return;
    const u = new URL(a.href, location.href);
    if (u.origin !== location.origin || u.protocol !== location.protocol || (u.pathname === location.pathname)) return;
    e.preventDefault();
    try { sessionStorage.setItem("lumen-dot", "1"); } catch (err) {}
    const x = e.clientX || innerWidth / 2, y = e.clientY || innerHeight / 2;
    dot.style.left = x + "px"; dot.style.top = y + "px";
    dot.animate([{ transform: "scale(0)" }, { transform: `scale(${cover(x, y)})` }], { duration: 320, easing: "cubic-bezier(.65,0,.35,1)", fill: "forwards" }).onfinish = () => { location.href = u.href; };
  });
  addEventListener("pageshow", e => { if (e.persisted) dot.getAnimations().forEach(an => an.cancel()); });

  /* Six systems, one dot: drag the hero's dot along a line; each stop prints that client's system */
  const sys = d.querySelector("[data-systems]");
  if (sys) {
    const track = sys.querySelector(".systems_track"), ball = sys.querySelector(".systems_dot");
    const stops = [...sys.querySelectorAll(".systems_stop")], boards = [...sys.querySelectorAll(".systems_board")], infos = [...sys.querySelectorAll(".systems_info")];
    const n = stops.length;
    let idx = 0, x = 0, vx = 0, target = 0, dragging = false, raf = 0, hop = null, sq = 0;
    const geo = () => { const r = track.getBoundingClientRect(), pad = parseFloat(getComputedStyle(sys).getPropertyValue("--pad")) * parseFloat(getComputedStyle(d.documentElement).fontSize) || 48; return { r, x0: pad, w: r.width - 2 * pad }; };
    const posOf = i => { const g = geo(); return g.x0 + g.w * (i / (n - 1)); };
    const setIdx = (i, fromX) => {
      if (i === idx) return;
      const prev = idx; idx = i;
      const ox = ((fromX ?? posOf(i)) / geo().r.width * 100).toFixed(1) + "%";
      boards.forEach((b, k) => { b.classList.toggle("is-prev", k === prev); if (k === i) { b.style.setProperty("--ox", ox); b.classList.remove("is-active"); void b.offsetWidth; b.classList.add("is-active"); } else b.classList.remove("is-active"); });
      setTimeout(() => boards[prev].classList.remove("is-prev"), 1000);
      // the words change once the dot settles, so passing stops never stack two captions
      clearTimeout(setIdx.t);
      setIdx.t = setTimeout(() => {
        infos.forEach((el, k) => el.classList.toggle("is-active", k === idx));
        stops.forEach((el, k) => el.classList.toggle("is-active", k === idx));
        track.setAttribute("aria-valuenow", idx + 1); track.setAttribute("aria-valuetext", infos[idx].querySelector(".systems_info-name").textContent);
      }, dragging || hop ? 260 : 60);
    };
    const paint = () => {
      const stretch = clamp(Math.abs(vx) / 60, 0, .35), k = sq;
      const sx = (1 + stretch) * (1 + .38 * k), sy = (1 / (1 + stretch)) * (1 - .34 * k);
      const y = hop ? hop.y : 0;
      ball.style.transform = `translate3d(${x.toFixed(1)}px, ${y.toFixed(1)}px, 0) scale(${sx.toFixed(3)}, ${sy.toFixed(3)})`;
    };
    const tick = () => {
      raf = 0;
      if (hop) {
        // a hop between stops: the same gravity arc as the hero, then a squash on landing
        hop.t = Math.min(1, hop.t + 1 / (60 * hop.dur));
        const u = hop.t; x = hop.a + (hop.b - hop.a) * u; hop.y = -hop.h * 4 * u * (1 - u); vx = (hop.b - hop.a) / (60 * hop.dur);
        if (u >= 1) { hop = null; sq = 1; vx = 0; x = target; }
      } else if (!dragging) {
        const f = (target - x) * 0.16; vx = vx * 0.72 + f; x += vx;
        if (Math.abs(target - x) < 0.3 && Math.abs(vx) < 0.3) { x = target; vx = 0; }
      }
      sq *= 0.82; if (sq < 0.01) sq = 0;
      setIdx(Math.round(clamp((x - geo().x0) / geo().w, 0, 1) * (n - 1)), x);
      paint();
      if (hop || dragging || sq || Math.abs(target - x) > 0.3 || Math.abs(vx) > 0.3) raf = requestAnimationFrame(tick);
    };
    const go = () => { if (!raf) raf = requestAnimationFrame(tick); };
    const jump = i => {
      i = clamp(i, 0, n - 1); target = posOf(i);
      if (reduce) { x = target; setIdx(i); paint(); return; }
      hop = { a: x, b: target, t: 0, y: 0, dur: 0.38 + Math.abs(target - x) / 2400, h: 26 + Math.min(70, Math.abs(target - x) / 8) }; go();
    };
    const fromEvent = e => clamp(e.clientX - geo().r.left, geo().x0, geo().x0 + geo().w);
    // press anywhere on the line: a drag moves the dot, a tap on a name (or the line) makes it hop there
    let press = null;
    track.addEventListener("pointerdown", e => {
      const stop = e.target.closest(".systems_stop");
      press = { x0: e.clientX, stop: stop ? +stop.dataset.i : null, moved: false };
      track.setPointerCapture(e.pointerId);
    });
    track.addEventListener("pointermove", e => {
      if (!press) return;
      if (!press.moved && Math.abs(e.clientX - press.x0) > 4) { press.moved = true; dragging = true; hop = null; track.classList.add("is-dragging"); }
      if (!dragging) return;
      const nx = fromEvent(e); vx = nx - x; x = nx; go();
    });
    const end = e => {
      if (!press) return;
      const p = press; press = null;
      if (!p.moved) { const g = geo(); jump(p.stop ?? Math.round(clamp((e.clientX - g.r.left - g.x0) / g.w, 0, 1) * (n - 1))); return; }
      dragging = false; track.classList.remove("is-dragging");
      const i = Math.round(clamp((x - geo().x0) / geo().w, 0, 1) * (n - 1)); target = posOf(i); sq = 0.6; go();
    };
    track.addEventListener("pointerup", end); track.addEventListener("pointercancel", e => { press = null; dragging = false; track.classList.remove("is-dragging"); go(); });
    track.addEventListener("keydown", e => {
      const k = { ArrowRight: 1, ArrowUp: 1, ArrowLeft: -1, ArrowDown: -1 }[e.key];
      if (k) { e.preventDefault(); jump(idx + k); } else if (e.key === "Home") { e.preventDefault(); jump(0); } else if (e.key === "End") { e.preventDefault(); jump(n - 1); }
    });
    const place = () => { target = x = posOf(idx); paint(); };
    addEventListener("resize", place); place();
    // first time it scrolls into view, the dot drops onto the line
    if (!reduce && "IntersectionObserver" in window) {
      ball.style.opacity = "0";
      const io = new IntersectionObserver(es => { if (!es[0].isIntersecting) return; io.disconnect(); ball.style.opacity = ""; hop = { a: x, b: x, t: 0.5, y: 0, dur: 0.7, h: 120 }; go(); }, { threshold: 0.6 });
      io.observe(track);
    }
  }

  /* Work index: the sticky image follows the row in the middle of the screen, and the row you point at */
  const media = d.querySelector(".index_media");
  if (media) {
    const imgs = [...media.querySelectorAll(".index_media-img")], caps = [...media.querySelectorAll(".index_media-cap")];
    const rows = [...d.querySelectorAll(".index_layout .index-row_component")];
    let cur = 0, hovering = false;
    const show = i => {
      if (i === cur) return;
      const prev = cur; cur = i;
      imgs.forEach((im, k) => { im.classList.toggle("is-prev", k === prev); if (k === i) { im.classList.remove("is-active"); void im.offsetWidth; im.classList.add("is-active"); } else im.classList.remove("is-active"); });
      setTimeout(() => imgs[prev] && imgs[prev].classList.remove("is-prev"), 1000);
      caps.forEach((c, k) => c.classList.toggle("is-active", k === i));
      rows.forEach(r => r.classList.toggle("is-current", +r.dataset.i === i));
    };
    rows[0] && rows[0].classList.add("is-current");
    // preload and decode every image so a switch never shows a blank frame or the wrong project
    imgs.forEach(im => { im.loading = "eager"; if (im.decode) im.decode().catch(() => {}); });
    rows.forEach(r => {
      r.addEventListener("pointerenter", () => { hovering = true; show(+r.dataset.i); });
      r.addEventListener("pointerleave", () => { hovering = false; });
      r.addEventListener("focus", () => show(+r.dataset.i));
    });
    let tk = false;
    const sync = () => {
      tk = false; if (hovering) return;
      const mid = innerHeight / 2, vis = rows.filter(r => !r.classList.contains("is-hidden"));
      if (!vis.length) return;
      let pick = vis[0];
      for (const r of vis) { const b = r.getBoundingClientRect(); if (b.top <= mid) pick = r; }
      show(+pick.dataset.i);
    };
    addEventListener("scroll", () => { if (!tk) { tk = true; requestAnimationFrame(sync); } }, { passive: true });
    d.querySelectorAll(".work-filter_button").forEach(b => b.addEventListener("click", () => setTimeout(sync, 0)));
  }

  /* Kestrel: pick a route, and the sign, the pass and the timetable change together */
  const routes = d.querySelector("[data-routes]");
  if (routes) {
    const btns = [...routes.querySelectorAll(".route_button")];
    btns.forEach(b => b.addEventListener("click", () => {
      const r = JSON.parse(b.dataset.route);
      btns.forEach(x => { x.classList.toggle("is-active", x === b); x.setAttribute("aria-pressed", x === b); });
      routes.style.setProperty("--route", r.c); routes.style.setProperty("--route-ink", r.ink);
      routes.classList.add("is-swapping");
      setTimeout(() => {
        routes.querySelectorAll("[data-r]").forEach(el => { const k = el.dataset.r; if (r[k] != null) el.textContent = r[k]; });
        const rows = routes.querySelector("[data-r-rows]");
        if (rows && r.tt) rows.innerHTML = r.tt.split("|").map(x => { const [t, ...d] = x.split(" "); return `<li${t === r.time ? ' class="is-now"' : ""}><span>${t}</span><span>${r.to}</span><span>${d.join(" ")}</span></li>`; }).join("");
        routes.classList.remove("is-swapping");
      }, reduce ? 0 : 220);
    }));
  }

  /* Tallow: one label system, four products */
  const labels = d.querySelector("[data-labels]");
  if (labels) {
    const btns = [...labels.querySelectorAll(".label_button")];
    btns.forEach(b => b.addEventListener("click", () => {
      const l = JSON.parse(b.dataset.label);
      btns.forEach(x => { x.classList.toggle("is-active", x === b); x.setAttribute("aria-pressed", x === b); });
      labels.classList.add("is-swapping");
      setTimeout(() => { labels.querySelectorAll("[data-l]").forEach(el => { el.textContent = l[el.dataset.l]; }); labels.classList.remove("is-swapping"); }, reduce ? 0 : 230);
    }));
  }

  /* Static 98.4: the poster rule (Anton, Static Yellow, bars built from 98.4 MHz and the show's name) */
  const NS = "http://www.w3.org/2000/svg";
  const poster = (name, slot) => {
    let h = 984; for (const c of name) h = (h * 31 + c.charCodeAt(0)) >>> 0;
    const k1 = 3 + (h % 5), k2 = 7 + ((h >> 3) % 9), ph = (h % 628) / 100, amp2 = 0.25 + ((h >> 7) % 50) / 100;
    let bars = "";
    for (let i = 0; i < 46; i++) {
      const u = (i + 0.5) / 46, env = Math.sin(Math.PI * u) ** 0.55;
      const j = ((h >> (i % 24)) & 7) / 7;
      const v = env * (0.28 + 0.72 * Math.abs(Math.sin(u * k1 * 2 * Math.PI + ph) * (1 - amp2) + Math.sin(u * k2 * 2 * Math.PI + ph * 2) * amp2)) * (0.85 + 0.15 * j);
      const bh = Math.max(4, v * 52);
      bars += `<rect x="${(24 + i * 5.65).toFixed(1)}" y="${(232 - bh).toFixed(1)}" width="3.2" height="${(bh * 2).toFixed(1)}"/>`;
    }
    // the show name wraps to at most three lines and shrinks to fit, never cut
    let size = 38, lines = [];
    for (; size >= 14; size -= 2) {
      const maxC = Math.floor(252 / (size * 0.47)); lines = [];
      const words = [];
      name.toUpperCase().split(/\s+/).filter(Boolean).forEach(w => { while (w.length > maxC) { words.push(w.slice(0, maxC - 1) + "-"); w = w.slice(maxC - 1); } words.push(w); });
      let line = "";
      for (const w of words) { if ((line + " " + w).trim().length <= maxC) line = (line + " " + w).trim(); else { if (line) lines.push(line); line = w; } }
      if (line) lines.push(line);
      if (lines.length <= 3 && lines.every(l => l.length <= maxC)) break;
    }
    const esc = t => t.replace(/&/g, "&amp;").replace(/</g, "&lt;");
    const nameSvg = lines.map((l, i) => `<text class="nm" x="24" y="${(332 + i * size * 1.02 - (lines.length - 1) * size * 0.5).toFixed(1)}" font-size="${size}">${esc(l)}</text>`).join("");
    return `<svg viewBox="0 0 300 420" xmlns="${NS}"><rect width="300" height="420" fill="#FFD400"/><g font-family="Anton, Impact, sans-serif" fill="#0B0B0B"><text x="22" y="86" font-size="76" letter-spacing="-1">STATIC</text><text x="22" y="162" font-size="76" letter-spacing="-1">98.4</text></g><g fill="#0B0B0B">${bars}</g><g font-family="Anton, Impact, sans-serif" fill="#0B0B0B">${nameSvg}</g><text x="24" y="400" font-family="Inter Tight, Arial, sans-serif" font-weight="600" font-size="9.5" letter-spacing="1.4" fill="#0B0B0B">${esc(slot)}</text></svg>`;
  };
  const wave = d.querySelector("[data-wave]");
  if (wave) {
    const input = wave.querySelector("input"), out = wave.querySelector("[data-wave-poster]"), count = wave.querySelector("[data-wave-count]");
    // wide letters (W, M) run longer than the estimate: squeeze any line that still overflows the poster
    const fit = root => root.querySelectorAll("text.nm").forEach(t => { if (t.getBBox().width > 252) { t.setAttribute("textLength", "252"); t.setAttribute("lengthAdjust", "spacingAndGlyphs"); } });
    const draw = () => { const t = input.value.trim() || "Static 98.4"; out.innerHTML = poster(t, "SATURDAYS 2–4 PM  ·  98.4 FM"); fit(out); count.textContent = input.value.length + " / " + input.maxLength; };
    input.addEventListener("input", draw); draw();
    const wall = d.querySelector("[data-poster-wall]");
    if (wall) wall.innerHTML = [["Night Shift", "WEEKNIGHTS 12–3 AM"], ["Cumbia Sunday", "SUNDAYS 4–6 PM"], ["The Early Bird", "WEEKDAYS 6–9 AM"], ["Basement Tapes", "FRIDAYS 9–11 PM"], ["Static Jazz Hour", "THURSDAYS 8–9 PM"], ["Kids Ask the Mayor", "SATURDAYS 10 AM"]].map(([n, s]) => poster(n, s + "  ·  98.4 FM")).join("");
    if (wall) fit(wall);
  }
})();

(() => {
  const d = document;
  if (!matchMedia("(hover: hover) and (pointer: fine)").matches || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  d.querySelectorAll(".work-card_image-wrapper").forEach(w => {
    const sys = w.querySelector(".work-card_system"); if (!sys) return;
    let raf = 0, tx = 0, ty = 0, cx = 0, cy = 0, r = 0, tr = 0;
    const loop = () => {
      cx += (tx - cx) * .22; cy += (ty - cy) * .22; r += (tr - r) * .16;
      sys.style.clipPath = `circle(${r.toFixed(1)}px at ${cx.toFixed(1)}px ${cy.toFixed(1)}px)`;
      raf = Math.abs(tr - r) > .5 || Math.abs(tx - cx) > .5 || Math.abs(ty - cy) > .5 ? requestAnimationFrame(loop) : 0;
    };
    const at = e => { const b = w.getBoundingClientRect(); tx = e.clientX - b.left; ty = e.clientY - b.top; };
    w.addEventListener("pointerenter", e => { at(e); cx = tx; cy = ty; tr = Math.min(w.offsetWidth, w.offsetHeight) * .34; if (!raf) raf = requestAnimationFrame(loop); });
    w.addEventListener("pointermove", e => { at(e); if (!raf) raf = requestAnimationFrame(loop); });
    w.addEventListener("pointerleave", () => { tr = 0; if (!raf) raf = requestAnimationFrame(loop); });
  });
})();
