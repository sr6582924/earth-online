// Orthographic view. Arcs are illustrative, not live network traffic.
(() => {
  const canvas = document.querySelector("#globe"),
    ctx = canvas.getContext("2d");
  const pi = Math.PI,
    rad = pi / 180,
    cos = Math.cos,
    sin = Math.sin;
  let lon = 105,
    lat = 21,
    drag = null,
    queued = false;
  function xyz(l, b) {
    const a = l * rad,
      p = b * rad;
    return [cos(p) * sin(a), sin(p), cos(p) * cos(a)];
  }
  const land = [];
  landRows.forEach((row, j) => {
    const y = (j + 0.5) / 2 - 90,
      spacing = 0.51 / cos(y * rad);
    for (let i = 0; i < row.length; i += 2) {
      for (
        let k = Math.ceil(row[i] / 100 / spacing);
        k * spacing < row[i + 1] / 100;
        k++
      ) {
        const l = k * spacing;
        land.push(xyz(l, y));
      }
    }
  });
  const cities = [
    [116, 40],
    [139, 36],
    [103, 1],
    [151, -34],
    [73, 19],
    [55, 25],
    [36, -1],
    [28, -26],
    [10, 54],
    [-74, 41],
    [-122, 38],
    [-46, -23],
    [127, 37],
    [18, 60],
    [121, 14],
    [90, 24],
    [31, 30],
    [115, -32],
    [-99, 19],
    [-70, -33],
    [175, -41],
    [106, -6],
    [100, 56],
  ].map((v) => xyz(...v));
  const connections = [
    [0, 1],
    [0, 2],
    [0, 4],
    [0, 22],
    [2, 3],
    [2, 4],
    [2, 14],
    [2, 17],
    [3, 1],
    [4, 5],
    [5, 6],
    [5, 8],
    [6, 7],
    [6, 4],
    [8, 13],
    [8, 9],
    [8, 16],
    [9, 10],
    [9, 11],
    [9, 18],
    [10, 1],
    [11, 19],
    [12, 14],
    [13, 22],
    [14, 3],
    [14, 21],
    [15, 2],
    [17, 3],
    [18, 10],
    [18, 11],
    [20, 3],
    [21, 3],
    [22, 1],
  ];
  function draw() {
    queued = false;
    const n = Math.min(
      1800,
      Math.ceil(
        canvas.clientWidth * Math.min(2.25, window.devicePixelRatio + 0.8),
      ),
    );
    if (!n) return;
    if (canvas.width !== n) canvas.width = canvas.height = n;
    const scale = n / 720;
    ctx.setTransform(scale, 0, 0, scale, n / 2, n / 2);
    ctx.clearRect(-360, -360, 720, 720);
    const R = 273,
      s = sin(lon * rad),
      c = cos(lon * rad),
      u = sin(lat * rad),
      v = cos(lat * rad);
    function rot([a, b, d]) {
      const z = a * s + d * c;
      return [R * (c * a - s * d), R * (u * z - v * b), z * v + b * u];
    }
    function circle(x, y, r, color, stroke = 0) {
      ctx.beginPath();
      ctx.arc(x, y, r, 0, pi * 2);
      if (stroke) {
        ctx.lineWidth = stroke;
        ctx.strokeStyle = color;
        ctx.stroke();
      } else {
        ctx.fillStyle = color;
        ctx.fill();
      }
    }
    function glow(x, y, r, colors) {
      const g = ctx.createRadialGradient(x, y, 0, x, y, r);
      colors.forEach(([pos, col]) => g.addColorStop(pos, col));
      circle(x, y, r, g);
    }
    let seed = 723;
    const random = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
    for (let i = 0; i < 530; i++)
      circle(
        random() * 720 - 360,
        random() * 720 - 360,
        0.15 + random() * 0.88,
        "rgba(167,233,237," + random() * 0.42 + ")",
      );
    glow(0, 0, 350, [
      [0, "#0a3947"],
      [0.77, "#34c0d131"],
      [0.82, "#287c9c25"],
      [1, "#288e9c00"],
    ]);
    circle(0, 0, R, "#071827");
    ctx.save();
    ctx.beginPath();
    ctx.arc(0, 0, R, 0, pi * 2);
    ctx.clip();
    glow(-112, -145, 470, [
      [0, "#165668"],
      [0.46, "#0b344a"],
      [1, "#050e19"],
    ]);
    ctx.strokeStyle = "#81cbce42";
    ctx.lineWidth = 0.55;
    ctx.beginPath();
    function grid(start, end, fn) {
      let pen = false;
      for (let i = start; i <= end; i++) {
        const [x, y, z] = rot(fn(i));
        if (z >= 0) {
          if (pen) ctx.lineTo(x, y);
          else ctx.moveTo(x, y);
        }
        pen = z >= 0;
      }
    }
    for (let j = -75; j <= 75; j += 15) grid(-180, 180, (l) => xyz(l, j));
    for (let l = 0; l < 360; l += 15) grid(-90, 90, (j) => xyz(l, j));
    ctx.stroke();
    const colors = [
      "#1c677a",
      "#268a94",
      "#37acaa",
      "#53ccb7",
      "#6ae4c8",
      "#88f2cf",
      "#bcfbe2",
    ];
    for (const point of land) {
      const [x, y, z] = rot(point);
      if (z < 0) continue;
      const light =
        0.64 -
        (0.26 * x) / R -
        (0.2 * y) / R +
        0.09 * sin(x * 0.031 + y * 0.016) +
        0.12 * (random() - 0.5);
      ctx.fillStyle = colors[Math.max(0, Math.min(6, Math.floor(6 * light)))];
      const w = 0.87 + 0.64 * z;
      ctx.fillRect(x - w / 2, y - w / 2, w, w);
    }
    glow(0, 0, R, [
      [0, "#030f2000"],
      [0.78, "#051a3300"],
      [0.96, "#23799533"],
      [1, "#7effdc88"],
    ]);
    ctx.restore();
    circle(0, 0, R, "#8ffae8ab", 1.2);
    circle(0, 0, R + 6, "#94e6f22a", 0.75);
    for (let i = 0; i < 120; i++) {
      const a = (pi * i) / 60;
      ctx.beginPath();
      ctx.moveTo(302 * cos(a), 302 * sin(a));
      const d = i % 5 ? 305 : 310;
      ctx.lineTo(d * cos(a), d * sin(a));
      ctx.lineWidth = 0.85;
      ctx.strokeStyle = i % 5 ? "#79c1cc45" : "#81c9d786";
      ctx.stroke();
    }
    connections.forEach(([i, j]) => {
      const a = cities[i],
        b = cities[j],
        distance = Math.hypot(...a.map((x, k) => x - b[k]));
      let pen = false;
      ctx.beginPath();
      for (let step = 0; step <= 60; step++) {
        const t = step / 60,
          p = a.map((x, k) => x * (1 - t) + b[k] * t);
        const factor = (1 + distance * 0.21 * sin(t * pi)) / Math.hypot(...p);
        const [x, y, z] = rot(p.map((val) => val * factor));
        const show = z >= 0 || x * x + y * y > R * R;
        if (show) {
          if (pen) ctx.lineTo(x, y);
          else ctx.moveTo(x, y);
        }
        pen = show;
      }
      ctx.lineWidth = 1.08;
      ctx.strokeStyle = "#ffe8a3ac";
      ctx.stroke();
    });
    for (const point of cities) {
      const [x, y, z] = rot(point);
      if (z < 0.02) continue;
      glow(x, y, 15, [
        [0, "#ffcb68dc"],
        [0.4, "#ffa63760"],
        [1, "#ffd47700"],
      ]);
      circle(x, y, 6, "#ffe29f88", 0.95);
      circle(x, y, 3.2, "#fff6ca");
    }
    document.querySelector("#pos").textContent =
      Math.abs(lat).toFixed(1) +
      "°" +
      (lat < 0 ? "S" : "N") +
      "  " +
      Math.abs(lon).toFixed(1) +
      "°" +
      (lon < 0 ? "W" : "E");
  }
  function update(x, y) {
    lon = (((x % 360) + 540) % 360) - 180;
    lat = Math.max(-85, Math.min(85, y));
    if (!queued) {
      queued = true;
      requestAnimationFrame(draw);
    }
  }
  canvas.onpointerdown = (e) => {
    canvas.setPointerCapture(e.pointerId);
    drag = [e.clientX, e.clientY, lon, lat];
  };
  canvas.onpointermove = (e) => {
    if (drag)
      update(
        drag[2] - ((e.clientX - drag[0]) * 165) / canvas.clientWidth,
        drag[3] + ((e.clientY - drag[1]) * 165) / canvas.clientWidth,
      );
  };
  canvas.onlostpointercapture = () => (drag = null);
  canvas.onkeydown = (e) => {
    const d = {
      ArrowRight: [-12, 0],
      ArrowLeft: [12, 0],
      ArrowUp: [0, -10],
      ArrowDown: [0, 10],
    }[e.key];
    if (d) {
      e.preventDefault();
      update(lon + d[0], lat + d[1]);
    }
  };
  document.querySelector("#reset").onclick = () => update(105, 21);
  new ResizeObserver(() => update(lon, lat)).observe(canvas);
  draw();
})();
