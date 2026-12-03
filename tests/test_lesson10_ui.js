"use strict";
// Minimal DOM harness for all six laboratories. No dependencies.
const assert=require("node:assert/strict");
const fs=require("node:fs");
const path=require("node:path");
const root=path.resolve(__dirname,"..");
const html=fs.readFileSync(path.join(root,"docs/lessons/10-sqlite/index.html"),"utf8");
const nodes=new Map();
for(const match of html.matchAll(/\bid="([^"]+)"/g)) {
  nodes.set(match[1],{value:"",textContent:"",events:{},addEventListener(e,fn){this.events[e]=fn;}});
}
function node(id){const n=nodes.get("l10-"+id);assert.ok(n,id);return n;}
for(const [id,value] of Object.entries({user:"all",status:"all",sort:"asc",limit:"all",title:"Test",id:"4",groupby:"completed",compare:"filter","join-user":"all","join-type":"inner"})) node(id).value=value;
global.document={getElementById(id){assert.ok(nodes.has(id),id);return nodes.get(id);}};
require(path.join(root,"docs/assets/js/lesson10.js"));
function change(id,value){node(id).value=value;node(id).events.change();}
function click(id){node(id).events.click();}
function out(id){return node(id).textContent;}
assert.match(out("select-out"),/Read API docs/);
change("user","1");change("status","1");change("sort","desc");change("limit","1");
assert.match(out("select-sql"),/WHERE user_id=1 AND completed=1/);
assert.match(out("select-out"),/Save JSON/);
assert.doesNotMatch(out("select-out"),/Install requests/);
click("add");assert.match(out("crud-out"),/6 \| 1 \| Test \| 0/);
click("finish");assert.match(out("crud-out"),/4 \| 2 \| Check status \| 1/);
click("delete");assert.doesNotMatch(out("crud-out"),/Check status/);
click("reset");assert.match(out("crud-out"),/Check status/);
assert.match(out("group-out"),/0 \| 2\n1 \| 3/);
change("groupby","user_id");assert.match(out("group-out"),/1 \| 3\n2 \| 2/);
click("tx-change");assert.match(out("tx-out"),/apstiprināts: 0 \| darba stāvoklis: 1/);
click("tx-rollback");assert.match(out("tx-out"),/darba stāvoklis: 0/);
click("tx-change");click("tx-commit");assert.match(out("tx-out"),/apstiprināts: 1 \| darba stāvoklis: 1/);
change("compare","count");assert.match(out("compare-out"),/Rezultāts:\n3/);
change("join-user","3");assert.match(out("join-out"),/nav ierakstu/);
change("join-type","left");assert.match(out("join-out"),/Līga \| NULL/);
console.log("Six SQLite browser laboratories passed DOM-harness checks.");
