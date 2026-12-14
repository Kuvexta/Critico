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
| herramienta-b | Laboratorio B · familia 2 | Crítico (revisor de otra familia) | limites de la fila | vigente |
| herramienta-c | Laboratorio C · familia 3 | Crítico (revisor de otra familia) | limites de la fila | retirada |
"""

ROL = "Crítico (revisor de otra familia)"


def _escribir(tmp_path: Path) -> Path:
    ruta = tmp_path / "registro.md"
    ruta.write_text(REGISTRO, encoding="utf-8")
    return ruta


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


def test_config_trae_puntero_y_bandera_apagada():
    cfg = yaml.safe_load((BASE / "04_critic.config.yaml").read_text(encoding="utf-8"))
    puntero = cfg["registro_respaldo"]
    assert puntero["documento"] == rr.DOCUMENTO
    assert puntero["repositorio"] == "kuvexta-archivo-operativo"
    assert puntero["ruta"] == rr.RUTA_EN_ARCHIVO
    assert "filas" not in puntero
    assert rr.auditoria_activa(cfg) is False
    assert cfg["flags"]["critic.trajectory_audit"]["enabled"] is False


def test_misma_laboratorio_que_autor_tester_u_otro_revisor(tmp_path):
    ruta = _escribir(tmp_path)
    for campo, valor in (
        ("autor", "Laboratorio B"),
        ("tester", "Laboratorio B"),
        ("revisores", ["Laboratorio B"]),
    ):
        out = rr.evaluar(ruta, _candidato(), _ocupados(**{campo: valor}), _instruccion(), auditar_comandos=False)
        assert out["admitido"] is False
        assert out["codigos"] == ["LABORATORIO_OCUPADO"]
        assert out["mode"] == "AUTOCONTROL"


def test_mini_y_flash_no_pasan(tmp_path):
    ruta = _escribir(tmp_path)
    for modelo in ("mini", "Flash", "gemini-flash", "gpt-4o-mini"):
        out = rr.evaluar(ruta, _candidato(modelo=modelo), _ocupados(), _instruccion(), auditar_comandos=False)
        assert "MODELO_VARIANTE_MENOR" in out["codigos"]
        assert out["mode"] == "AUTOCONTROL"


def test_plataforma_distinta(tmp_path):
    ruta = _escribir(tmp_path)
    out = rr.evaluar(ruta, _candidato(plataforma="otra"), _ocupados(), _instruccion(), auditar_comandos=False)
    assert out["codigos"] == ["PLATAFORMA_DISTINTA"]


def test_comando_fuera_de_lista_solo_con_la_bandera(tmp_path):
    ruta = _escribir(tmp_path)
    candidato = _candidato(comandos=["git status", "git push"])
    apagada = rr.evaluar(ruta, candidato, _ocupados(), _instruccion(), auditar_comandos=False)
    assert apagada["admitido"] is True
    assert apagada["mode"] == "INDEPENDIENTE"
    assert "COMANDO_FUERA_DE_LISTA" not in apagada["codigos"]
    encendida = rr.evaluar(ruta, candidato, _ocupados(), _instruccion(), auditar_comandos=True)
    assert encendida["codigos"] == ["COMANDO_FUERA_DE_LISTA"]
    assert encendida["mode"] == "AUTOCONTROL"


def test_herramienta_distinta_pasa_si_la_fila_esta_vigente(tmp_path):
    ruta = _escribir(tmp_path)
    out = rr.evaluar(ruta, _candidato(), _ocupados(), _instruccion(), auditar_comandos=True)
    assert out["admitido"] is True
    assert out["fila"]["herramienta"] == "herramienta-b"
    assert out["mode"] == "INDEPENDIENTE"


def test_fila_retirada_no_se_elige(tmp_path):
    ruta = _escribir(tmp_path)
    candidato = _candidato(herramienta="herramienta-c", laboratorio="Laboratorio C", familia="familia 3")
    out = rr.evaluar(ruta, candidato, _ocupados(tester="Laboratorio Z"), _instruccion(), auditar_comandos=False)
    assert out["codigos"] == ["ESTADO_NO_ADMITIDO"]


def test_registro_ilegible(tmp_path):
    out = rr.evaluar(tmp_path / "no-esta.md", _candidato(), _ocupados(), _instruccion(), auditar_comandos=False)
    assert out["codigos"] == ["REGISTRO_ILEGIBLE"]
    assert out["mode"] == "AUTOCONTROL"


def test_sin_tester_ese_laboratorio_no_esta_ocupado(tmp_path):
    ruta = _escribir(tmp_path)
    for ocupados in (
        {"autor": "Laboratorio A", "revisores": []},
        {"autor": "Laboratorio A", "tester": "", "revisores": ["Laboratorio D"]},
    ):
        out = rr.evaluar(ruta, _candidato(), ocupados, _instruccion(), auditar_comandos=False)
        assert out["admitido"] is True, ocupados
        assert out["mode"] == "INDEPENDIENTE"
    sin_autor = rr.evaluar(ruta, _candidato(), {"tester": "Laboratorio C", "revisores": []}, _instruccion(), auditar_comandos=False)
    assert sin_autor["codigos"] == ["LABORATORIO_NO_COMPROBADO"]


def test_limites_de_la_instruccion(tmp_path):
    ruta = _escribir(tmp_path)
    out = rr.evaluar(ruta, _candidato(respeta_limites=False), _ocupados(), _instruccion(), auditar_comandos=False)
    assert out["codigos"] == ["LIMITES_INSTRUCCION"]
