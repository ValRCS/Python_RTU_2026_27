"use strict";
(() => {
  const by = id => document.getElementById(id);
  const write = (id, value) => { by(id).textContent = value; };
  const todos = [{"userId":1,"id":1,"title":"Read API docs","completed":false},{"userId":1,"id":2,"title":"Install requests","completed":true},{"userId":1,"id":3,"title":"Save JSON","completed":true},{"userId":2,"id":4,"title":"Check status","completed":false},{"userId":2,"id":5,"title":"Write a function","completed":true}];
  const data = {"recipes":[{"id":1,"name":"Potato pancakes","ingredients":["Potato","Egg","Salt"],"cookTimeMinutes":20,"rating":4.7},{"id":2,"name":"Tomato soup","ingredients":["Tomato","Onion","Salt"],"cookTimeMinutes":25,"rating":4.5},{"id":3,"name":"Roasted potatoes","ingredients":["Potato","Oil","Salt"],"cookTimeMinutes":35,"rating":4.8},{"id":4,"name":"Omelette","ingredients":["Egg","Salt"],"cookTimeMinutes":10,"rating":4.2},{"id":5,"name":"Potato salad","ingredients":["Potato","Onion","Oil"],"cookTimeMinutes":15,"rating":4.6},{"id":6,"name":"Rice bowl","ingredients":["Rice","Oil"],"cookTimeMinutes":20,"rating":4.4}],"total":6,"skip":0,"limit":6};
  const pretty = value => JSON.stringify(value, null, 2);
  const change = (ids, fn) => ids.forEach(id => by(id).addEventListener("change", fn));
  function flow() {
    const isTodo = by("l9-flow").value === "todos";
    write("l9-flow-out", "GET " + (isTodo ? "/todos/1" : "/recipes?limit=1") +
      "\nHTTP 200 OK\nContent-Type: application/json\n\n" +
      pretty(isTodo ? todos[0] : {recipes: data.recipes.slice(0,1), total: data.total, skip:0, limit:1}));
  }
  by("l9-send").addEventListener("click", flow); flow();
  function params() {
    const resource = by("l9-resource").value;
    const user = by("l9-user").value, completed = by("l9-completed").value;
    by("l9-completed").disabled = resource !== "todos";
    const p = {};
    if (user) p.userId = Number(user);
    if (resource === "todos" && completed) p.completed = completed;
    const base = "https://jsonplaceholder.typicode.com/" + resource;
    const q = new URLSearchParams(p).toString();
    const url = base + (q ? "?" + q : "");
    write("l9-url", url); by("l9-open").href = url;
    write("l9-param-code", "import requests\nurl = " + JSON.stringify(base) +
      "\nparams = " + pretty(p) + "\nresponse = requests.get(url, params=params, timeout=10)\nresponse.raise_for_status()\ndata = response.json()");
  }
  change(["l9-resource","l9-user","l9-completed"], params); params();
  const mini = {recipes: data.recipes.slice(0,1), total: 1};
  write("l9-json-source", pretty(mini));
  function explore() {
    const first = mini.recipes[0];
    const values = {recipes:[mini.recipes,"list"],first:[first,"dict"],name:[first.name,"str"],
      ingredients:[first.ingredients,"list"],ingredient:[first.ingredients[0],"str"],total:[mini.total,"int"]};
    const [value,type] = values[by("l9-path").value];
    write("l9-json-out", "Python tips: " + type + "\n" + pretty(value));
  }
  change(["l9-path"], explore); explore();
  function filter() {
    const minutes = Number(by("l9-minutes").value);
    const query = by("l9-ingredient").value.trim().toLowerCase();
    const sort = by("l9-sort").checked;
    const rows = data.recipes.filter(r => r.cookTimeMinutes <= minutes &&
      (!query || r.ingredients.some(s => s.toLowerCase().includes(query))));
    if (sort) rows.sort((a,b) => b.rating-a.rating);
    write("l9-filter-code", "limit = " + minutes + "\nquery = " + JSON.stringify(query) +
      "\nrows = [r for r in recipes if r['cookTimeMinutes'] <= limit\n        and (not query or any(query in s.lower() for s in r['ingredients']))]" +
      (sort ? "\nrows.sort(key=lambda r: r['rating'], reverse=True)" : ""));
    const avg = rows.length ? (rows.reduce((s,r)=>s+r.cookTimeMinutes,0)/rows.length).toFixed(2) : "nav datu";
    write("l9-filter-out", "Atrastas: " + rows.length + " | Vidēji min: " + avg +
      "\n" + rows.map(r=>r.name+" — "+r.cookTimeMinutes+" min, "+r.rating).join("\n"));
  }
  ["l9-minutes","l9-ingredient"].forEach(id=>by(id).addEventListener("input",filter));
  change(["l9-sort"],filter); filter();
  const statuses = {"200":"OK → raise_for_status neizmet HTTPError; pārbaudi JSON un shēmu.",
    "400":"Bad Request → HTTPError; pārbaudi parametrus.", "401":"Unauthorized → HTTPError; pārbaudi autentifikāciju.",
    "403":"Forbidden → HTTPError; nepārvari piekļuves liegumu.", "404":"Not Found → HTTPError; pārbaudi URL.",
    "429":"Too Many Requests → HTTPError; ievēro Retry-After.", "500":"Server Error → HTTPError; mēģini vēlāk.",
    timeout:"Timeout → RequestException; izmanto lokālu paraugu.", json:"200 → JSONDecodeError; atbilde nav derīgs JSON.",
    schema:"200 + derīgs JSON → ValueError/KeyError vai validācijas kļūda; pārbaudi struktūru."};
  function status(){write("l9-status-out",statuses[by("l9-status").value]);}
  change(["l9-status"],status); status();
  let skip=0;
  function page(){
    const limit=Number(by("l9-limit").value);
    const rows=data.recipes.slice(skip,skip+limit);
    write("l9-page-out","GET /recipes?limit="+limit+"&skip="+skip+
      "\ntotal="+data.total+" | saņemti="+rows.length+"\n"+rows.map(r=>r.name).join("\n"));
    by("l9-prev").disabled=skip===0;
    by("l9-next").disabled=skip+limit>=data.total;
  }
  by("l9-limit").addEventListener("change",()=>{skip=0;page();});
  by("l9-prev").addEventListener("click",()=>{skip=Math.max(0,skip-Number(by("l9-limit").value));page();});
  by("l9-next").addEventListener("click",()=>{const n=Number(by("l9-limit").value);if(skip+n<data.total)skip+=n;page();});
  page();
})();
