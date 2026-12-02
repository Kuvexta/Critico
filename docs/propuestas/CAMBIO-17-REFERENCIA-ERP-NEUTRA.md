# CAMBIO-17 — Referencia neutra al ERP de terceros en la configuración congelada (02-dic-2026)

**ID:** CAMBIO-17 · **Fecha:** 2026-12-02 · **Autor:** Kuvexta · **Estado:** propuesta en el PR #5, pendiente de autorización de Dirección y fusión. No se fusiona ni se taggea por este PR.
**Clasificación:** producto (congelado) — CAMBIO con freeze.

## Motivo

La configuración congelada `04_critic.config.yaml` conservaba el nombre comercial de
la plataforma ERP de terceros en la descripción de `E-3`. El repositorio pasa a
capa comunitaria y ese nombre no debe aparecer en la configuración publicada.
El cambio es **solo de denominación**: no altera perfiles, dimensiones, reglas,
esquemas ni comportamiento.

## Alcance

- `04_critic.config.yaml`: en `integration.bz109_stack_mapping.E-3.description`,
  se sustituye el nombre comercial por el identificador neutro
  **`plataforma_terceros`**:
  `E-3 — ERP S07 (plataforma_terceros: registro + operador con adaptadores)`.
- `config_hash`: se recalcula con la convención de `CONTRIBUTING.md` (SHA-256 del
  fichero excluyendo la línea del propio campo).
- `MANIFEST.json`: se regenera con `scripts/build_manifest.py --write`.
- `docs/HASHES.md`: filas de `04_critic.config.yaml`, `CHANGELOG.md` y esta ficha.
- `CHANGELOG.md`: entrada de la corrección.
- Las 13 variantes se verifican con `scripts/package_cli_ide_skills.py --check`;
  no contienen la configuración y no requieren cambios de contenido.

**No toca:** `03_rubric.yaml`, `05_schema/`, `evals/validators.py`,
`critic_version`, `VERSION`, tags, `skills/critico/**`, `tools/**`, `ci/` ni
`.github/workflows`.

## Impacto

- **Comportamiento:** ninguno. `description` es texto informativo; no se lee
  para perfiles, validación ni triage.
- **Congelado:** cambia `config_hash`; por eso se regeneran freeze, manifiesto y
  registro de hashes. `critic_version` sigue en **3.6.0**.
- **Trazabilidad:** la ficha conserva el motivo y el alcance; el nombre retirado
  no se reproduce aquí para no reintroducirlo en el árbol.

## Validación

- `PYTHONDONTWRITEBYTECODE=1 python3 -B scripts/verify_freeze.py`
- `PYTHONDONTWRITEBYTECODE=1 python3 -B scripts/verificar_release.py`
- `PYTHONDONTWRITEBYTECODE=1 python3 -B scripts/build_manifest.py --check`
- `PYTHONDONTWRITEBYTECODE=1 python3 -B scripts/package_cli_ide_skills.py --check`
- `PYTHONDONTWRITEBYTECODE=1 python3 -B probar_todo.py` → 99 aprobadas / 0
  fallidas / 1 no comprobable (100)
- `PYTHONDONTWRITEBYTECODE=1 python3 -B -m pytest tests/ -q` → 213 pasan /
  1 se omite (214)

## Reversión

Revertir el commit de este CAMBIO restaura la descripción anterior y el
`config_hash` previo; no hay migración de datos, tag ni cambio de esquema. La
ficha y la entrada de `CHANGELOG.md` se revierten con el mismo commit.

## Autorización

Pendiente de la frase canónica de Dirección («OK <8hex>») o del literal
registrado en el archivo privado de gobernanza. Este PR no inventa la
autorización ni fusiona.
