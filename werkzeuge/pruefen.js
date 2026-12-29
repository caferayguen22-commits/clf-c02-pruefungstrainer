// Prüft pruefungen.js gegen die Quelle: node werkzeuge/pruefen.js
const fs=require("fs"), path=require("path"), w=path.join(__dirname,"..");
const P=new Function(fs.readFileSync(path.join(w,"pruefungen.js"),"utf8")+";return PRUEFUNGEN")();
const Q=JSON.parse(fs.readFileSync(path.join(w,"quelle/aws-practice-exams.json"),"utf8"));
const orig=Q.exams.flatMap(e=>e.questions), neu=P.flatMap(p=>p.fragen), fehler=[];
if(neu.length!==orig.length) fehler.push(`${neu.length} statt ${orig.length} Fragen`);
orig.forEach((o,i)=>{ const n=neu[i]||{o:[],q:[],a:[]};
  if(n.id!==o.id) fehler.push(o.id+": falsche Reihenfolge");
  if(n.q[1]!==o.prompt || n.o.map(x=>x[1]).join("|")!==o.choices.join("|")) fehler.push(o.id+": englischer Text verändert");
  if(String(n.a)!==String(o.answers)) fehler.push(o.id+": Lösung verändert");
  if([n.q,...n.o].some(p=>!p[0]||!p[0].trim()||p[0]==="=")) fehler.push(o.id+": leerer Text");
  if(n.q[0]===n.q[1]) fehler.push(o.id+": Frage nicht übersetzt");
});
console.log(fehler.length?"FEHLER:\n"+fehler.join("\n"):`OK: ${neu.length} Fragen, ${neu.reduce((s,f)=>s+f.o.length,0)} Antworten, Lösungen unverändert, ${neu.filter(f=>f.h).length} Hinweise`);
process.exit(fehler.length?1:0);
