/* Prasa datus serverim un ieliek tos lapā.
   fetch("/api/live") dara to pašu, ko Python requests.get(...).json() */
"use strict";

const ATJAUNOT_MS = 2000;
const el = (id) => document.getElementById(id);

// ---------- Skaitļu un laika noformēšana (latviski: komats, nevis punkts) ----------
const skaitlis = (v, cipari = 0) => v.toLocaleString("lv-LV", { minimumFractionDigits: cipari, maximumFractionDigits: cipari });
const NAV = "nav datu";

function procenti(v, uzAss) {
  if (v === null || v === undefined) return NAV;
  return `${skaitlis(v, uzAss || v >= 99.95 ? 0 : 1)} %`;
}

/** 1536 -> "1,5 KiB". Katra nākamā vienība ir 1024 reizes lielāka. */
function baiti(v, uzAss) {
  if (v === null || v === undefined) return NAV;
  const vienibas = ["B", "KiB", "MiB", "GiB", "TiB", "PiB"];
  let i = 0;
  while (v >= 1024 && i < vienibas.length - 1) { v /= 1024; i++; }
  return `${skaitlis(v, i === 0 || uzAss || v >= 100 ? 0 : 1)} ${vienibas[i]}`;
}
const atrums = (v, uzAss) => (v === null || v === undefined ? NAV : `${baiti(v, uzAss)}/s`);

const laiks = (t, opcijas) => new Date(t * 1000).toLocaleString("lv-LV", opcijas);
const HM = { hour: "2-digit", minute: "2-digit" };
const laiksIss = (t, diapazons) => laiks(t, diapazons === "7d" ? { day: "numeric", month: "numeric" } : HM);
const laiksPilns = (t) => laiks(t, { day: "numeric", month: "numeric", ...HM, second: "2-digit" });

function ilgums(sekundes) {
  const minutes = Math.floor(sekundes / 60);
  const [d, h, m] = [Math.floor(minutes / 1440), Math.floor(minutes / 60) % 24, minutes % 60];
  return (d ? `${d} d ` : "") + (d || h ? `${h} h ` : "") + `${m} min`;
}

// ---------- Stāvokļa vērtējums: tās pašas robežas, kas system_info_dashboard.py ----------
const limenis = (v) => (v === null || v === undefined ? "" : v < 70 ? "labi" : v < 90 ? "uzmanibu" : "kritiski");
const SLODZE = { labi: "Slodze normāla", uzmanibu: "Augsta slodze", kritiski: "Ļoti augsta slodze", "": NAV };
const ATMINA = { labi: "Atmiņas pietiek", uzmanibu: "Atmiņa pildās", kritiski: "Atmiņa gandrīz pilna", "": NAV };
const VIETA = { labi: "Vietas pietiek", uzmanibu: "Disks pildās", kritiski: "Disks gandrīz pilns", "": NAV };

function zime(id, v, vardi) {
  el(id).dataset.limenis = limenis(v);
  el(id).textContent = vardi[limenis(v)];
}
function josla(elements, v, arLimeni) {
  elements.firstElementChild.style.width = `${Math.min(100, Math.max(0, v ?? 0))}%`;
  if (arLimeni) elements.dataset.limenis = limenis(v);
}
function jaunaJosla(v, arLimeni) {
  const j = html("div", "josla");
  j.append(html("span"));
  josla(j, v, arLimeni);
  return j;
}

// ---------- Grafiki ----------
const CPU = { lauks: "cpu", nosaukums: "CPU", klase: "k-cpu" };
const RAM = { lauks: "ram", nosaukums: "RAM", klase: "k-ram" };
const LEJUP = { lauks: "net_down", nosaukums: "Lejup", klase: "k-ienak" };
const AUGSUP = { lauks: "net_up", nosaukums: "Augšup", klase: "k-iziet" };
const LASA = { lauks: "disk_read", nosaukums: "Lasa", klase: "k-ienak" };
const RAKSTA = { lauks: "disk_write", nosaukums: "Raksta", klase: "k-iziet" };
const grafiki = [
  new Grafiks(el("grafiks-slodze"), [CPU, RAM], procenti, 100),
  new Grafiks(el("grafiks-tikls"), [LEJUP, AUGSUP], atrums),
  new Grafiks(el("grafiks-disks"), [LASA, RAKSTA], atrums),
];

// ---------- Lapas stāvoklis ----------
let diapazons = "10m";
let kartot = "cpu";
let pauze = false;
let radiPrivato = false;
let info = null;
let pedejie = null; // pēdējā /api/live atbilde
let vesturesLaiks = 0; // kad pēdējoreiz prasīta 24 h vai 7 d vēsture

// ---------- Attēlošana ----------
function raditTiesraidi(d, punkti) {
  // Procesora vērtējumam ņemam 30 sekunžu vidējo, lai īss lēciens nesatrauktu
  const pusminute = punkti.slice(-15).map((p) => p.cpu).filter((v) => v !== null);
  el("cpu-vertiba").textContent = procenti(d.cpu.percent);
  el("cpu-papildu").textContent = `${d.cpu.cores.length} loģiskie kodoli` + (d.cpu.freq_mhz ? ` · ${skaitlis(d.cpu.freq_mhz / 1000, 2)} GHz` : "");
  sikgrafiks(el("cpu-sik"), punkti, [CPU], 100);
  zime("cpu-zime", pusminute.length ? pusminute.reduce((a, b) => a + b) / pusminute.length : d.cpu.percent, SLODZE);

  el("ram-vertiba").textContent = procenti(d.ram.percent);
  el("ram-papildu").textContent = `aizņemti ${baiti(d.ram.used)} no ${baiti(d.ram.total)}`;
  sikgrafiks(el("ram-sik"), punkti, [RAM], 100);
  zime("ram-zime", d.ram.percent, ATMINA);

  el("tikls-vertiba").textContent = `↓ ${atrums(d.rates.net_down)}`;
  el("tikls-papildu").textContent = `↑ ${atrums(d.rates.net_up)}`;
  sikgrafiks(el("tikls-sik"), punkti, [LEJUP, AUGSUP]);
  el("tikls-kopa").textContent = `Kopā ↓ ${baiti(d.counters.net_down)} · ↑ ${baiti(d.counters.net_up)}`;

  el("kodoli").replaceChildren(...d.cpu.cores.map((v, i) => {
    const kodols = html("div", "kodols");
    kodols.append(html("span", "kluss", i + 1), jaunaJosla(v), html("span", "", `${skaitlis(v)} %`));
    return kodols;
  }));
  if (d.processes) raditProcesus(d.processes);
  if (d.disks) raditDiskus(d.disks, d.battery);
}

function raditProcesus(p) {
  const saraksts = kartot === "cpu" ? p.by_cpu : p.by_ram;
  el("procesi").replaceChildren(...saraksts.map((g) => {
    const rinda = html("tr");
    const nosaukums = html("td", "", g.count > 1 ? `${g.name} (${g.count})` : g.name);
    nosaukums.title = g.name;
    const cpu = html("td"), arJoslu = html("div", "ar-joslu");
    arJoslu.append(jaunaJosla(g.cpu), html("span", "", procenti(g.cpu)));
    cpu.append(arJoslu);
    rinda.append(nosaukums, cpu, html("td", "", baiti(g.ram)));
    return rinda;
  }));
  el("procesi-kopa").textContent = `Kopā ${skaitlis(p.total)} procesi; vienādi nosauktie saskaitīti kopā. 100 % ir viss procesors.`;
  el("pasa-paterins").textContent = `Šis panelis pats patērē ${procenti(p.self.cpu)} procesora un ${baiti(p.self.ram)} atmiņas.`;
}

function raditDiskus(diski, baterija) {
  const galvenais = diski[0];
  if (galvenais) {
    el("disks-virsraksts").textContent = `Disks ${galvenais.name}`;
    el("disks-vertiba").textContent = procenti(galvenais.percent);
    el("disks-papildu").textContent = `brīvi ${baiti(galvenais.free)} no ${baiti(galvenais.total)}`;
    josla(el("disks-josla"), galvenais.percent, true);
  }
  zime("disks-zime", galvenais?.percent, VIETA);
  el("diski").replaceChildren(...diski.map((d) => {
    const bloks = html("div", "disks"), rinda = html("p");
    rinda.append(html("span", "", d.name), html("span", "kluss", `${procenti(d.percent)} · brīvi ${baiti(d.free)} no ${baiti(d.total)}`));
    bloks.append(rinda, jaunaJosla(d.percent, true));
    return bloks;
  }));
  el("baterija").hidden = !baterija;
  if (baterija) {
    const stavoklis = baterija.plugged ? "pieslēgta tīklam" : baterija.seconds_left ? `atlicis ap ${ilgums(baterija.seconds_left)}` : "darbojas no baterijas";
    el("baterija-teksts").replaceChildren(html("span", "", procenti(baterija.percent, true)), html("span", "kluss", stavoklis));
    josla(el("baterija-josla"), baterija.percent);
  }
}

function raditVesturi(v) {
  grafiki.forEach((g) => g.radit(v));
  el("statistika").replaceChildren(...[CPU, RAM].map((s) => {
    const rinda = html("tr"), virsraksts = html("th");
    virsraksts.scope = "row";
    virsraksts.append(html("i", `svitra ${s.klase}`), s.nosaukums);
    const st = v.stats[s.lauks] || {};
    rinda.append(virsraksts, ...["min", "avg", "max", "p95"].map((k) => html("td", "", procenti(st[k]))));
    return rinda;
  }));
  // Tabulā rādām ne vairāk kā 20 punktus, jaunākos augšā
  const solis = Math.max(1, Math.ceil(v.points.length / 20));
  const izveletie = [...v.points].reverse().filter((_, i) => i % solis === 0);
  el("datu-tabula").replaceChildren(...izveletie.map((p) => {
    const rinda = html("tr");
    rinda.append(...[laiksPilns(p.t), procenti(p.cpu), procenti(p.ram), atrums(p.net_down), atrums(p.net_up), atrums(p.disk_read), atrums(p.disk_write)].map((t) => html("td", "", t)));
    return rinda;
  }));
  el("vestures-piezime").textContent = v.range === "10m" ? "Mērījums ik pēc 2 sekundēm" : "Statistika no minūšu vidējām vērtībām";
}

function raditInfo() {
  if (!info) return;
  el("dators").textContent = [info.os, info.cpu_model, `${baiti(info.ram_total)} RAM`].filter(Boolean).join(" · ");
  const slepts = (v) => (radiPrivato ? v : "••••••••");
  const rindas = [
    ["Operētājsistēma", info.os],
    ["OS versija", info.os_version],
    ["Arhitektūra", info.machine],
    ["Procesors", info.cpu_model || NAV],
    ["Kodoli", `${info.cores_physical ?? "?"} fiziskie, ${info.cores_logical} loģiskie`],
    ["Dators darbojas", `${ilgums(Date.now() / 1000 - info.boot_time)} (kopš ${laiks(info.boot_time, { dateStyle: "short", timeStyle: "short" })})`],
    ["Python", info.python],
    ["Virtuālā vide", info.venv ? "jā" : "nē"],
    ["Datora nosaukums", slepts(info.hostname)],
    ["Interpretators", slepts(info.interpreter)],
    ["Paneļa mape", slepts(info.folder)],
  ];
  el("info").replaceChildren(...rindas.map(([nosaukums, vertiba]) => {
    const bloks = html("div");
    bloks.append(html("dt", "", nosaukums), html("dd", "", vertiba));
    return bloks;
  }));
}

function savienojums(lim, teksts) {
  el("savienojums").dataset.limenis = lim;
  el("savienojums").textContent = teksts;
  document.body.classList.toggle("novecojis", lim === "kritiski");
}

// ---------- Datu iegūšana ----------
async function prasit(cels) {
  // Ja serveris 5 sekundēs neatbild, pieprasījumu pārtraucam
  const atbilde = await fetch(cels, { signal: AbortSignal.timeout(5000) });
  if (!atbilde.ok) throw new Error(`HTTP ${atbilde.status}`);
  return atbilde.json();
}

async function prasitVesturi(piespiedu) {
  // Garākā vēsture mainās reizi minūtē, tāpēc to prasām ik pēc 30 sekundēm
  if (!piespiedu && Date.now() - vesturesLaiks < 30000) return;
  const prasitais = diapazons;
  const vesture = await prasit(`/api/history?range=${prasitais}`);
  vesturesLaiks = Date.now();
  // Kamēr gaidījām atbildi, lietotājs varēja izvēlēties citu diapazonu
  if (prasitais === diapazons && prasitais !== "10m") raditVesturi(vesture);
}

async function atjaunot() {
  try {
    if (!info) info = await prasit("/api/info");
    // Promise.all prasa abus vienlaikus un sagaida abas atbildes
    const [dati, desmit] = await Promise.all([prasit("/api/live"), prasit("/api/history?range=10m")]);
    if (pauze) return;
    raditInfo();
    if (!dati.t) return savienojums("", "Gatavojas…");
    pedejie = dati;
    raditTiesraidi(dati, desmit.points);
    if (diapazons === "10m") raditVesturi(desmit);
    else await prasitVesturi();
    // Serveris atbild, bet mērītājs vairs nemēra? Arī tas jāparāda
    if (desmit.now - dati.t > 10) savienojums("kritiski", `Dati novecojuši · ${laiks(dati.t, { timeStyle: "medium" })}`);
    else savienojums("labi", `Tiešraide · ${laiks(dati.t, { timeStyle: "medium" })}`);
  } catch (kluda) {
    console.error(kluda);
    savienojums("kritiski", "Serveris neatbild");
  }
}

/** Atjauno, tad gaida. Nākamo reizi sāk tikai pēc tam, kad iepriekšējā beigusies. */
async function cikls() {
  // Ja cilne nav redzama, serveri netraucējam
  if (!pauze && !document.hidden) await atjaunot();
  setTimeout(cikls, ATJAUNOT_MS);
}

// ---------- Pogas ----------
function piespiest(selektors, izveleta) {
  document.querySelectorAll(selektors).forEach((p) => p.setAttribute("aria-pressed", String(p === izveleta)));
}

document.querySelectorAll("[data-diapazons]").forEach((poga) => poga.addEventListener("click", () => {
  diapazons = poga.dataset.diapazons;
  piespiest("[data-diapazons]", poga);
  el("csv").href = `/export.csv?range=${diapazons}`;
  (diapazons === "10m" ? prasit("/api/history?range=10m").then((v) => diapazons === "10m" && raditVesturi(v)) : prasitVesturi(true))
    .catch((kluda) => { console.error(kluda); savienojums("kritiski", "Serveris neatbild"); });
}));

document.querySelectorAll("[data-kartot]").forEach((poga) => poga.addEventListener("click", () => {
  kartot = poga.dataset.kartot;
  piespiest("[data-kartot]", poga);
  if (pedejie?.processes) raditProcesus(pedejie.processes);
}));

el("pauze").addEventListener("click", () => {
  pauze = !pauze;
  el("pauze").textContent = pauze ? "Turpināt" : "Pauze";
  el("pauze").setAttribute("aria-pressed", String(pauze));
  if (pauze) savienojums("uzmanibu", "Pauze");
  else atjaunot();
});

el("radit-privato").addEventListener("click", () => {
  radiPrivato = !radiPrivato;
  el("radit-privato").textContent = radiPrivato ? "Paslēpt datora nosaukumu un ceļus" : "Rādīt datora nosaukumu un ceļus";
  el("radit-privato").setAttribute("aria-pressed", String(radiPrivato));
  raditInfo();
});

// Tēma: auto (kā sistēmā) -> gaiša -> tumša. Izvēli atceras pārlūks
const TEMAS = { auto: "auto", gaisa: "gaiša", tumsa: "tumša" };
let tema = "auto";
try { tema = localStorage.getItem("tema") || "auto"; } catch { /* krātuve aizliegta */ }
function lietotTemu() {
  if (!(tema in TEMAS)) tema = "auto";
  document.documentElement.dataset.tema = tema;
  el("tema").textContent = `Tēma: ${TEMAS[tema]}`;
}
el("tema").addEventListener("click", () => {
  const visas = Object.keys(TEMAS);
  tema = visas[(visas.indexOf(tema) + 1) % visas.length];
  try { localStorage.setItem("tema", tema); } catch { /* krātuve aizliegta */ }
  lietotTemu();
});
lietotTemu();

document.addEventListener("visibilitychange", () => { if (!document.hidden && !pauze) atjaunot(); });
cikls();
