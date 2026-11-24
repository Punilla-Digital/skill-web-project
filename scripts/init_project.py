import argparse
from pathlib import Path
parser=argparse.ArgumentParser(description="Crear estructura de proyecto web sin sobrescribir")
parser.add_argument("path",type=Path)
parser.add_argument("--name",default="Proyecto web")
parser.add_argument("--proposals", type=int, default=0, help="Cantidad de carpetas de propuestas")
a=parser.parse_args()
if a.proposals < 0:
    parser.error("--proposals debe ser mayor o igual a cero")
dirs=["research/references","research/screenshots","assets/source","assets/approved","reviews","deploy"]
dirs.extend(f"prototypes/option-{index:02d}" for index in range(1, a.proposals + 1))
if a.proposals:
    dirs.append("prototypes/synthesis")
for d in dirs: (a.path/d).mkdir(parents=True,exist_ok=True)
texts={"brief":"Objetivo, audiencia, propuesta, conversión, marca y restricciones.","scope":"Páginas, entregables, exclusiones y criterios de aceptación.","decisions":"| Fecha | Decisión | Fundamento | Aprobación |\n|---|---|---|---|", "feedback":"| Ronda | Página | Observación | Acción | Estado |\n|---|---|---|---|---|", "pending":"| Página | Pendiente | Responsable | Estado |\n|---|---|---|---|", "content-inventory":"| Recurso | Origen | Derechos | Selección | Ubicación | Estado |\n|---|---|---|---|---|---|", "roadmap":"| Etapa | Tareas | Validación | Estado | Commit |\n|---|---|---|---|---|", "release":"Origen, destino, procedimiento, autorización, URL y comprobaciones."}
(a.path/"docs").mkdir(parents=True,exist_ok=True)
for name,body in texts.items():
    f=a.path/"docs"/(name+".md")
    try:
        with f.open("x",encoding="utf-8") as out: out.write("# "+a.name+" — "+name+"\n\n"+body+"\n")
    except FileExistsError: pass
print("Estructura preparada en",a.path.resolve())
