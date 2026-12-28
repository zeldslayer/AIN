"""Documentary successor: preserve F01 byte-for-byte except continuity pointer."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
BASE = "c6493ae2bf84e78bca260106033a60d1ba7d0b2b"
TREE = "6180f9d5ba80b2f0c1b06522f49895f52ac38497"
MAIN = "8384da7553d05330968fdac4b0363359edbb6fca"
BRANCH = "ain-s01/s01-6-cierre-r2"
DIR = ".github/ain-s01-6-cierre/"
PROFILE = DIR + "profile.json"
MODIFIED = {"INICIO_SIGUIENTE_CHAT.md"}
ADDED = {DIR + p for p in ("EVIDENCIA_MANUAL.json", "MATRIZ_ACEPTACION.json", "gate.py", "test_gate.py", "run_ci.py", "REGISTRO_REVISION.json", "REVISION_RED_GREEN.txt", "CI_WINDOWS_R2.md", "profile.json")} | {
    ".github/workflows/ain-s01-6-cierre.yml",
    "especificacion/ux/AIN-S01_6_CIERRE.md",
    "continuidad/cierres/AIN-S01-6-MANUAL.json",
    "continuidad/fuentes/AIN-S01-6-MANUAL_RESPUESTA.md",
    "continuidad/planes/AIN-S01-6-CIERRE.json",
    "continuidad/cierres/AIN-S01-6-CIERRE.json",
    "continuidad/fuentes/AIN-S01-6-CIERRE_PROPUESTA.md",
    "continuidad/fuentes/AIN-S01-6-CIERRE_RESPUESTA.md",
}
MANUAL_IDS = ["T04-09"] + [f"VM-S01.{i:02}" for i in range(1, 9)]
CONTEXTS = ["Roads", "Quays", "Flood Walls", "Canals", "Fences", "Sin contrato seleccionado"]

def require(ok, message):
    if not ok:
        raise ValueError(message)

def digest(b):
    return hashlib.sha256(b).hexdigest()

AUTHORITY = {'continuidad/fuentes/AIN-S01-6-MANUAL_RESPUESTA.md': 'd2ce482b9aeec40f884862a5d0c32024945753a195fc834ff6758b6e7fa999be', 'continuidad/fuentes/AIN-S01-6-CIERRE_PROPUESTA.md': '6b17df5ce5a6c5cc280cb997f4bd341e26ac3a27479a6931ef455f2aa790a155', 'continuidad/fuentes/AIN-S01-6-CIERRE_RESPUESTA.md': '738ab98f926f1385d90fe7fc6629d67d0b049e1c7ad56ff8da21710f3377ff48', '.github/ain-s01-6-cierre/MATRIZ_ACEPTACION.json': '8f4917344b06bf87265ac3eb33ab944e1eeee575a6897bbfa40b1a5a964c33c4', '.github/ain-s01-6-cierre/EVIDENCIA_MANUAL.json': 'a5b7a7f9c6de067cf4b80ff353871cc44263fb8454659637cf669983490bd4d3'}

def validate_semantics(data):
    matrix = json.loads(data[DIR + "MATRIZ_ACEPTACION.json"])
    prior = json.loads(data[".github/ain-s01-6/MATRIZ_CA.json"])
    require([r["id"] for r in matrix["rows"]] == [f"CA{i:02}" for i in range(1, 11)], "CA población")
    for old, new in zip(prior["rows"], matrix["rows"]):
        if old["id"] != "CA07":
            require({k: new[k] for k in old} == old, "CA histórica alterada")
        else:
            require(new["estado"] == "PASS_MANUAL_CON_RESERVAS" and new["pruebas"] == old["pruebas"] + ["test_target_client_size_all_contexts", "test_scroll_exposes_ground_and_preserves_draft_and_fixed_confirm"], "CA07 incorrecta")
        require(new["aceptacion"] in ("ACEPTADO_EN_ALCANCE", "ACEPTADO_CON_RESERVAS_DOCUMENTALES"), "CA no dispuesta")
    require([r["id"] for r in matrix["manual"]] == MANUAL_IDS and matrix["manual_pending"] == [], "manual población")
    require([r["resultado"] for r in matrix["manual"]] == ["NO_OBSERVABLE_UI" if i == "VM-S01.03" else "PASS" for i in MANUAL_IDS], "manual disposición alterada")
    require([r["id"] for r in matrix["reservas_documentales"]] == ["RD01", "RD02", "RD03", "RD04"], "reservas ausentes")
    require(all(r["disposicion"] == "ACEPTADA_NO_BLOQUEANTE" and r["autoridad"] == "continuidad/fuentes/AIN-S01-6-CIERRE_RESPUESTA.md" and r["limite"].strip() for r in matrix["reservas_documentales"]), "reserva no dispuesta")
    manual = json.loads(data["continuidad/cierres/AIN-S01-6-MANUAL.json"])
    require([r["id"] for r in manual["resultados"]] == MANUAL_IDS and [r["estado"] for r in manual["resultados"]] == ["diferido" if i == "VM-S01.03" else "aprobacion_explicita" for i in MANUAL_IDS], "C01 manual incorrecto")
    e = json.loads(data[DIR + "EVIDENCIA_MANUAL.json"])
    require(e["commit"] == BASE and e["source_zip_sha256"] == "c93f5879a819a695bf290d2dd593648311275387425ef433f4807e74809cc27d" and e["private_checkpoint_sha256"] == "4f4340c4a40742f6d1b223f23f20ca0ad03bb091d80b917f0c957a6aa54ac637", "evidencia identidad")
    require((e["font"], e["font_pt"], e["platform"], e["scale_owner_percent"], e["dpi"], e["dpr"]) == ("Noto Sans", 9, "windows", 100, 96, 1), "entorno nativo")
    rows = e["captures"]
    require([r["sequence"] for r in rows] == list(range(1, 12)) and [r["context"] for r in rows[:6]] == CONTEXTS, "capturas población")
    require(all(r["client"] == r["central"] and r["save_visible"] and r["selector_visible"] for r in rows), "visibilidad/dimensiones")
    require(all(r["client"] == [1100,650] for r in rows[:6]) and rows[6]["client"] == [1429,846] and rows[9]["client"] == [863,433] and rows[10]["client"] == [1100,650], "mediciones tamaño")
    require(len({r["identity"] for r in rows}) == 1 and len({r["geometry_sha256"] for r in rows[:6]}) == len({r["geometry_sha256"] for r in rows[6:]}) == 1 and rows[0]["geometry_sha256"] != rows[6]["geometry_sha256"], "borrador/identidad")
    approval = json.loads(data["continuidad/cierres/AIN-S01-6-CIERRE.json"])
    require([r["id"] for r in approval["resultados"]] == ["AIN-S01.6-CIERRE"] and approval["resultados"][0]["estado"] == "aprobacion_explicita", "autorización de cierre no expresa")
    require(all(digest(data[p]) == h for p,h in AUTHORITY.items()), "fuente de autoridad, matriz revisada o evidencia alterada")
    require(matrix["overall"] == "SUFICIENCIA_ACEPTADA_CIERRE_CONDICIONADO_PQA", "estado prematuro")

def main(mode):
    spec = importlib.util.spec_from_file_location("historic", ROOT/".github/ain-s01-2-f03/gate.py")
    old = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(old)
    git = old.git
    head = git(ROOT, "rev-parse", "HEAD").decode().strip()
    require(git(ROOT, "rev-parse", BASE+"^{tree}").decode().strip() == TREE, "árbol base incorrecto")
    require(git(ROOT, "rev-parse", "refs/remotes/origin/main").decode().strip() == MAIN, "main cambió")
    require(git(ROOT, "rev-list", "--parents", "-n", "1", head).decode().split() == [head, BASE], "padre incorrecto")
    if os.getenv("GITHUB_ACTIONS") == "true":
        require((os.getenv("GITHUB_SHA"), os.getenv("GITHUB_REF"), os.getenv("GITHUB_REPOSITORY")) == (head, "refs/heads/"+BRANCH, "zeldslayer/AIN"), "evento incorrecto")
    before, after = old.inventory(ROOT, BASE), old.inventory(ROOT, head)
    require(set(after) == set(before) | ADDED and not ADDED & set(before), "inventario alterado")
    require({p for p in before if before[p] != after[p]} == MODIFIED, "blob histórico/producto alterado")
    require(all(after[p][:2] == ("100644", "blob") for p in ADDED | MODIFIED), "modo inesperado")
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        data = old.scan(ROOT,head,after,tmp)
        expected = dict(base_commit=BASE, base_tree=TREE, added=sorted(ADDED), modified=sorted(MODIFIED), hashes={p:digest(data[p]) for p in sorted((ADDED|MODIFIED)-{PROFILE})})
        require(json.loads(data[PROFILE]) == expected, "perfil o huellas alterados")
        record = json.loads(data[DIR+"REGISTRO_REVISION.json"])
        require(record["base_commit"] == BASE and record["base_tree"] == TREE and set(record["cambios"]) == ADDED|MODIFIED, "registro revisión incompleto")
        for p,item in record["cambios"].items():
            require(item["accion"] == ("modificado" if p in MODIFIED else "nuevo") and item["justificacion"].strip(), "justificación/acción de revisión ausente")
        for axis in ("revision_estandares","revision_especificacion"):
            require(record[axis]["estado"] == "PASS" and record[axis]["hallazgos_materiales_abiertos"] == [] and record[axis]["evidencia"].strip(), "revisión abierta")
        require(data["INICIO_SIGUIENTE_CHAT.md"].endswith(git(ROOT,"show",BASE+":INICIO_SIGUIENTE_CHAT.md")), "historia alterada")
        validate_semantics(data)
        old.c01(old.scan(ROOT,BASE,before,tmp) if mode == "entrada" else data,tmp,{"entrada":"86 lotes, 386 registros, 9 pendientes","salida":"87 lotes, 387 registros, 0 pendientes"}[mode])
    print("PASS: PQA S01.6-CIERRE "+mode,flush=True)

if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in ("entrada","salida"):
        raise SystemExit("modo inválido")
    main(sys.argv[1])
