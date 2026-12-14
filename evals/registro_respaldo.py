"""Registro configurable del Crítico de respaldo (PD-FAMILIA-RESPALDO-02).

Lee un archivo de kuvexta-archivo-operativo. No copia sus filas y no elige
una herramienta por su nombre: cualquiera entra si su fila admite el rol.
Si el archivo no se puede leer, el modo no es INDEPENDIENTE.

La auditoría del registro de comandos solo corre cuando
``critic.command_registry_audit`` está encendido en ``04_critic.config.yaml``.
"""
from __future__ import annotations

import re
from pathlib import Path

DOCUMENTO = "PD-FAMILIA-RESPALDO-02"
RUTA_EN_ARCHIVO = "plantillas/reglas/PD_FAMILIA_RESPALDO_02_20261209.md"
FLAG = "critic.command_registry_audit"
# Vocabulario de la sección 6 del registro: «vigente» admite, «retirada» no.
ESTADO_QUE_ADMITE = "vigente"
COLUMNAS = (
    "herramienta",
    "laboratorio y familia",
    "roles admitidos",
    "condiciones",
    "estado",
)
_MENOR = re.compile(r"(?:^|[^a-z0-9])(?:mini|flash)(?:[^a-z0-9]|$)", re.IGNORECASE)


class RegistroError(ValueError):
    """El registro no se puede leer o no trae la tabla de la sección 6."""


def auditoria_activa(config: dict) -> bool:
    raw = (config.get("flags") or {}).get(FLAG) or {}
    return raw.get("enabled") is True


def _celdas(linea: str) -> list[str]:
    partes = [p.strip() for p in linea.strip().strip("|").split("|")]
    return partes


def _es_separador(celdas: list[str]) -> bool:
    return bool(celdas) and all(re.fullmatch(r":?-{3,}:?", c.replace(" ", "")) for c in celdas)


def leer_filas(texto: str) -> list[dict]:
    """Devuelve las filas de la tabla cuyos encabezados son los cinco campos."""
    lineas = [ln for ln in texto.splitlines() if ln.strip().startswith("|")]
    i = 0
    while i < len(lineas):
        cabeza = [c.casefold() for c in _celdas(lineas[i])]
        if cabeza == list(COLUMNAS) and i + 1 < len(lineas) and _es_separador(_celdas(lineas[i + 1])):
            filas = []
            for ln in lineas[i + 2:]:
                celdas = _celdas(ln)
                if len(celdas) != len(COLUMNAS):
                    break
                if _es_separador(celdas):
                    break
                herramienta, lab_fam, roles, condiciones, estado = celdas
                if "·" in lab_fam:
                    laboratorio, familia = [p.strip() for p in lab_fam.split("·", 1)]
                else:
                    laboratorio, familia = lab_fam.strip(), ""
                filas.append({
                    "herramienta": herramienta.strip(),
                    "laboratorio": laboratorio,
                    "familia": familia,
                    "roles": [r.strip() for r in roles.split(";") if r.strip()],
                    "condiciones": condiciones.strip(),
                    "estado": estado.strip(),
                })
            if not filas:
                raise RegistroError("la tabla del registro no tiene filas")
            return filas
        i += 1
    raise RegistroError("el archivo no trae la tabla de herramienta, laboratorio y familia, roles, condiciones y estado")


def leer_ruta(ruta: Path) -> list[dict]:
    path = Path(ruta)
    if not path.is_file():
        raise RegistroError("el registro no está en la ruta indicada")
    try:
        texto = path.read_text(encoding="utf-8")
    except OSError as e:
        raise RegistroError("el registro no se puede leer") from e
    return leer_filas(texto)


def _norm(valor) -> str:
    return str(valor or "").strip().casefold()


def _laboratorios_ocupados(ocupados: dict) -> list[str] | None:
    """El Autor ocupa siempre un laboratorio. Un Tester ausente no ocupa ninguno."""
    if not isinstance(ocupados, dict):
        return None
    autor = str(ocupados.get("autor") or "").strip()
    revisores = ocupados.get("revisores")
    if not autor or not isinstance(revisores, list):
        return None
    labs = [autor]
    tester = str(ocupados.get("tester") or "").strip()
    if tester:
        labs.append(tester)
    for revisor in revisores:
        nombre = str(revisor or "").strip()
        if not nombre:
            return None
        labs.append(nombre)
    return labs


def _fila_para(filas: list[dict], herramienta: str, rol: str) -> tuple[dict | None, str | None]:
    coinciden = [f for f in filas if _norm(f["herramienta"]) == _norm(herramienta)]
    if not coinciden:
        return None, "HERRAMIENTA_SIN_FILA"
    admiten_rol = [f for f in coinciden if _norm(rol) in {_norm(r) for r in f["roles"]}]
    if not admiten_rol:
        return None, "ROL_NO_ADMITIDO"
    vigentes = [f for f in admiten_rol if _norm(f["estado"]) == ESTADO_QUE_ADMITE]
    if not vigentes:
        return None, "ESTADO_NO_ADMITIDO"
    return vigentes[0], None


def evaluar(ruta: Path, candidato: dict, ocupados: dict, instruccion: dict, *, auditar_comandos: bool) -> dict:
    """Aplica las condiciones de la fila. No busca el PR: los laboratorios los trae el llamador."""
    candidato = candidato or {}
    instruccion = instruccion or {}
    try:
        filas = leer_ruta(ruta)
    except RegistroError:
        return {"mode": "AUTOCONTROL", "admitido": False, "codigos": ["REGISTRO_ILEGIBLE"], "fila": None}
    fila, codigo = _fila_para(filas, candidato.get("herramienta"), candidato.get("rol"))
    if codigo:
        return {"mode": "AUTOCONTROL", "admitido": False, "codigos": [codigo], "fila": None}
    codigos: list[str] = []
    if _norm(candidato.get("familia")) != _norm(fila["familia"]):
        codigos.append("FAMILIA_DISTINTA")
    if _norm(candidato.get("laboratorio")) != _norm(fila["laboratorio"]):
        codigos.append("LABORATORIO_FILA")
    ocupados_labs = _laboratorios_ocupados(ocupados)
    if ocupados_labs is None:
        codigos.append("LABORATORIO_NO_COMPROBADO")
    elif _norm(fila["laboratorio"]) in {_norm(lab) for lab in ocupados_labs}:
        codigos.append("LABORATORIO_OCUPADO")
    modelo = str(candidato.get("modelo") or "")
    if not modelo.strip() or _MENOR.search(modelo):
        codigos.append("MODELO_VARIANTE_MENOR")
    requerida = str(instruccion.get("plataforma_requerida") or "").strip()
    if requerida and _norm(candidato.get("plataforma")) != _norm(requerida):
        codigos.append("PLATAFORMA_DISTINTA")
    limites = instruccion.get("limites")
    if limites not in (None, "", [], {}):
        if candidato.get("respeta_limites") is not True:
            codigos.append("LIMITES_INSTRUCCION")
    if auditar_comandos:
        permitidos = instruccion.get("comandos")
        observados = candidato.get("comandos")
        if not isinstance(permitidos, list) or not isinstance(observados, list):
            codigos.append("AUDITORIA_AUSENTE")
        else:
            permitidos_norm = {_norm(c) for c in permitidos}
            if any(_norm(c) not in permitidos_norm for c in observados):
                codigos.append("COMANDO_FUERA_DE_LISTA")
    codigos = sorted(set(codigos))
    return {
        "mode": "INDEPENDIENTE" if not codigos else "AUTOCONTROL",
        "admitido": not codigos,
        "codigos": codigos,
        "fila": {"herramienta": fila["herramienta"], "laboratorio": fila["laboratorio"],
                 "familia": fila["familia"], "estado": fila["estado"]},
    }
