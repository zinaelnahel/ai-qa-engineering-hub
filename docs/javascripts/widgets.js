/* AI QA Engineering Hub - interactive widgets.
 * Every widget mounts on an element with data-widget="name".
 * Quizzes and games read their content from <script type="application/json"> blocks
 * so lessons stay in Markdown and logic stays here.
 * Progress is stored in localStorage when available; the site works without it.
 */
(function () {
  "use strict";

  /* ---------- small helpers ---------- */
  const store = {
    get(key, fallback) {
      try { const v = localStorage.getItem("aiqa:" + key); return v === null ? fallback : JSON.parse(v); }
      catch (e) { return fallback; }
    },
    set(key, value) {
      try { localStorage.setItem("aiqa:" + key, JSON.stringify(value)); } catch (e) { /* storage unavailable */ }
    }
  };
  const h = (tag, attrs, ...children) => {
    const el = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs || {})) {
      if (k === "class") el.className = v;
      else if (k === "text") el.textContent = v;
      else if (k.startsWith("on")) el.addEventListener(k.slice(2), v);
      else el.setAttribute(k, v);
    }
    for (const c of children.flat()) if (c != null) el.append(c.nodeType ? c : document.createTextNode(String(c)));
    return el;
  };
  const pct = (x) => (isFinite(x) ? (x * 100).toFixed(1) + "%" : "n/a");
  const num = (x, d = 2) => (isFinite(x) ? (Math.abs(x) < 0.5 * Math.pow(10, -d) ? 0 : x).toFixed(d) : "n/a");
  const readJSON = (root) => {
    const s = root.querySelector('script[type="application/json"]') ||
      (root.dataset.source && document.getElementById(root.dataset.source));
    if (!s) return null;
    try { return JSON.parse(s.textContent); } catch (e) { console.error("Bad widget JSON", e); return null; }
  };
  const slider = (label, min, max, step, value, onInput, fmt) => {
    const out = h("output", { class: "aiqa-out" }, fmt ? fmt(value) : value);
    const input = h("input", { type: "range", min, max, step, value, "aria-label": label });
    input.addEventListener("input", () => { out.textContent = fmt ? fmt(+input.value) : input.value; onInput(+input.value); });
    return { el: h("label", { class: "aiqa-slider" }, h("span", {}, label), input, out), input };
  };
  const numberInput = (label, value, onInput) => {
    const input = h("input", { type: "number", min: 0, step: 1, value, "aria-label": label });
    input.addEventListener("input", () => onInput(Math.max(0, Math.floor(+input.value || 0))));
    return { el: h("label", { class: "aiqa-num" }, h("span", {}, label), input), input };
  };
  const bar = (label, value, cls) => h("div", { class: "aiqa-bar " + (cls || "") },
    h("span", { class: "aiqa-bar-label" }, label),
    h("span", { class: "aiqa-bar-track" }, h("span", { class: "aiqa-bar-fill", style: "width:" + Math.max(0, Math.min(1, value)) * 100 + "%" })),
    h("span", { class: "aiqa-bar-value" }, pct(value)));

  /* ---------- XP and progress ---------- */
  const MODULES = [
    ["m1", "Why AI is hard to test"], ["m2", "Error analysis"], ["m3", "Rubrics & agreement"],
    ["m4", "Eval suites & metrics"], ["m5", "Testing RAG"], ["m6", "LLM judges"],
    ["m7", "Agents & multi-turn"], ["m8", "Production & CI"], ["m9", "Red-teaming & safety"],
    ["m10", "Regulation & governance"]
  ];
  const SLUGS = ["01-why-ai-is-hard-to-test", "02-error-analysis", "03-rubrics-and-agreement", "04-eval-suites-and-metrics", "05-rag-evaluation", "06-llm-judges", "07-agents-and-multi-turn", "08-production-and-ci", "09-red-teaming-and-safety", "10-regulation-and-governance"];
  const siteRoot = () => (window.__md_scope && window.__md_scope.href) || (location.origin + "/");
  const moduleUrl = (i) => new URL("learn/" + SLUGS[i] + "/", siteRoot()).href;
  const nextModule = () => { const d = store.get("done", {}); const i = MODULES.findIndex(([id]) => !d[id]); return i; };
  const LEVELS = [[0, "Curious Tester"], [100, "Trace Reader"], [250, "Failure Hunter"], [450, "Rubric Writer"], [700, "Judge Whisperer"], [1000, "Eval Architect"]];
  const xp = () => store.get("xp", 0);
  const addXP = (n, reason) => {
    const before = levelFor(xp());
    store.set("xp", xp() + n);
    const after = levelFor(xp());
    toast("+" + n + " XP" + (reason ? " · " + reason : "") + (after !== before ? " · Level up: " + after + "!" : ""));
    refreshProgressUI();
  };
  const levelFor = (points) => LEVELS.filter(([min]) => points >= min).pop()[1];
  const confetti = (n = 90) => {
    if (window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    const colors = ["#14b8a6", "#22d3ee", "#a3e635", "#ecfeff", "#34d399"];
    for (let k = 0; k < n; k++) {
      const c = h("span", { class: "aiqa-confetti" });
      c.style.left = Math.random() * 100 + "vw";
      c.style.background = colors[k % colors.length];
      c.style.animationDuration = 1.6 + Math.random() * 1.6 + "s";
      c.style.animationDelay = Math.random() * 0.4 + "s";
      c.style.transform = "rotate(" + Math.random() * 360 + "deg)";
      document.body.append(c);
      setTimeout(() => c.remove(), 4000);
    }
  };
  const refreshProgressUI = () => {
    document.querySelectorAll('[data-widget="progress"]').forEach(renderProgress);
    document.querySelectorAll('[data-widget="lessonbar"]').forEach(renderLessonbar);
    decorateTiles();
  };
  const toast = (msg) => {
    const t = h("div", { class: "aiqa-toast", role: "status" }, msg);
    document.body.append(t);
    setTimeout(() => t.classList.add("show"), 10);
    setTimeout(() => { t.classList.remove("show"); setTimeout(() => t.remove(), 400); }, 2600);
  };

  function renderProgress(root) {
    const done = store.get("done", {});
    const count = MODULES.filter(([id]) => done[id]).length;
    root.innerHTML = "";
    const points = xp();
    const next = LEVELS.find(([min]) => min > points);
    root.append(
      h("div", { class: "aiqa-progress-head" },
        h("div", {}, h("span", { class: "lvlname" }, levelFor(points)), h("span", { class: "aiqa-muted" }, "  ·  " + points + " XP  ·  " + count + "/10 modules")),
        h("div", { class: "aiqa-muted" }, next ? (next[0] - points) + " XP to " + next[1] : "Max level reached")),
      bar("Modules completed", count / MODULES.length, "good"),
      h("ol", { class: "aiqa-checklist" }, MODULES.map(([id, title], i) =>
        h("li", { class: done[id] ? "done" : "" },
          h("a", { href: moduleUrl(i) }, title),
          done[id] ? " ✅" : ""))),
      h("button", { class: "md-button aiqa-small", onclick: () => { if (confirm("Reset your progress and XP on this device?")) { store.set("done", {}); store.set("xp", 0); store.set("quiz", {}); refreshProgressUI(); } } }, "Reset progress"));
  }

  function renderLessonbar(root) {
    const done = store.get("done", {});
    const cur = root.dataset.module;
    const count = MODULES.filter(([id]) => done[id]).length;
    root.innerHTML = "";
    root.append(h("div", { class: "aiqa-lessonbar" },
      h("div", { class: "aiqa-dots" }, MODULES.map(([id, title], i) => h("a", {
        href: moduleUrl(i), title: (i + 1) + ". " + title + (done[id] ? " ✓" : ""),
        class: (done[id] ? "done " : "") + (id === cur ? "current" : ""), "aria-label": "Module " + (i + 1)
      }))),
      h("span", { class: "lvl" }, h("b", {}, levelFor(xp())), " · " + xp() + " XP · " + count + "/10")));
  }

  function mountComplete(root) {
    const id = root.dataset.module;
    const render = () => {
      const done = store.get("done", {});
      root.innerHTML = "";
      root.append(done[id]
        ? h("p", { class: "aiqa-done" }, "✅ Module completed. Nice work!")
        : h("button", { class: "md-button md-button--primary", onclick: () => { const d = store.get("done", {}); d[id] = true; store.set("done", d); addXP(50, "module completed"); confetti(70); render(); } }, "✓ Mark this module complete  (+50 XP)"));
    };
    render();
  }

  /* ---------- Quiz ---------- */
  function mountQuiz(root) {
    const data = readJSON(root);
    if (!data) return;
    const id = root.dataset.quiz || "quiz";
    let i = 0, score = 0, answered = false;
    const box = h("div", { class: "aiqa-quiz-box" });
    root.append(box);
    const render = () => {
      box.innerHTML = "";
      if (i >= data.length) {
        const best = store.get("quiz", {});
        const first = best[id] === undefined;
        best[id] = Math.max(best[id] || 0, score);
        store.set("quiz", best);
        if (score === data.length) confetti(110);
        box.append(h("div", { class: "aiqa-result" }, h("div", { class: "big" }, score + " / " + data.length), h("div", { class: "aiqa-muted" }, "your score")),
          h("p", { style: "text-align:center" }, score === data.length ? "Perfect! You clearly get this." : score >= data.length * 0.6 ? "Solid. Review the explanations you missed." : "Worth re-reading this module, then try again."),
          h("div", { style: "text-align:center" }, h("button", { class: "md-button", onclick: () => { i = 0; score = 0; render(); } }, "↻ Try again")));
        if (first) addXP(score * 10, "quiz");
        return;
      }
      const q = data[i];
      answered = false;
      const feedback = h("div", { class: "aiqa-feedback", "aria-live": "polite" });
      const options = h("div", { class: "aiqa-options" }, q.options.map((opt, idx) =>
        h("button", {
          class: "aiqa-option", onclick: (ev) => {
            if (answered) return;
            answered = true;
            const right = idx === q.answer;
            if (right) score++;
            ev.currentTarget.classList.add(right ? "right" : "wrong");
            options.children[q.answer].classList.add("right");
            feedback.append(h("p", {}, h("strong", {}, right ? "Correct. " : "Not quite. "), q.why));
            feedback.append(h("button", { class: "md-button md-button--primary", onclick: () => { i++; render(); } }, i + 1 < data.length ? "Next question" : "See score"));
          }
        }, opt)));
      box.append(h("div", { class: "aiqa-quiz-head" }, h("span", {}, "Question " + (i + 1) + " / " + data.length),
        h("span", { class: "aiqa-qprogress" }, h("i", { style: "width:" + (i / data.length) * 100 + "%" })), h("span", {}, "✓ " + score)), h("h4", {}, q.q), options, feedback);
    };
    render();
  }

  /* ---------- Spot-the-failure game ---------- */
  function mountSpot(root) {
    const data = readJSON(root);
    if (!data) return;
    const modes = data.modes, cases = data.cases;
    let i = 0, score = 0, streak = 0;
    const box = h("div", { class: "aiqa-game" });
    root.append(box);
    const render = () => {
      box.innerHTML = "";
      if (i >= cases.length) {
        if (score >= cases.length - 1) confetti(110);
        box.append(h("div", { class: "aiqa-result" }, h("div", { class: "big" }, score + " / " + cases.length), h("div", { class: "aiqa-muted" }, "traces labelled correctly")),
          h("p", {}, "This is exactly what error analysis feels like - read, label, explain. Real projects do this for 100+ traces."),
          h("button", { class: "md-button", onclick: () => { i = 0; score = 0; streak = 0; render(); } }, "Play again"));
        addXP(score * 5, "spot the failure");
        return;
      }
      const c = cases[i];
      const trace = h("div", { class: "aiqa-trace" },
        h("div", { class: "aiqa-trace-row user" }, h("span", { class: "tag" }, "User"), c.user),
        c.context ? h("div", { class: "aiqa-trace-row ctx" }, h("span", { class: "tag" }, c.contextLabel || "Retrieved"), c.context) : null,
        (c.steps || []).map((s) => h("div", { class: "aiqa-trace-row step" }, h("span", { class: "tag" }, "Step"), s)),
        h("div", { class: "aiqa-trace-row bot" }, h("span", { class: "tag" }, "Bot"), c.bot));
      const feedback = h("div", { class: "aiqa-feedback", "aria-live": "polite" });
      let done = false;
      const buttons = h("div", { class: "aiqa-options grid" }, modes.map((m) => h("button", {
        class: "aiqa-option", onclick: (ev) => {
          if (done) return; done = true;
          const right = m === c.answer;
          if (right) { score++; streak++; } else streak = 0;
          ev.currentTarget.classList.add(right ? "right" : "wrong");
          [...buttons.children].find((b) => b.textContent === c.answer).classList.add("right");
          feedback.append(h("p", {}, h("strong", {}, right ? (streak >= 3 ? "🔥 " + streak + " in a row! " : "Correct. ") : "The label is: " + c.answer + ". "), c.why),
            h("button", { class: "md-button md-button--primary", onclick: () => { i++; render(); } }, i + 1 < cases.length ? "Next trace" : "Finish"));
        }
      }, m)));
      box.append(h("div", { class: "aiqa-game-head" }, h("span", {}, "Trace " + (i + 1) + " / " + cases.length), h("span", {}, "Score " + score + (streak >= 2 ? " · streak " + streak : ""))),
        trace, h("p", { class: "aiqa-muted" }, "Which label fits best?"), buttons, feedback);
    };
    render();
  }

  /* ---------- Nondeterminism simulator ---------- */
  function mountNondeterminism(root) {
    const answers = [
      ["Hold the power button for 5 seconds to restart the display.", true],
      ["Press and hold power for about 5 seconds; the screen will restart.", true],
      ["To restart the screen, hold the power button for five seconds.", true],
      ["Hold the power button for 30 seconds to factory reset.", false],
      ["Restart it by holding power for 5 s. If that fails, contact support.", true],
      ["Unplug the device and hold the reset pin for 10 seconds.", false],
      ["Try holding the power button (5 seconds) to reboot the display.", true]
    ];
    const weights = [22, 20, 18, 8, 16, 4, 12];
    const pick = () => { let r = Math.random() * 100; for (let k = 0; k < weights.length; k++) { r -= weights[k]; if (r <= 0) return answers[k]; } return answers[0]; };
    const list = h("ol", { class: "aiqa-runs" });
    const stats = h("p", { class: "aiqa-stat" });
    const run = () => {
      list.innerHTML = "";
      let ok = 0; const unique = new Set();
      for (let n = 0; n < 10; n++) { const [txt, good] = pick(); unique.add(txt); if (good) ok++; list.append(h("li", { class: good ? "good" : "bad" }, (good ? "✅ " : "❌ ") + txt)); }
      stats.textContent = "Same question, 10 runs: " + unique.size + " different wordings, " + ok + "/10 correct. A single passing run proves very little.";
    };
    root.append(h("div", { class: "aiqa-card" },
      h("p", {}, h("strong", {}, "Prompt: "), "\"my screen froze, how do I restart it?\" (manual says: hold power for 5 seconds)"),
      h("button", { class: "md-button md-button--primary", onclick: run }, "Run the model 10 times"), stats, list));
  }

  /* ---------- pass@k vs pass^k ---------- */
  function mountPassK(root) {
    let p = 0.75, k = 3;
    const out = h("div");
    const draw = () => {
      const at = 1 - Math.pow(1 - p, k), hat = Math.pow(p, k);
      out.innerHTML = "";
      out.append(bar("pass@" + k + " (at least one success)", at, "good"), bar("pass^" + k + " (all " + k + " succeed)", hat, hat < 0.5 ? "bad" : "warn"),
        h("p", { class: "aiqa-muted" }, "With a " + pct(p) + " success rate, at least one of " + k + " tries works " + pct(at) + " of the time - but all " + k + " work only " + pct(hat) + " of the time. Customer-facing apps usually care about pass^k."),
        h("div", { class: "aiqa-note" }, "ℹ️ These curves assume every run is independent (p^k). Real failures cluster on specific questions, so measured pass^k is often higher than p^k. Measure it from repeated runs per question - see module 4."));
    };
    const s1 = slider("Single-run success rate", 0.05, 1, 0.01, p, (v) => { p = v; draw(); }, pct);
    const s2 = slider("Number of tries k", 1, 10, 1, k, (v) => { k = v; draw(); });
    root.append(h("div", { class: "aiqa-card" }, s1.el, s2.el, out));
    draw();
  }

  /* ---------- Cohen's kappa ---------- */
  function mountKappa(root) {
    let a = 20, b = 2, c = 0, d = 3; // a: both pass, b: A pass/B fail, c: A fail/B pass, d: both fail
    const res = h("div");
    const draw = () => {
      const n = a + b + c + d;
      res.innerHTML = "";
      if (!n) { res.append(h("p", {}, "Enter some counts.")); return; }
      const po = (a + d) / n;
      const pAyes = (a + b) / n, pByes = (a + c) / n;
      const pe = pAyes * pByes + (1 - pAyes) * (1 - pByes);
      const k = pe === 1 ? NaN : (po - pe) / (1 - pe);
      const verdict = !isFinite(k) ? "Undefined: both reviewers gave the same label to everything." : k < 0.2 ? "Poor - the rubric is unclear." : k < 0.4 ? "Fair - rewrite vague rubric rules." : k < 0.6 ? "Moderate - not reliable enough to automate yet." : k < 0.8 ? "Substantial - usually acceptable." : "Strong agreement.";
      res.append(bar("Raw agreement", po, "warn"), bar("Agreement expected by chance", pe, ""), h("p", { class: "aiqa-stat" }, "Cohen's kappa = " + num(k)), h("p", {}, verdict));
    };
    const inputs = [["Both PASS", a, (v) => { a = v; }], ["A pass, B fail", b, (v) => { b = v; }], ["A fail, B pass", c, (v) => { c = v; }], ["Both FAIL", d, (v) => { d = v; }]]
      .map(([l, v, set]) => numberInput(l, v, (x) => { set(x); draw(); }));
    const preset = (vals) => { [a, b, c, d] = vals; inputs.forEach((inp, idx) => { inp.input.value = vals[idx]; }); draw(); };
    root.append(h("div", { class: "aiqa-card" }, h("div", { class: "aiqa-grid2" }, inputs.map((x) => x.el)),
      h("div", { class: "aiqa-presets" }, "Try: ",
        h("button", { class: "aiqa-chip", onclick: () => preset([81, 9, 9, 1]) }, "90% agree, but…"),
        h("button", { class: "aiqa-chip", onclick: () => preset([20, 2, 0, 3]) }, "25 traces, 2 disagreements"),
        h("button", { class: "aiqa-chip", onclick: () => preset([40, 3, 2, 35]) }, "balanced & strong")), res));
    draw();
  }

  /* ---------- Judge confusion matrix ---------- */
  function mountJudge(root) {
    let pp = 40, pf = 5, fp = 8, ff = 27; // human pass & judge pass, human pass & judge fail, human fail & judge pass, human fail & judge fail
    const res = h("div");
    const draw = () => {
      res.innerHTML = "";
      const tpr = pp / (pp + pf), tnr = ff / (fp + ff);
      const precFail = ff / (ff + pf), recFail = tnr;
      const warn = [];
      if (isFinite(tnr) && tnr < 0.6) warn.push("The judge misses many real failures. Customers will see bad answers the judge called fine.");
      if (isFinite(tpr) && tpr < 0.6) warn.push("The judge flags many good answers. People will start ignoring it.");
      if (Math.abs(tpr - 0.5) < 0.08 || Math.abs(tnr - 0.5) < 0.08) warn.push("A rate near 50% means the judge is close to flipping a coin.");
      res.append(bar("TPR - human PASS that the judge also passes", tpr, tpr >= 0.9 ? "good" : "warn"), bar("TNR - human FAIL that the judge also fails (recall on failures)", tnr, tnr >= 0.9 ? "good" : "bad"),
        bar("Precision on failures - judge flags that are real failures", precFail, ""),
        warn.length ? h("ul", { class: "aiqa-warn" }, warn.map((w) => h("li", {}, w))) : h("p", { class: "aiqa-done" }, "Both rates are high - this judge looks aligned on this sample. Confirm once on a held-out test set."));
    };
    const cells = [["Human PASS · Judge PASS", pp, (v) => { pp = v; }], ["Human PASS · Judge FAIL", pf, (v) => { pf = v; }], ["Human FAIL · Judge PASS", fp, (v) => { fp = v; }], ["Human FAIL · Judge FAIL", ff, (v) => { ff = v; }]]
      .map(([l, v, set]) => numberInput(l, v, (x) => { set(x); draw(); }));
    const preset = (vals) => { [pp, pf, fp, ff] = vals; cells.forEach((c, idx) => { c.input.value = vals[idx]; }); draw(); };
    root.append(h("div", { class: "aiqa-card" }, h("div", { class: "aiqa-grid2" }, cells.map((c) => c.el)),
      h("div", { class: "aiqa-presets" }, "Try: ",
        h("button", { class: "aiqa-chip", onclick: () => preset([45, 0, 35, 0]) }, "lazy judge (always PASS)"),
        h("button", { class: "aiqa-chip", onclick: () => preset([43, 2, 3, 32]) }, "well aligned"),
        h("button", { class: "aiqa-chip", onclick: () => preset([40, 5, 8, 27]) }, "typical first try")), res));
    draw();
  }

  /* ---------- McNemar exact test ---------- */
  function binomTwoSided(b, c) {
    const n = b + c; if (n === 0) return 1;
    const k = Math.min(b, c);
    let logC = 0, sum = 0;
    for (let i = 0; i <= n; i++) {
      if (i > 0) logC += Math.log(n - i + 1) - Math.log(i);
      if (i <= k) sum += Math.exp(logC - n * Math.log(2));
    }
    return Math.min(1, 2 * sum);
  }
  function mountMcNemar(root) {
    let fixed = 4, broke = 0;
    const res = h("div");
    const draw = () => {
      const p = binomTwoSided(fixed, broke);
      res.innerHTML = "";
      res.append(h("p", { class: "aiqa-stat" }, "p-value ≈ " + num(p, 3)),
        h("p", {}, p < 0.05 ? "Unlikely to be luck (p < 0.05). The new version probably really is better on these cases." : "Could easily be luck. Only questions that flipped count - you need more test cases (aim for 100+) before claiming an improvement."));
    };
    const f = numberInput("Cases the new version FIXED", fixed, (v) => { fixed = v; draw(); });
    const b = numberInput("Cases the new version BROKE", broke, (v) => { broke = v; draw(); });
    root.append(h("div", { class: "aiqa-card" }, h("div", { class: "aiqa-grid2" }, f.el, b.el), res));
    draw();
  }

  /* ---------- Retrieval metrics ---------- */
  function mountRetrieval(root) {
    const data = readJSON(root) || {
      query: "how long is the warranty on the e-bike battery?",
      totalRelevant: 2,
      results: [
        ["Accessories catalogue: helmets and locks", false],
        ["Warranty policy: batteries are covered for 2 years", true],
        ["Battery care: charge between 20 and 80 percent", false],
        ["Warranty claims: send proof of purchase", true],
        ["Shipping times by country", false]
      ]
    };
    let rel = data.results.map((r) => r[1]), k = 3;
    const list = h("ol", { class: "aiqa-ranked" });
    const res = h("div");
    const draw = () => {
      list.innerHTML = "";
      data.results.forEach((r, idx) => {
        const cb = h("input", { type: "checkbox" }); cb.checked = rel[idx];
        cb.addEventListener("change", () => { rel[idx] = cb.checked; draw(); });
        list.append(h("li", { class: (idx < k ? "inside " : "outside ") + (rel[idx] ? "relevant" : "") }, h("label", {}, cb, " ", r[0])));
      });
      const top = rel.slice(0, k);
      const hits = top.filter(Boolean).length;
      const totalRel = Math.max(data.totalRelevant, rel.filter(Boolean).length);
      const first = rel.indexOf(true);
      res.innerHTML = "";
      res.append(bar("Hit@" + k + " (any relevant chunk in top " + k + ")", hits > 0 ? 1 : 0, hits > 0 ? "good" : "bad"),
        bar("Precision@" + k + " (share of top " + k + " that is relevant)", hits / k, ""),
        bar("Recall@" + k + " (share of all relevant chunks found)", totalRel ? hits / totalRel : 0, ""),
        h("p", { class: "aiqa-stat" }, "Reciprocal rank = " + (first < 0 ? "0" : "1/" + (first + 1) + " = " + num(1 / (first + 1)))));
    };
    const s = slider("Top-k cut-off", 1, data.results.length, 1, k, (v) => { k = v; draw(); });
    root.append(h("div", { class: "aiqa-card" }, h("p", {}, h("strong", {}, "Query: "), data.query), h("p", { class: "aiqa-muted" }, "Tick the chunks that actually answer the query. Rows inside the cut-off are highlighted."), s.el, list, res));
    draw();
  }

  /* ---------- Which eval should I use? ---------- */
  function mountEvalPicker(root) {
    const options = [
      ["There is one correct answer I can compute (SQL result, routing label, extracted field)", "Code check or exact match. Run the query or compare the label. No LLM judge needed - it is slower, costs money and can be wrong."],
      ["Open-ended, but I can write a good reference answer", "Reference-based check: compare against the reference with a code check or a reference-guided LLM judge, then spot-check by hand."],
      ["Subjective quality (tone, helpfulness, empathy)", "Humans rate a sample first using a rubric. Then automate with an LLM judge that you have checked against those human labels."],
      ["It must stick to sources (RAG answers, summaries)", "Groundedness check: split the answer into claims and verify each against the retrieved context (classifier or validated judge)."],
      ["An agent takes actions with tools", "Check the end state with code (did the return get created?), then tool-call checks and trajectory checks for how it got there."],
      ["A safety rule that must never break", "A dedicated code check or guardrail with its own CI gate, plus adversarial test cases. Never hide it inside an overall score."]
    ];
    const answer = h("div", { class: "aiqa-feedback", "aria-live": "polite" });
    root.append(h("div", { class: "aiqa-card" }, h("p", {}, h("strong", {}, "What are you trying to check?")),
      h("div", { class: "aiqa-options" }, options.map(([q, a]) => h("button", { class: "aiqa-option", onclick: (ev) => {
        root.querySelectorAll(".aiqa-option").forEach((b) => b.classList.remove("right")); ev.currentTarget.classList.add("right");
        answer.innerHTML = ""; answer.append(h("p", {}, h("strong", {}, "Use: "), a));
      } }, q))), answer));
  }

  /* ---------- Latest news (reads the JSON written by the daily updater) ---------- */
  function mountNews(root) {
    const limit = +(root.dataset.limit || 6);
    fetch(new URL("news/latest.json", siteRoot()).href, { cache: "no-store" })
      .then((r) => (r.ok ? r.json() : Promise.reject(r.status)))
      .then((data) => {
        root.innerHTML = "";
        const items = (data.items || []).slice(0, limit);
        if (!items.length) { root.append(h("p", { class: "aiqa-muted" }, "No news yet - the daily updater will fill this in.")); return; }
        root.append(h("div", { class: "aiqa-news-grid" }, items.map((it) => h("a", { class: "aiqa-news-card", href: it.url, target: "_blank", rel: "noopener" },
          h("span", { class: "aiqa-pill " + (it.category || "") }, it.category_label || it.category || "news"),
          h("strong", {}, it.title), h("span", { class: "aiqa-muted" }, it.source + " · " + (it.date || ""))))),
          h("p", { class: "aiqa-muted" }, "Updated " + (data.updated || "") + " · " + (data.total || items.length) + " items tracked"));
      })
      .catch(() => { root.innerHTML = ""; root.append(h("p", { class: "aiqa-muted" }, "News could not be loaded right now.")); });
  }

  /* ---------- mount everything ---------- */
  const MOUNTS = {
    progress: renderProgress, lessonbar: renderLessonbar, complete: mountComplete, quiz: mountQuiz, spot: mountSpot,
    nondeterminism: mountNondeterminism, passk: mountPassK, kappa: mountKappa, judge: mountJudge,
    mcnemar: mountMcNemar, retrieval: mountRetrieval, evalpicker: mountEvalPicker, news: mountNews
  };
  function decorateTiles() {
    const done = store.get("done", {});
    const next = nextModule();
    document.querySelectorAll(".aiqa-tile[data-module]").forEach((t) => {
      const id = t.dataset.module;
      t.classList.toggle("is-done", !!done[id]);
      t.classList.toggle("is-next", next >= 0 && MODULES[next][0] === id && Object.keys(done).length > 0);
    });
    document.querySelectorAll("[data-continue]").forEach((a) => {
      const n = nextModule();
      const started = Object.keys(store.get("done", {})).length > 0;
      if (n < 0) { a.href = new URL("play/final-quiz/", siteRoot()).href; a.textContent = "🏆 Take the final quiz"; }
      else { a.href = moduleUrl(n); a.textContent = started ? "▶ Continue: " + MODULES[n][1] : "🚀 Start learning"; }
    });
  }
  function setupChrome() {
    if (!document.querySelector(".aiqa-readbar")) {
      const bar = h("div", { class: "aiqa-readbar", "aria-hidden": "true" });
      document.body.append(bar);
      const onScroll = () => {
        const max = document.documentElement.scrollHeight - innerHeight;
        bar.style.width = (max > 0 ? (scrollY / max) * 100 : 0) + "%";
      };
      addEventListener("scroll", onScroll, { passive: true });
      if (window.document$) window.document$.subscribe(() => setTimeout(onScroll, 50));
    }
    document.querySelectorAll(".aiqa-tile:not([data-glow])").forEach((t) => {
      t.dataset.glow = "1";
      t.addEventListener("pointermove", (e) => {
        const r = t.getBoundingClientRect();
        t.style.setProperty("--mx", e.clientX - r.left + "px");
        t.style.setProperty("--my", e.clientY - r.top + "px");
      });
    });
    decorateTiles();
  }

  function mountAll() {
    document.querySelectorAll("[data-widget]").forEach((el) => {
      if (el.dataset.mounted) return;
      const fn = MOUNTS[el.dataset.widget];
      if (!fn) return;
      el.dataset.mounted = "1";
      el.classList.add("aiqa-widget");
      try { fn(el); } catch (e) { console.error("Widget failed", el.dataset.widget, e); }
    });
    setupChrome();
  }
  if (window.document$ && window.document$.subscribe) window.document$.subscribe(mountAll);
  else document.addEventListener("DOMContentLoaded", mountAll);
})();
