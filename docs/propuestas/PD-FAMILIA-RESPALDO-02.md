# PD-FAMILIA-RESPALDO-02 — Crítico de respaldo agnóstico (13/12/2026)

**Autorización:** «OK Critico», 13/12/2026 17:46 COT.
**Estado:** aplicada en esta rama. `critic_version` sigue en `3.6.0`.
**Registro:** kuvexta-archivo-operativo, `plantillas/reglas/PD_FAMILIA_RESPALDO_02_20261209.md` (merge de archivo#739, `b9b3a2ce`). Este repositorio no copia las filas.

## Qué cambia

- `04_critic.config.yaml`: bloque `registro_respaldo` (documento, repositorio, ruta) y flag `critic.command_registry_audit` con `enabled: false`. `config_hash` recalculado con la convención de CONTRIBUTING. `critic.trajectory_audit` sigue apagado.
- `evals/registro_respaldo.py`: lee la tabla de cinco campos (herramienta, laboratorio y familia, roles, condiciones, estado). El estado `vigente` admite la fila. Aplica el laboratorio distinto del Autor, del Tester y de los demás revisores del mismo PR; rechaza mini y Flash; exige la plataforma que pide la instrucción y los límites que esa instrucción escribe. La auditoría de comandos solo corre si el flag está encendido: un comando fuera de la lista invalida el dictamen. Si el archivo no se lee, el modo es AUTOCONTROL. El módulo no busca el PR.
- Fuentes de la skill y variantes regeneradas con `scripts/package_cli_ide_skills.py --write`. `MANIFEST.json` regenerado con `scripts/build_manifest.py --write`.
- `tests/test_registro_respaldo.py`: registro fixture, no el archivo vivo.

## No toca

`evals/validators.py`, `03_rubric.yaml`, `05_schema/`, `critico_cli.py`, `locales/`, `scripts/verify_freeze.py`, la lista de clientes de `scripts/package_cli_ide_skills.py`, `tests/test_skill_variants.py`, `README.md`, `probar_todo.py`. `plataformas/gemini-cli` permanece como paquete de instalación.

## Validación

`verify_freeze.py`, `verificar_release.py`, `package_cli_ide_skills.py --check`, `build_manifest.py --check`, `pytest tests/test_registro_respaldo.py` y la suite. La línea base del ratchet sube con los tests nuevos.
