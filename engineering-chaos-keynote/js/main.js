/* ==========================================================================
   One Year of Engineering Chaos — behaviour layer
   Animated counters · Matrix rain · Confetti · Timeline glow
   ========================================================================== */
(function () {
  "use strict";

  /* ---------------- Animated counters ---------------- */
  function animateCount(el) {
    if (el.dataset.done) return;
    el.dataset.done = "1";
    var target = parseFloat(el.getAttribute("data-count"));
    var suffix = el.getAttribute("data-suffix") || "";
    var duration = 1400;
    var start = null;

    function step(ts) {
      if (!start) start = ts;
      var progress = Math.min((ts - start) / duration, 1);
      var eased = 1 - Math.pow(1 - progress, 3);
      var val = Math.round(eased * target);
      el.textContent = val + suffix;
      if (progress < 1) requestAnimationFrame(step);
      else el.textContent = target + suffix;
    }
    requestAnimationFrame(step);
  }

  function animateCountersIn(slideEl) {
    if (!slideEl) return;
    var counters = slideEl.querySelectorAll("[data-count]");
    counters.forEach(function (el) {
      animateCount(el);
    });
    var bars = slideEl.querySelectorAll(".progress-fill");
    bars.forEach(function (b) {
      var w = b.getAttribute("data-width") || "0%";
      requestAnimationFrame(function () {
        b.style.width = w;
      });
    });
  }

  /* ---------------- Matrix rain canvas (Timeline slide) ---------------- */
  function initMatrixRain() {
    var canvas = document.getElementById("matrix-canvas");
    if (!canvas) return;
    var ctx = canvas.getContext("2d");
    var cols, drops;
    var chars = "01ABCDEF{}<>/;=+-*#SELECTINSERTDELETEGITCOMMITPUSH";

    function resize() {
      canvas.width = canvas.offsetWidth;
      canvas.height = canvas.offsetHeight;
      cols = Math.floor(canvas.width / 22);
      drops = new Array(cols).fill(0).map(function () {
        return Math.random() * -50;
      });
    }
    resize();
    window.addEventListener("resize", resize);

    var running = true;
    function draw() {
      if (!running) return;
      ctx.fillStyle = "rgba(3,5,10,0.14)";
      ctx.fillRect(0, 0, canvas.width, canvas.height);
      ctx.font = "18px 'JetBrains Mono', monospace";
      for (var i = 0; i < cols; i++) {
        var text = chars[Math.floor(Math.random() * chars.length)];
        var x = i * 22;
        var y = drops[i] * 22;
        var grad = Math.random() > 0.94 ? "#7CFF6B" : "#00D4FF";
        ctx.fillStyle = grad;
        ctx.globalAlpha = 0.55;
        ctx.fillText(text, x, y);
        if (y > canvas.height && Math.random() > 0.975) drops[i] = 0;
        drops[i]++;
      }
      requestAnimationFrame(draw);
    }
    draw();
    canvas._stop = function () { running = false; };
    canvas._start = function () {
      resize();
      if (!running) { running = true; draw(); }
    };
  }

  /* ---------------- Confetti (Thank You slide) ---------------- */
  function initConfetti() {
    var canvas = document.getElementById("confetti-canvas");
    if (!canvas) return;
    var ctx = canvas.getContext("2d");
    var particles = [];
    var colors = ["#00D4FF", "#FFB000", "#7CFF6B", "#FF5F6D", "#ffffff"];

    function resize() {
      canvas.width = canvas.offsetWidth;
      canvas.height = canvas.offsetHeight;
    }
    resize();
    window.addEventListener("resize", resize);

    function spawn() {
      particles = [];
      for (var i = 0; i < 140; i++) {
        particles.push({
          x: Math.random() * canvas.width,
          y: -20 - Math.random() * canvas.height * 0.5,
          r: 4 + Math.random() * 6,
          c: colors[Math.floor(Math.random() * colors.length)],
          vy: 2 + Math.random() * 3.2,
          vx: -1.4 + Math.random() * 2.8,
          rot: Math.random() * 360,
          vrot: -6 + Math.random() * 12,
          shape: Math.random() > 0.5 ? "rect" : "circle",
        });
      }
    }

    var raf = null;
    function loop() {
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      var alive = false;
      particles.forEach(function (p) {
        p.x += p.vx;
        p.y += p.vy;
        p.rot += p.vrot;
        if (p.y < canvas.height + 30) alive = true;
        ctx.save();
        ctx.translate(p.x, p.y);
        ctx.rotate((p.rot * Math.PI) / 180);
        ctx.fillStyle = p.c;
        if (p.shape === "rect") ctx.fillRect(-p.r / 2, -p.r / 4, p.r, p.r / 2);
        else {
          ctx.beginPath();
          ctx.arc(0, 0, p.r / 2, 0, Math.PI * 2);
          ctx.fill();
        }
        ctx.restore();
      });
      if (alive) raf = requestAnimationFrame(loop);
    }

    canvas._fire = function () {
      resize();
      spawn();
      if (raf) cancelAnimationFrame(raf);
      loop();
    };
  }

  /* ---------------- Auto slide numbering ---------------- */
  function numberSlides() {
    var sections = document.querySelectorAll(".slides > section");
    var total = sections.length;
    sections.forEach(function (sec, i) {
      var badge = sec.querySelector(".slide-index");
      if (badge) badge.textContent = String(i + 1).padStart(2, "0") + " / " + String(total).padStart(2, "0");
    });
  }

  /* ---------------- Wire up to Reveal lifecycle ---------------- */
  function boot() {
    numberSlides();
    initMatrixRain();
    initConfetti();

    Reveal.on("slidechanged", function (event) {
      animateCountersIn(event.currentSlide);

      var matrixCanvas = document.getElementById("matrix-canvas");
      if (matrixCanvas) {
        if (event.currentSlide.querySelector("#matrix-canvas")) {
          matrixCanvas._start && matrixCanvas._start();
        }
      }

      if (event.currentSlide.classList.contains("thankyou-slide")) {
        var c = document.getElementById("confetti-canvas");
        if (c && c._fire) setTimeout(c._fire, 250);
      }
    });

    // Animate the very first slide on load
    setTimeout(function () {
      animateCountersIn(Reveal.getCurrentSlide());
    }, 400);
  }

  if (window.Reveal) {
    if (Reveal.isReady()) boot();
    else Reveal.on("ready", boot);
  } else {
    document.addEventListener("DOMContentLoaded", function () {
      if (window.Reveal) {
        Reveal.on("ready", boot);
      }
    });
  }
})();
