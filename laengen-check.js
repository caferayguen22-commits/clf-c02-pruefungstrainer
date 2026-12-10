// Prüft, ob die richtige Antwort auffällig oft die längste ist (Rate-Tipp vermeiden).
// Aufruf im Ordner Pruefungs-Quiz:  node laengen-check.js
// Ziel: "richtig = längste" bei etwa 25 % (Zufall bei 4 Antworten), Median-Verhältnis nahe 1,0.
const fs = require("fs");
eval(fs.readFileSync("fragen.js", "utf8") + ";global.F=FRAGEN");
const T = x => Array.isArray(x) ? x[0] : x;
let n = 0, top = 0, ratios = [], auffaellig = [];
F.forEach((f, i) => {
  if (f.a.length !== 1) return;
  n++;
  const ls = f.o.map(o => T(o).length), c = ls[f.a[0]];
  const w = ls.filter((_, j) => j !== f.a[0]);
  const avg = w.reduce((a, b) => a + b, 0) / w.length;
  ratios.push(c / avg);
  const istLaengste = c === Math.max(...ls) && ls.filter(v => v === c).length === 1;
  if (istLaengste) top++;
  if (istLaengste && c > 1.2 * avg && c - avg >= 8) auffaellig.push(i + 1);
});
ratios.sort((a, b) => a - b);
console.log("Fragen mit einer richtigen Antwort:", n);
console.log("Richtige Antwort ist die längste:", top, "(" + (100 * top / n).toFixed(0) + " %, Zufall 25 %)");
console.log("Median Länge richtig / Länge falsch:", ratios[Math.floor(n / 2)].toFixed(2));
console.log("Auffällig (länger als 1,2x und mind. 8 Zeichen, nur Satz-Antworten sinnvoll):", auffaellig.length ? auffaellig.join(", ") : "keine");
