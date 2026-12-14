"""Registro configurable del Crítico de respaldo (PD-FAMILIA-RESPALDO-02).

Lee la ruta que trae ``04_critic.config.yaml`` (``registro_respaldo.ruta``).
No copia las filas y no elige una herramienta por su nombre. Si el archivo no
se puede leer, el modo no es INDEPENDIENTE.

``critic.command_registry_audit`` viene encendido. Si está apagado, el
dictamen lo anota y no invalida por comandos.
"""
from __future__ import annotations

import re
import unicodedata
from pathlib import Path

DOCUMENTO = "PD-FAMILIA-RESPALDO-02"
FLAG = "critic.command_registry_audit"
ESTADOS = frozenset({"vigente", "retirada"})
ESTADO_QUE_ADMITE = "vigente"
COLUMNAS = (
    "herramienta",
    "laboratorio y familia",
    "roles admitidos",
    "condiciones",
    "estado",
)
NOTA_APAGADA = "critic.command_registry_audit estaba apagada"


class RegistroError(ValueError):
    """El registro no se puede leer, o una fila trae un estado fuera del vocabulario."""

    def __init__(self, message: str, codigo: str = "REGISTRO_ILEGIBLE") -> None:
        super().__init__(message)
        self.codigo = codigo


def auditoria_activa(config: dict) -> bool:
    raw = (config.get("flags") or {}).get(FLAG) or {}
    return raw.get("enabled") is True


def variantes_menores(config: dict) -> list[str]:
    bloque = config.get("registro_respaldo") or {}
    lista = bloque.get("variantes_menores")
    if not isinstance(lista, list) or not all(isinstance(item, str) and item.strip() for item in lista):
        raise RegistroError("registro_respaldo.variantes_menores no es una lista de nombres")
    return [item.strip() for item in lista]


def ruta_registro(config: dict, raiz: Path | None = None) -> Path:
    bloque = config.get("registro_respaldo") or {}
    ruta = bloque.get("ruta")
    if not isinstance(ruta, str) or not ruta.strip():
        raise RegistroError("la configuración no trae registro_respaldo.ruta")
    path = Path(ruta.strip())
    if raiz is not None:
        path = Path(raiz) / path
    return path


def _celdas(linea: str) -> list[str]:
    cuerpo = linea.strip()
    if cuerpo.startswith("|"):
        cuerpo = cuerpo[1:]
    if cuerpo.endswith("|") and not cuerpo.endswith("\\|"):
        cuerpo = cuerpo[:-1]
    celdas: list[str] = []
    actual: list[str] = []
    i = 0
    while i < len(cuerpo):
        if cuerpo[i] == "\\" and i + 1 < len(cuerpo) and cuerpo[i + 1] == "|":
            actual.append("|")
            i += 2
            continue
        if cuerpo[i] == "|":
            celdas.append("".join(actual).strip())
            actual = []
            i += 1
            continue
        actual.append(cuerpo[i])
        i += 1
    celdas.append("".join(actual).strip())
    return celdas


def _es_separador(celdas: list[str]) -> bool:
    return bool(celdas) and all(re.fullmatch(r":?-{3,}:?", c.replace(" ", "")) for c in celdas)


def _es_encabezado(celdas: list[str]) -> bool:
    return [c.casefold() for c in celdas] == list(COLUMNAS)


def leer_filas(texto: str) -> list[dict]:
    """Primera tabla de cinco campos. Se cierra en la primera línea que no empieza por '|'."""
    lineas = texto.splitlines()
    for i, linea in enumerate(lineas):
        if not linea.strip().startswith("|"):
            continue
        cabeza = _celdas(linea)
        if (not _es_encabezado(cabeza) or i + 1 >= len(lineas)
                or not lineas[i + 1].strip().startswith("|")
                or not _es_separador(_celdas(lineas[i + 1]))):
            continue
        filas = []
        for ln in lineas[i + 2:]:
            if not ln.strip().startswith("|"):
                break
            celdas = _celdas(ln)
            if _es_separador(celdas) or len(celdas) != len(COLUMNAS):
                break
            herramienta, lab_fam, roles, condiciones, estado = celdas
            estado_norm = estado.strip().casefold()
            if estado_norm not in ESTADOS:
                raise RegistroError(
                    f"estado fuera del vocabulario: {estado}",
                    "ESTADO_FUERA_DE_VOCABULARIO",
                )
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


def normalizar_rol(valor) -> str:
    """Mayúsculas, minúsculas, acentos y espacios no distinguen el rol."""
    texto = _norm(valor)
    texto = unicodedata.normalize("NFD", texto)
    texto = "".join(ch for ch in texto if unicodedata.category(ch) != "Mn")
    return re.sub(r"\s+", " ", texto).strip()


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
    pedido = normalizar_rol(rol)
    admiten_rol = [f for f in coinciden if pedido in {normalizar_rol(r) for r in f["roles"]}]
    if not admiten_rol:
        return None, "ROL_NO_ADMITIDO"
    vigentes = [f for f in admiten_rol if _norm(f["estado"]) == ESTADO_QUE_ADMITE]
    if not vigentes:
        return None, "ESTADO_NO_ADMITIDO"
    return vigentes[0], None


def _es_variante_menor(modelo: str, variantes: list[str]) -> bool:
    if not modelo.strip():
        return True
    for nombre in variantes:
        token = re.escape(nombre.casefold())
        if re.search(rf"(?:^|[^a-z0-9]){token}(?:[^a-z0-9]|$)", modelo, re.IGNORECASE):
            return True
    return False


def _cerrar(admitido: bool, codigos: list[str], fila: dict | None, auditar: bool) -> dict:
    resultado = {
        "mode": "INDEPENDIENTE" if admitido else "AUTOCONTROL",
        "admitido": admitido,
        "codigos": sorted(set(codigos)),
        "fila": fila,
        "auditoria_comandos": "revisada" if auditar else "apagada",
    }
    if not auditar:
        resultado["nota"] = NOTA_APAGADA
    return resultado


def evaluar(config: dict, candidato: dict, ocupados: dict, instruccion: dict, *, raiz: Path | None = None) -> dict:
    """Aplica las condiciones de la fila. La ruta sale de la configuración. No busca el PR."""
    config = config or {}
    candidato = candidato or {}
    instruccion = instruccion or {}
    auditar = auditoria_activa(config)
    try:
        variantes = variantes_menores(config)
        filas = leer_ruta(ruta_registro(config, raiz))
    except RegistroError as e:
        return _cerrar(False, [e.codigo], None, auditar)
    fila, codigo = _fila_para(filas, candidato.get("herramienta"), candidato.get("rol"))
    if codigo:
        return _cerrar(False, [codigo], None, auditar)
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
    if _es_variante_menor(str(candidato.get("modelo") or ""), variantes):
        codigos.append("MODELO_VARIANTE_MENOR")
    requerida = str(instruccion.get("plataforma_requerida") or "").strip()
    if requerida and _norm(candidato.get("plataforma")) != _norm(requerida):
        codigos.append("PLATAFORMA_DISTINTA")
    limites = instruccion.get("limites")
    if limites not in (None, "", [], {}):
        if candidato.get("respeta_limites") is not True:
            codigos.append("LIMITES_INSTRUCCION")
    if auditar:
        permitidos = instruccion.get("comandos")
        observados = candidato.get("comandos")
        if not isinstance(permitidos, list) or not isinstance(observados, list):
            codigos.append("AUDITORIA_AUSENTE")
        else:
            permitidos_norm = {_norm(c) for c in permitidos}
            if any(_norm(c) not in permitidos_norm for c in observados):
                codigos.append("COMANDO_FUERA_DE_LISTA")
    return _cerrar(not codigos, codigos, {
        "herramienta": fila["herramienta"], "laboratorio": fila["laboratorio"],
        "familia": fila["familia"], "estado": fila["estado"],
    }, auditar)
