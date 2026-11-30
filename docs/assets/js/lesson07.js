"use strict";
(() => {
  const el = id => document.getElementById(id);
  const write = (id, text) => { el(id).textContent = text; };
  const pyType = value => value === null ? "NoneType" : Array.isArray(value) ? "list" : typeof value === "object" ? "dict" : typeof value === "boolean" ? "bool" : typeof value === "string" ? "str" : Number.isInteger(value) ? "int (aptuvens modelis)" : "float";
  const validate = () => {
    try {
      const parsed = JSON.parse(el("l7-json-input").value);
      write("l7-json-out", "Derīgs JSON. Aptuvenais Python tips: " + pyType(parsed) + "\n" + JSON.stringify(parsed, null, 2));
    } catch {
      write("l7-json-out", "Nederīgs JSON. Pārbaudi pēdiņas, komatus, iekavas un true/false/null.");
    }
  };
  el("l7-json-input").addEventListener("input", validate);
  const example = (id, value) => el(id).addEventListener("click", () => { el("l7-json-input").value = value; validate(); });
  example("l7-json-good", '{"pilsēta": "Rīga", "aktīvs": true}');
  example("l7-json-bad", "{'pilsēta': 'Rīga', 'aktīvs': True}");
  example("l7-json-comma", '{"pilsēta": "Rīga",}');
  validate();
  const env = () => write("l7-env-out", el("l7-install").value === el("l7-run-env").value ? "Importēšana izdodas (modelī, ja instalācija veiksmīga)." : "ModuleNotFoundError (modelī — pakotne nav instalēta izvēlētajā vidē).");
  ["l7-install","l7-run-env"].forEach(id => el(id).addEventListener("change", env));
  env();
  let x;
  const kernel = () => write("l7-kernel", x === undefined ? "Kodols: x nav definēts." : "Kodols: x = " + x);
  el("l7-cell1").addEventListener("click", () => {
    const raw = el("l7-x").value.trim();
    if (!raw || !Number.isSafeInteger(Number(raw)) || Math.abs(Number(raw)) > Number.MAX_SAFE_INTEGER / 2) {
      write("l7-cell-out", "Modelī ievadi drošu veselu skaitli.");
      return;
    }
    x = Number(raw); kernel();
  });
  el("l7-cell2").addEventListener("click", () => write("l7-cell-out", x === undefined ? "NameError: name 'x' is not defined" : String(x * 2)));
  el("l7-reset").addEventListener("click", () => { x = undefined; kernel(); write("l7-cell-out", ""); });
  kernel();

  // Ligzdoto JSON datu modelis; datu kopija no datasets/recipes.json.
  const recipes = [{"name":"Kartupeļu zupa","ingredients":["kartupelis","burkāns","sīpols"],"minutes":35},{"name":"Cepti kartupeļi","ingredients":["kartupelis","eļļa","sāls"],"minutes":25},{"name":"Burkānu salāti","ingredients":["burkāns","ābols"],"minutes":15}];
  const recipeSelect = el("l7-recipe"), keySelect = el("l7-recipe-key"), ingredientSelect = el("l7-ingredient");
  const showRecipe = () => {
    const index = Number(recipeSelect.value), recipe = recipes[index], key = keySelect.value;
    let value = recipe[key], expression = 'data["recipes"][' + index + ']["' + key + '"]';
    ingredientSelect.disabled = key !== "ingredients";
    if (key === "ingredients" && ingredientSelect.value !== "all") {
      const i = Number(ingredientSelect.value);
      value = value[i]; expression += "[" + i + "]";
    }
    write("l7-recipe-out", expression + "\n" + JSON.stringify(value, null, 2) + "\nPython tips: " + pyType(value));
  };
  const resetIngredients = () => {
    ingredientSelect.replaceChildren(new Option("Viss saraksts", "all"));
    recipes[Number(recipeSelect.value)].ingredients.forEach((v, i) => ingredientSelect.add(new Option("[" + i + "] " + v, String(i))));
    showRecipe();
  };
  recipeSelect.addEventListener("change", resetIngredients);
  keySelect.addEventListener("change", showRecipe);
  ingredientSelect.addEventListener("change", showRecipe);
  resetIngredients();

  const operations = {
    dumps: 'text = json.dumps(data)\nRezultāts: str atmiņā',
    loads: 'data = json.loads(text)\nRezultāts: Python objekts atmiņā',
    dump: 'with open("data.json", "w", encoding="utf-8") as file:\n    json.dump(data, file)\nRezultāts: fails diskā',
    load: 'with open("data.json", encoding="utf-8") as file:\n    data = json.load(file)\nRezultāts: Python objekts atmiņā'
  };
  const operation = () => write("l7-operation-out", operations[el("l7-json-operation").value]);
  el("l7-json-operation").addEventListener("change", operation);
  operation();
  el("l7-run-all").addEventListener("click", () => {
    const raw = el("l7-x").value.trim();
    if (!raw || !Number.isSafeInteger(Number(raw)) || Math.abs(Number(raw)) > Number.MAX_SAFE_INTEGER / 2) {
      write("l7-cell-out", "Modelī ievadi drošu veselu skaitli."); return;
    }
    el("l7-cell1").click(); el("l7-cell2").click();
  });

})();
