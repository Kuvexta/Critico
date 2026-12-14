"""PD-FAMILIA-RESPALDO-02 · el validador lee un registro y no nombra una herramienta."""
from __future__ import annotations

import sys
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE))
from evals import registro_respaldo as rr  # noqa: E402

REGISTRO = """\
# fixture

| Otra tabla | Que no es | El registro |
|---|---|---|
| x | y | z |

| Herramienta | Laboratorio y familia | Roles admitidos | Condiciones | Estado |
|---|---|---|---|---|
| herramienta-a | Laboratorio A · familia 1 | Crítico (revisor de otra familia); Tester con Docker | limites de la fila | vigente |
| herramienta-b | Laboratorio B · familia 2 | Crítico (revisor de otra familia) | limite \\| extra | vigente |
| herramienta-c | Laboratorio C · familia 3 | Crítico (revisor de otra familia) | limites de la fila | retirada |

| Herramienta | Laboratorio y familia | Roles admitidos | Condiciones | Estado |
|---|---|---|---|---|
| fantasma | Laboratorio Z · familia 9 | Crítico (revisor de otra familia) | no entra | vigente |
"""

ROL = "Crítico (revisor de otra familia)"


def _escribir(tmp_path: Path, texto: str = REGISTRO) -> Path:
    ruta = tmp_path / "registro.md"
    ruta.write_text(texto, encoding="utf-8")
    return ruta


def _config(ruta: Path, *, auditar: bool = True, variantes: list[str] | None = None) -> dict:
    return {
        "registro_respaldo": {
            "documento": rr.DOCUMENTO,
            "ruta": ruta.name,
            "variantes_menores": ["mini", "flash", "lite"] if variantes is None else variantes,
        },
        "flags": {rr.FLAG: {"enabled": auditar}},
    }


def _candidato(**extra) -> dict:
    base = {
        "herramienta": "herramienta-b",
        "laboratorio": "Laboratorio B",
        "familia": "familia 2",
        "rol": ROL,
        "modelo": "high",
        "plataforma": "docker",
        "respeta_limites": True,
        "comandos": ["git status"],
    }
    base.update(extra)
    return base


def _ocupados(**extra) -> dict:
    base = {"autor": "Laboratorio A", "tester": "Laboratorio C", "revisores": ["Laboratorio D"]}
    base.update(extra)
    return base


def _instruccion(**extra) -> dict:
    base = {
        "plataforma_requerida": "docker",
        "limites": ["sin worktree"],
        "comandos": ["git status", "git diff"],
    }
    base.update(extra)
    return base


def _eval(tmp_path: Path, candidato=None, ocupados=None, instruccion=None, *, auditar: bool = True,
          variantes: list[str] | None = None, texto: str = REGISTRO) -> dict:
    ruta = _escribir(tmp_path, texto)
    return rr.evaluar(_config(ruta, auditar=auditar, variantes=variantes),
                      _candidato() if candidato is None else candidato,
                      _ocupados() if ocupados is None else ocupados,
                      _instruccion() if instruccion is None else instruccion,
                      raiz=tmp_path)


def test_config_trae_la_ruta_y_la_bandera_encendida():
    cfg = yaml.safe_load((BASE / "04_critic.config.yaml").read_text(encoding="utf-8"))
    puntero = cfg["registro_respaldo"]
    assert puntero["documento"] == rr.DOCUMENTO
    assert puntero["variantes_menores"] == ["mini", "flash", "lite"]
    assert "filas" not in puntero
    assert not hasattr(rr, "RUTA_EN_ARCHIVO")
    assert rr.ruta_registro(cfg) == Path(puntero["ruta"])
    assert rr.auditoria_activa(cfg) is True
    assert cfg["flags"]["critic.trajectory_audit"]["enabled"] is False


def test_misma_laboratorio_que_autor_tester_u_otro_revisor(tmp_path):
    for campo, valor in (
        ("autor", "Laboratorio B"),
        ("tester", "Laboratorio B"),
        ("revisores", ["Laboratorio B"]),
    ):
        out = _eval(tmp_path, ocupados=_ocupados(**{campo: valor}))
        assert out["codigos"] == ["LABORATORIO_OCUPADO"]
        assert out["mode"] == "AUTOCONTROL"


def test_mini_flash_y_lite_no_pasan(tmp_path):
    for modelo in ("mini", "Flash", "Lite", "gemini-flash", "gpt-4o-mini", "modelo-lite"):
        out = _eval(tmp_path, candidato=_candidato(modelo=modelo))
        assert "MODELO_VARIANTE_MENOR" in out["codigos"]
    otra_lista = _eval(tmp_path, candidato=_candidato(modelo="nano"), variantes=["nano"])
    assert "MODELO_VARIANTE_MENOR" in otra_lista["codigos"]
    lite_fuera_de_lista = _eval(tmp_path, candidato=_candidato(modelo="lite"), variantes=["nano"])
    assert "MODELO_VARIANTE_MENOR" not in lite_fuera_de_lista["codigos"]


def test_plataforma_distinta(tmp_path):
    out = _eval(tmp_path, candidato=_candidato(plataforma="otra"))
    assert out["codigos"] == ["PLATAFORMA_DISTINTA"]


def test_comando_fuera_de_lista_y_nota_si_esta_apagada(tmp_path):
    candidato = _candidato(comandos=["git status", "git push"])
    apagada = _eval(tmp_path, candidato=candidato, auditar=False)
    assert apagada["admitido"] is True
    assert apagada["auditoria_comandos"] == "apagada"
    assert apagada["nota"] == rr.NOTA_APAGADA
    assert "COMANDO_FUERA_DE_LISTA" not in apagada["codigos"]
    encendida = _eval(tmp_path, candidato=candidato, auditar=True)
    assert encendida["codigos"] == ["COMANDO_FUERA_DE_LISTA"]
    assert encendida["auditoria_comandos"] == "revisada"
    assert "nota" not in encendida


def test_herramienta_distinta_pasa_si_la_fila_esta_vigente(tmp_path):
    out = _eval(tmp_path)
    assert out["admitido"] is True
    assert out["fila"]["herramienta"] == "herramienta-b"
    assert out["mode"] == "INDEPENDIENTE"


def test_fila_retirada_no_se_elige(tmp_path):
    candidato = _candidato(herramienta="herramienta-c", laboratorio="Laboratorio C", familia="familia 3")
    out = _eval(tmp_path, candidato=candidato, ocupados=_ocupados(tester="Laboratorio Z"))
    assert out["codigos"] == ["ESTADO_NO_ADMITIDO"]


def test_registro_ilegible(tmp_path):
    cfg = _config(tmp_path / "no-esta.md")
    out = rr.evaluar(cfg, _candidato(), _ocupados(), _instruccion(), raiz=tmp_path)
    assert out["codigos"] == ["REGISTRO_ILEGIBLE"]
    assert out["mode"] == "AUTOCONTROL"


def test_sin_tester_ese_laboratorio_no_esta_ocupado(tmp_path):
    for ocupados in (
        {"autor": "Laboratorio A", "revisores": []},
        {"autor": "Laboratorio A", "tester": "", "revisores": ["Laboratorio D"]},
    ):
        out = _eval(tmp_path, ocupados=ocupados)
        assert out["admitido"] is True, ocupados
    sin_autor = _eval(tmp_path, ocupados={"tester": "Laboratorio C", "revisores": []})
    assert sin_autor["codigos"] == ["LABORATORIO_NO_COMPROBADO"]


def test_limites_de_la_instruccion(tmp_path):
    out = _eval(tmp_path, candidato=_candidato(respeta_limites=False))
    assert out["codigos"] == ["LIMITES_INSTRUCCION"]


def test_herramienta_sin_fila(tmp_path):
    out = _eval(tmp_path, candidato=_candidato(herramienta="nadie"))
    assert out["codigos"] == ["HERRAMIENTA_SIN_FILA"]


def test_rol_no_admitido(tmp_path):
    out = _eval(tmp_path, candidato=_candidato(rol="Critico"))
    assert out["codigos"] == ["ROL_NO_ADMITIDO"]


def test_rol_normalizado_ignora_mayusculas_acentos_y_espacios(tmp_path):
    for rol in ("critico (revisor de otra familia)", "CRÍTICO  (revisor de otra familia)"):
        out = _eval(tmp_path, candidato=_candidato(rol=rol))
        assert out["admitido"] is True, rol


def test_familia_distinta(tmp_path):
    out = _eval(tmp_path, candidato=_candidato(familia="familia 9"))
    assert out["codigos"] == ["FAMILIA_DISTINTA"]


def test_laboratorio_distinto_del_de_la_fila(tmp_path):
    out = _eval(tmp_path, candidato=_candidato(laboratorio="Laboratorio Z"))
    assert out["codigos"] == ["LABORATORIO_FILA"]


def test_auditoria_ausente(tmp_path):
    out = _eval(tmp_path, candidato=_candidato(comandos=None), auditar=True)
    assert out["codigos"] == ["AUDITORIA_AUSENTE"]


def test_segunda_tabla_no_entra_y_la_barra_escapada_no_parte_la_fila(tmp_path):
    out = _eval(tmp_path, candidato=_candidato(herramienta="fantasma", laboratorio="Laboratorio Z", familia="familia 9"))
    assert out["codigos"] == ["HERRAMIENTA_SIN_FILA"]
    filas = rr.leer_filas(REGISTRO)
    assert [f["herramienta"] for f in filas] == ["herramienta-a", "herramienta-b", "herramienta-c"]
    assert filas[1]["condiciones"] == "limite | extra"


def test_segunda_tabla_de_cinco_columnas_con_encabezado_distinto(tmp_path):
    texto = """\
| Herramienta | Laboratorio y familia | Roles admitidos | Condiciones | Estado |
|---|---|---|---|---|
| herramienta-b | Laboratorio B · familia 2 | Crítico (revisor de otra familia) | ok | vigente |

texto entre tablas

| Alfa | Beta | Gamma | Delta | Epsilon |
|---|---|---|---|---|
| fantasma | Laboratorio Z · familia 9 | Crítico (revisor de otra familia) | no entra | vigente |
"""
    filas = rr.leer_filas(texto)
    assert [f["herramienta"] for f in filas] == ["herramienta-b"]
    out = _eval(tmp_path, texto=texto)
    assert out["admitido"] is True
    assert out["fila"]["herramienta"] == "herramienta-b"


def test_estado_fuera_del_vocabulario(tmp_path):
    texto = REGISTRO.replace("| retirada |", "| raro |", 1)
    out = _eval(tmp_path, texto=texto)
    assert out["codigos"] == ["ESTADO_FUERA_DE_VOCABULARIO"]
