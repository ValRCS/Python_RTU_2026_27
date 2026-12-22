/* Līniju grafiki SVG formātā, bez ārējām bibliotēkām.
   Šis fails ir gatavs rīks: kursā to nav jāprot uzrakstīt no jauna.
   Galvenā doma: katru punktu (laiks, vērtība) pārrēķina par vietu ekrānā (x, y). */
"use strict";

const SVG = "http://www.w3.org/2000/svg";

/** Izveido SVG elementu ar atribūtiem. */
function svg(nosaukums, atributi, teksts) {
  const elements = document.createElementNS(SVG, nosaukums);
  for (const [k, v] of Object.entries(atributi || {})) elements.setAttribute(k, v);
  if (teksts !== undefined) elements.textContent = teksts;
  return elements;
}

/** Izveido HTML elementu. Tekstu liekam ar textContent, lai to nevar izpildīt kā HTML. */
function html(nosaukums, klase, teksts) {
  const elements = document.createElement(nosaukums);
  if (klase) elements.className = klase;
  if (teksts !== undefined) elements.textContent = teksts;
  return elements;
}

/** Sadala punktus nepārtrauktos posmos: kur datu nav, līniju pārtraucam. */
function posmi(punkti, lauks, atstarpe) {
  const rezultats = [];
  let posms = [];
  let ieprieks = null;
  for (const p of punkti) {
    if (p[lauks] === null || (ieprieks !== null && p.t - ieprieks > atstarpe)) {
      if (posms.length) rezultats.push(posms);
      posms = [];
    }
    if (p[lauks] !== null) posms.push(p);
    ieprieks = p.t;
  }
  if (posms.length) rezultats.push(posms);
  return rezultats;
}

/** Zīmē līnijas un aizpildījumu zem tām dotajā SVG elementā. */
function zimetSerijas(attels, punkti, serijas, atstarpe, x, y, pamats) {
  for (const s of serijas) {
    for (const posms of posmi(punkti, s.lauks, atstarpe)) {
      const cels = posms.map((p, i) => `${i ? "L" : "M"}${x(p.t).toFixed(1)} ${y(p[s.lauks]).toFixed(1)}`).join("");
      if (posms.length === 1) {
        attels.append(svg("circle", { class: `punkts ${s.klase}`, cx: x(posms[0].t), cy: y(posms[0][s.lauks]), r: 4 }));
        continue;
      }
      attels.append(svg("path", { class: `laukums ${s.klase}`, d: `${cels}L${x(posms.at(-1).t).toFixed(1)} ${pamats}L${x(posms[0].t).toFixed(1)} ${pamats}Z` }));
      attels.append(svg("path", { class: `linija ${s.klase}`, d: cels }));
    }
  }
}

/** Ērta augšējā robeža ātrumam: 4 iedaļas ar apaļiem skaitļiem (KiB, MiB, GiB). */
function apalaRobeza(maksimums) {
  let robeza = 4 * 1024;
  while (robeza < maksimums) robeza *= 2;
  return robeza;
}

/** Vietas uz laika ass: pilnas minūtes, stundas vai pusnaktis pēc vietējā laika. */
function laikaIedalas(no, lidz, platums) {
  const garums = lidz - no;
  // 7 dienu grafikā rakstām tikai datumus, tāpēc solis ir vismaz viena diena
  const soli = garums > 2 * 86400 ? [86400, 172800] : [60, 120, 300, 3600, 7200, 14400, 21600, 43200];
  const der = soli.find((s) => garums / s <= platums / 70) || soli.at(-1);
  const nobide = new Date(lidz * 1000).getTimezoneOffset() * 60;
  const iedalas = [];
  for (let t = Math.ceil((no - nobide) / der) * der + nobide; t <= lidz; t += der) iedalas.push(t);
  return iedalas;
}

/** Pilns grafiks ar asīm, leģendu un vērtību nolasīšanu ar peli vai bultiņām. */
class Grafiks {
  constructor(vieta, serijas, formats, maksimums) {
    Object.assign(this, { vieta, serijas, formats, maksimums });
    this.dati = null;
    this.izveletsLaiks = null; // laiks, virs kura atrodas pele
    this.legenda = html("div", "legenda");
    this.attels = svg("svg", { tabindex: 0, role: "img" });
    this.uzraksts = html("div", "uzraksts");
    this.uzraksts.hidden = true;
    this.tukss = html("div", "tukss");
    vieta.append(this.legenda, this.attels, this.uzraksts, this.tukss);

    this.attels.addEventListener("pointermove", (n) => {
      const kaste = this.attels.getBoundingClientRect();
      this.izveleties((n.clientX - kaste.left - this.kreisa) / this.platums);
    });
    const beigt = () => { this.izveletsLaiks = null; this.zimetIzveli(); };
    this.attels.addEventListener("pointerleave", beigt);
    this.attels.addEventListener("blur", beigt);
    this.attels.addEventListener("keydown", (n) => {
      if (!this.dati || !this.dati.points.length || !["ArrowLeft", "ArrowRight"].includes(n.key)) return;
      n.preventDefault();
      const punkti = this.dati.points;
      let i = this.izveletsLaiks === null ? punkti.length - 1 : punkti.indexOf(this.tuvakais()) + (n.key === "ArrowLeft" ? -1 : 1);
      this.izveletsLaiks = punkti[Math.max(0, Math.min(punkti.length - 1, i))].t;
      this.zimetIzveli();
    });
    new ResizeObserver(() => this.zimet()).observe(vieta);
  }

  radit(dati) { this.dati = dati; this.zimet(); }

  izveleties(dala) {
    if (!this.dati || !this.dati.points.length) return;
    this.izveletsLaiks = this.no + dala * (this.lidz - this.no);
    this.zimetIzveli();
  }

  tuvakais() {
    return this.dati.points.reduce((a, b) => Math.abs(b.t - this.izveletsLaiks) < Math.abs(a.t - this.izveletsLaiks) ? b : a);
  }

  zimet() {
    if (!this.dati || !this.vieta.clientWidth) return;
    const { points, now, seconds, step, saved, range } = this.dati;
    const augstums = this.vieta.clientHeight - 24;
    const kopa = this.vieta.clientWidth;
    this.kreisa = this.maksimums ? 44 : 78;
    this.platums = kopa - this.kreisa - 10;
    const augsa = 10, pamats = augstums - 26;
    [this.no, this.lidz] = [now - seconds, now];

    const vertibas = points.flatMap((p) => this.serijas.map((s) => p[s.lauks])).filter((v) => v !== null);
    const lielakais = this.maksimums || apalaRobeza(Math.max(0, ...vertibas));
    this.x = (t) => this.kreisa + ((t - this.no) / seconds) * this.platums;
    this.y = (v) => pamats - (v / lielakais) * (pamats - augsa);
    Object.assign(this, { augsa, pamats });

    this.attels.setAttribute("viewBox", `0 0 ${kopa} ${augstums}`);
    this.attels.setAttribute("height", augstums);
    this.attels.replaceChildren();
    for (let i = 0; i <= 4; i++) {
      const v = (lielakais * i) / 4;
      this.attels.append(
        svg("line", { class: i ? "tikls-linija" : "ass-linija", x1: this.kreisa, x2: kopa - 10, y1: this.y(v), y2: this.y(v) }),
        svg("text", { x: this.kreisa - 8, y: this.y(v) + 4, "text-anchor": "end" }, this.formats(v, true)));
    }
    for (const t of laikaIedalas(this.no, this.lidz, this.platums)) {
      this.attels.append(svg("text", { x: this.x(t), y: augstums - 6, "text-anchor": "middle" }, laiksIss(t, range)));
    }
    zimetSerijas(this.attels, points, this.serijas, step * 3.5, this.x, this.y, pamats);
    this.izvele = svg("g");
    this.attels.append(this.izvele);

    this.tukss.hidden = points.length > 0;
    this.tukss.textContent = saved || range === "10m"
      ? "Vēsture vēl krājas: tiklīdz paies pilna minūte, parādīsies pirmais punkts."
      : "Panelis palaists ar --bez-vestures, tāpēc šim periodam datu nav.";
    this.zimetLegendu(points.at(-1));
    this.zimetIzveli();
  }

  zimetLegendu(pedejais) {
    this.legenda.replaceChildren(...this.serijas.map((s) => {
      const ieraksts = html("span");
      ieraksts.append(html("i", `svitra ${s.klase}`), `${s.nosaukums} `);
      // Garākajos periodos pēdējais punkts ir vidējais, nevis pašreizējā vērtība,
      // tāpēc to blakus tiešraides kartītēm nerādām
      if (pedejais && this.dati.range === "10m") ieraksts.append(html("b", "", this.formats(pedejais[s.lauks])));
      return ieraksts;
    }));
    this.attels.setAttribute("aria-label", "Līniju grafiks. Vērtības nolasi ar bultiņām pa kreisi un pa labi. " +
      (pedejais ? this.serijas.map((s) => `${s.nosaukums}: ${this.formats(pedejais[s.lauks])}`).join(", ") : "Datu vēl nav."));
  }

  zimetIzveli() {
    if (!this.izvele) return;
    this.izvele.replaceChildren();
    this.uzraksts.hidden = this.izveletsLaiks === null || !this.dati.points.length;
    if (this.uzraksts.hidden) return;
    const p = this.tuvakais();
    const x = this.x(p.t);
    this.izvele.append(svg("line", { class: "krusts", x1: x, x2: x, y1: this.augsa, y2: this.pamats }));
    this.uzraksts.replaceChildren(html("div", "kluss", laiksPilns(p.t)));
    for (const s of this.serijas) {
      if (p[s.lauks] !== null) this.izvele.append(svg("circle", { class: `punkts ${s.klase}`, cx: x, cy: this.y(p[s.lauks]), r: 4.5 }));
      const rinda = html("div");
      rinda.append(html("i", `svitra ${s.klase}`), html("b", "", this.formats(p[s.lauks])), ` ${s.nosaukums}`);
      this.uzraksts.append(rinda);
    }
    // Uzrakstu novietojam tajā pusē, kur tam pietiek vietas
    const platums = this.uzraksts.offsetWidth;
    const pa_labi = x + 12 + platums < this.vieta.clientWidth;
    this.uzraksts.style.left = `${Math.max(0, pa_labi ? x + 12 : x - 12 - platums)}px`;
  }
}

/** Mazs grafiks kartītē: bez asīm, tikai tendence. */
function sikgrafiks(vieta, punkti, serijas, maksimums) {
  const platums = vieta.clientWidth, augstums = vieta.clientHeight;
  const attels = svg("svg", { viewBox: `0 0 ${platums} ${augstums}`, height: augstums, "aria-hidden": "true" });
  attels.append(svg("line", { class: "tikls-linija", x1: 0, x2: platums, y1: augstums - 1, y2: augstums - 1 }));
  if (punkti.length > 1) {
    const lidz = punkti.at(-1).t, no = lidz - 120; // pēdējās 2 minūtes
    const redzamie = punkti.filter((p) => p.t >= no);
    const lielakais = maksimums || apalaRobeza(Math.max(0, ...redzamie.flatMap((p) => serijas.map((s) => p[s.lauks] ?? 0))));
    zimetSerijas(attels, redzamie, serijas, 7, (t) => ((t - no) / 120) * platums, (v) => augstums - 2 - (v / lielakais) * (augstums - 5), augstums - 1);
  }
  vieta.replaceChildren(attels);
}
