"""Las atribuciones vigentes de derechos de la obra propia identifican a KUVEXTA GROUP.

Los materiales de terceros conservan sus avisos en THIRD_PARTY_NOTICES.md y no
se comprueban aquí.
"""
from __future__ import annotations

import re
from pathlib import Path

import pytest

BASE = Path(__file__).resolve().parents[1]
TITULAR = "KUVEXTA GROUP"
PLATAFORMAS = sorted(p.name for p in (BASE / "plataformas").iterdir() if p.is_dir())
RAICES = ["."] + ["plataformas/" + p for p in PLATAFORMAS]

PATRONES = {
    "LICENSE": [
        r"^Copyright \(c\) 2026 (.+?)\. Todos los derechos reservados\.$",
        r"^Copyright \(c\) 2026 (.+?)\. All rights reserved\.$",
        r"es propiedad de ([^\.\n]+?)\.",
        r"is the property of ([^\.\n]+?)\.",
    ],
    "NOTICE": [r"^Copyright 2026 (.+)$"],
    "AUTORIA.md": [r"El copyright de este árbol se atribuye a \*\*(.+?)\*\*"],
}


def comprobar(raiz: Path, cambios: dict | None = None) -> list[str]:
    cambios = cambios or {}

    def leer(nombre: str) -> str:
        if nombre in cambios:
            return cambios[nombre]
        return (raiz / nombre).read_text(encoding="utf-8")

    reglas = dict(PATRONES)
    if raiz == BASE:
        reglas["docs/en/AUTHORSHIP.md"] = [
            r"Copyright in this tree is attributed to \*\*(.+?)\*\*"
        ]
        reglas["CONTRIBUTING.md"] = [
            r"Este árbol es propiedad de (.+?) bajo"
        ]
        reglas["pyproject.toml"] = [
            r'^authors = \[\{name = "(.+?)"\}\]$'
        ]
    errores = []
    for nombre, patrones in reglas.items():
        texto = leer(nombre)
        for patron in patrones:
            encontrados = re.findall(patron, texto, flags=re.MULTILINE)
            if encontrados != [TITULAR]:
                errores.append(f"{nombre}: {patron}: {encontrados!r}")
    return errores


def test_titular_cubre_raiz_y_trece_variantes():
    assert len(PLATAFORMAS) == 13
    assert "universal" in PLATAFORMAS


@pytest.mark.parametrize("directorio", RAICES)
def test_titular_concordante(directorio):
    assert comprobar(BASE / directorio) == []


@pytest.mark.parametrize("nombre", [
    "LICENSE", "NOTICE", "AUTORIA.md", "docs/en/AUTHORSHIP.md",
    "CONTRIBUTING.md", "pyproject.toml",
])
def test_titular_detecta_atribucion_alternativa(nombre):
    texto = (BASE / nombre).read_text(encoding="utf-8")
    alterado = texto.replace(TITULAR, "Titular Alternativo")
    assert alterado != texto
    assert any(e.startswith(nombre + ":") for e in comprobar(BASE, {nombre: alterado}))


def test_titular_sin_nombre_colectivo_anterior():
    patron = re.compile(r"(?:the\s+)?kuvexta[\s_-]*authors|autores\s+de\s+kuvexta", re.IGNORECASE)
    restos = []
    for directorio in RAICES:
        for nombre in ("LICENSE", "NOTICE", "AUTORIA.md", "AUTHORS"):
            ruta = BASE / directorio / nombre
            if patron.search(ruta.read_text(encoding="utf-8")):
                restos.append(str(ruta.relative_to(BASE)))
    for nombre in ("docs/en/AUTHORSHIP.md", "pyproject.toml"):
        if patron.search((BASE / nombre).read_text(encoding="utf-8")):
            restos.append(nombre)
    assert restos == []
