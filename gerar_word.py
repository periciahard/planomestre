from docx import Document
import os

DAYS = ["SEGUNDA","TERCA","QUARTA","QUINTA","SEXTA"]

def safe(v):
    if isinstance(v,list):
        return "\n".join(v)
    return str(v or "")

def montar(data):
    return f"""DISCIPLINA: {data.get('disciplina','')}

CONTEUDO:
{safe(data.get('conteudo'))}

OBJETIVOS:
{safe(data.get('objetivos'))}

HABILIDADES:
{safe(data.get('habilidades'))}

METODOLOGIA:
{safe(data.get('metodologia'))}

RECURSOS:
{safe(data.get('recursos'))}
"""

def gerar(data, template="templates/template.docx"):

    doc = Document(template)

    plano = montar(data)

    mapa = {
        "{{SEGUNDA}}": plano,
        "{{TERCA}}": plano,
        "{{QUARTA}}": plano,
        "{{QUINTA}}": plano,
        "{{SEXTA}}": plano
    }

    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for k,v in mapa.items():
                    if k in cell.text:
                        cell.text = cell.text.replace(k,v)

    out = "output/PLANO_FINAL_TRAVADO.docx"
    os.makedirs("output", exist_ok=True)
    doc.save(out)

    return out
