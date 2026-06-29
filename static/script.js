document.getElementById("btn").onclick = async ()=>{

const data = {
disciplina: document.getElementById("disciplina").value,
conteudo: document.getElementById("conteudo").value,
objetivos: [document.getElementById("objetivos").value],
habilidades: [document.getElementById("habilidades").value],
metodologia: document.getElementById("metodologia").value,
recursos: [document.getElementById("recursos").value]
};

const form = new FormData();
form.append("planejamento", new Blob([JSON.stringify(data)],{type:"application/json"}));

const r = await fetch("/gerar-word",{method:"POST",body:form});

if(!r.ok){
alert("erro ao gerar");
return;
}

const blob = await r.blob();
const a = document.createElement("a");
a.href = URL.createObjectURL(blob);
a.download="PLANO_FINAL.docx";
a.click();
}
