# Crítico — metodología congelada de análisis, GATE B y gobernanza

**¿Qué es?** El Crítico convierte una propuesta, decisión o documento en un
expediente auditable (GATE B): **triage** con dimensiones activas, **objeciones
falsables** (cada una con su steelman —la versión más fuerte de lo que ataca—,
supuestos contrastados, contrafactual, condición de falsación, severidad y
confianza), **veredicto** (PASA / PASA_CON_CONDICIONES / NO_PASA) y
**seguimiento de outcomes** con métricas (surprise_rate, calibración). Principio
rector: **nada se simula y nada se declara demostrado sin evidencia
verificable** (diseñado ≠ demostrado).

- **Release del repositorio: `01.01.00`** (publicado: tag `v01.01.00` → `a22682f`, autorizado por Dirección el 06/11 en #3, comentario 6702373518)
- **Metodología congelada: `v3.6.0`** (rúbrica de 108 dimensiones, 8 esquemas y config — verificada por `verify_freeze`)

> **Mapeo de versiones (C2).** Son dos ejes separados: `VERSION` es el
> **release del producto** (repo, CLI, skill, variantes, herramientas) y
> `04_critic.config.yaml → critic_version` es la **metodología congelada**
> (rúbrica, esquemas, config). Un cambio de skill o de herramientas sube
> `VERSION` sin tocar `critic_version`; cambiar `critic_version` exige un
> CAMBIO con freeze y literal de Dirección (`CONTRIBUTING.md`).

| `VERSION` | `critic_version` | tag | commit | `config_hash` declarado | ¿coincide con la convención de CONTRIBUTING? |
|---|---|---|---|---|---|
| `01.00.00` | `3.4.0` | `v01.00.00` | `7b19323` | `8cb8a84f…` | no (calculado `fe7f393f…`) — histórico, el tag no se modifica |
| `01.00.01` | `3.4.0` | `v01.00.01` | `39ec03f` | `8cb8a84f…` | no (calculado `fe7f393f…`) — histórico, el tag no se modifica |
| `01.00.01` (sin bump) | `3.6.0` | `v3.6.0` | `d23241c` | `b9532948…` | no (calculado `9aabf3a9…`) — corregido en PR-0 |
| `01.01.00` | `3.6.0` | — (pendiente del literal) | este release | `9aabf3a9…` | sí — `verify_freeze` lo comprueba desde PR-0 |

El release `01.00.00` quedó cortado el 2026-10-29 junto al **Banco Universal de
Pruebas (BUP)** (https://github.com/Kuvexta/BUP). **Rollback de `01.01.00`:**
volver a `d23241c` / tag `v3.6.0` (misma metodología `3.6.0`); el detalle está
en `CHANGELOG.md`.

## Requisitos

- Python **≥ 3.10**
- `pip install -r requirements.txt` (`pyyaml>=6.0`, `jsonschema>=4.20`)

## Instalación

```bash
git clone https://github.com/Kuvexta/Critico.git
cd Critico
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python3 critico_cli.py --help
```

El paquete de PyPI está preparado en `pyproject.toml` (nombre `critico`,
versión `1.1.0`), pero **no se ha publicado**. Para instalar el CLI como
paquete local:

```bash
pip install .
critico --help
```

Para usar la skill de revisión (OpenCode), copia `skills/critico/` a
`~/.config/opencode/skills/critico/` (Linux/macOS) o a
`%USERPROFILE%\.config\opencode\skills\critico` (Windows). Para otro cliente,
instala **una sola** variante de `plataformas/` en la ruta que indica su
README. Los comandos slash se copian de `commands/` a
`~/.config/opencode/command/`.

## Estructura

| Carpeta / archivo | Contenido |
|---|---|
| `critico_cli.py` · `critic_i18n.py` · `probar_todo.py` · `run_tests.py` | CLI, i18n y batería (regresión compartida) |
| `03_rubric.yaml` · `04_critic.config.yaml` | Rúbrica de 108 dimensiones y configuración congelada |
| `05_schema/` · `templates/` · `prompts/` · `locales/` | Esquemas, plantillas, prompts e idiomas (es/en) |
| `skills/critico/` | Skill de **solo lectura** para asistentes (invocación manual) |
| `commands/` | Comandos slash para OpenCode (`/ojocritico` y 13 alias) |
| `evals/` · `scripts/` · `09_golden_set/` · `06_migration/` | Validadores, métricas, herramientas, golden set y migración |
| `01_Manual_…` · `02_FROZEN_v3.4.md` · `13_Diseno_…` | Manual, referencia congelada y diseño universal |
| `docs/HASHES.md` | Registro central de hashes de documentos |

> Los **registros de gobernanza** (propuestas, actas, entregas) no están en este
> repositorio público: se conservan en un archivo privado fuera de él; las rutas
> `registros/…` citadas en el CHANGELOG apuntan a ese archivo.

## Uso — GATE B en 6 pasos

```bash
# 1 · Triage: generar el borrador y completarlo con tus dimensiones activas
python3 critico_cli.py triage --artefacto MI-DOC --perfil tech --sub tech.design

# 2 · Objeciones (2–4 propias) y veredicto
python3 critico_cli.py plantilla --tipo objecion
python3 critico_cli.py plantilla --tipo verdict

# 3 · Validación de cada pieza (corrige hasta exit 0)
python3 critico_cli.py validar --triage triage.yaml
python3 critico_cli.py validar --objecion obj1.yaml   # una por cada objeción
python3 critico_cli.py validar --verdict verdict.yaml

# 4 · Coherencia cruzada con el artefacto real (crea antes la bitácora vacía)
python3 critico_cli.py verificar --triage triage.yaml --verdict verdict.yaml \
        --artefacto <archivo-revisado> --bitacora bitacora.jsonl

# 5 · Outcome (seguimiento de objeciones) y métricas
python3 scripts/outcome_runner.py init --verdict verdict.yaml --objeciones obj1.yaml obj2.yaml
python3 scripts/outcome_runner.py metricas --bitacora bitacora.jsonl
```

**Otros comandos del CLI** (`python3 critico_cli.py --help`): `validar
--outcome`, `plantilla --tipo triage|objecion|verdict|outcome|…`, `perfiles`
(lista macro-perfiles y sub-perfiles con su guía de dimensiones) y `hash`
(SHA-256 de un archivo para evidencias).

## Estado de las pruebas

Resultado de la última ejecución local (2026-12-02, Linux, Python 3.12.3),
antes de la preparación comunitaria. No se extrapola a otros entornos:

| Comprobación | Resultado |
|---|---|
| Batería `probar_todo.py` | **99 aprobadas, 0 fallidas, 1 no comprobable** (100) |
| Suite `pytest tests/` | **213 pasan, 1 se omite** (214 recogidas) |
| `scripts/verify_freeze.py` | Freeze OK: v3.6.0 |
| `scripts/verificar_release.py` | OK: versión 01.01.00 consistente |
| `scripts/package_cli_ide_skills.py --check` | OK: 13 variantes, 250 archivos |
| `scripts/build_manifest.py --check` | OK: 145 archivos |
| `python3 -m pip wheel . --no-deps --no-build-isolation` | OK: wheel `critico-1.1.0` |
| CLI instalado desde el wheel (`triage` + `validar --borrador`) | OK |
| gitleaks sobre todo el historial | 0 hallazgos |

La prueba no comprobable de la batería es «sin permiso de lectura: denegación no
efectiva en este entorno». La prueba omitida de `pytest` es
`tests/test_agents_pointer.py` (el canon privado no está definido en esta
copia). `docs/SUITE_BASELINE` fija el umbral en 214.

**Nunca se ejecutaron** (y no se declaran como probadas): la instalación y el
descubrimiento reales en los 12 clientes de `plataformas/`; el comportamiento
del modelo dentro de cada cliente; la matriz Windows/macOS del producto; una
campaña real de BUP contra el ERP; la **publicación en PyPI** (el paquete se
construye, no se sube); y cualquier certificación independiente. El
CI de GitHub Actions ejecuta la batería, el freeze, la guarda, el generador, el
manifiesto, gitleaks y el escaneo público en Ubuntu; el resultado del CI no se
sustituye por esta tabla.

## Dimensiones y perfiles

- **108 dimensiones** en la rúbrica congelada (`03_rubric.yaml`); el triage
  activa un subconjunto (máx. 40) elegido por el revisor.
- **Macro-perfiles** (6 congelados: `tech`, `ops`, `legal`, `business`, `personal`, `health`) con **sub-perfiles**
  (`tech.design`, `tech.migration`, …): `triage --sub <sub>` imprime su guía
  **no vinculante** de dimensiones; `perfiles` lista todos.

## Reglas (gobernanza)

- Rúbrica, esquemas y config **congelados en v3.6.0**: cualquier cambio exige
  propuesta numerada con protocolo y la frase canónica de autorización
  **«OK <8hex>»** (o mandato global de Dirección registrado), más la
  actualización del freeze.
- Los registros no se editan: una corrección es una **adenda** que referencia
  el original por hash.
- Los borrados los ejecuta el **responsable designado por Dirección** (encargado de la dirección o responsable del proceso), por ítem, con hash y acta.
- Batería actual del repo: **99/100** (1 no comprobable) · suite de **214
  pruebas** (213 pasan, 1 se omite) con ratchet en CI
  (`docs/SUITE_BASELINE`). El detalle está en «Estado de las pruebas».

## Límites honestos

- Herramienta de análisis **defensivo**; no sustituye la decisión humana: las
  autorizaciones y decisiones son siempre del usuario. La guía de uso está en
  [`USO_RESPONSABLE.md`](USO_RESPONSABLE.md).
- Una revisión textual con la skill **no certifica** cumplimiento de esquemas;
  eso exige correr el CLI sobre el artefacto real.
- **Sin certificación independiente declarada**: lo que no se demuestra, se
  declara como pendiente.
- La tabla de pruebas de este README describe una ejecución local; no acredita
  los clientes, sistemas operativos ni campañas que allí se declaran como no
  ejecutados.

## Nota sobre scripts históricos

`scripts/{autopopulate_v1_angle,empaquetar_cierre,empaquetar_licencias,package_bilingual,package_cli_ide_skills}.py`
son de **entregas históricas**: tres corresponden a paquetes ya consumidos y
dos (`empaquetar_cierre`, `empaquetar_licencias`) referencian archivos del
archivo privado retirados del repo público (inventario en Kuvexta/Ecosistema).

## Comunidad (repositorio público)

- **Etapa: definitivo (`01`)** — release 01.00.00 CORTADO (2026-10-29); lo no demostrado se sigue
  declarando como pendiente.
- **Autor:** Kuvexta ([`AUTHORS`](AUTHORS)); copyright de The Kuvexta Authors ([`NOTICE`](NOTICE)).
- **Licencia:** código **Apache-2.0** ([`LICENSE`](LICENSE), con
  [`NOTICE`](NOTICE)) · documentación **CC BY 4.0**
  ([`LICENSE-docs`](LICENSE-docs)). Las versiones ya publicadas (hasta
  `01.01.00`) conservan MIT y CC BY-SA 4.0; el cambio no es retroactivo. Guía
  de uso: [`USO_RESPONSABLE.md`](USO_RESPONSABLE.md).
- **Comunidad:** [`CONTRIBUTING.md`](CONTRIBUTING.md) (DCO 1.1),
  [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) (Contributor Covenant 2.1) y
  [`SECURITY.md`](SECURITY.md).
- **Skill para OpenCode (distribución principal):** copiar `skills/critico/` a
  `~/.config/opencode/skills/critico/` (Linux/macOS) o
  `%USERPROFILE%\.config\opencode\skills\critico` (Windows).
- **Variantes por plataforma (`plataformas/`):** el mismo Crítico empaquetado
  para 12 clientes más una variante universal; cada carpeta incluye su
  README con la ruta exacta de instalación, LICENSE y AUTORIA:

| Plataforma | Carpeta | Destino de proyecto |
|---|---|---|
| OpenCode | `plataformas/opencode` | `.opencode/skills/critico` |
| Claude Code | `plataformas/claude-code` | `.claude/skills/critico` |
| Cursor | `plataformas/cursor` | `.cursor/skills/critico` |
| OpenAI Codex | `plataformas/codex` | `.agents/skills/critico` |
| Cline | `plataformas/cline` | `.cline/skills/critico` |
| Gemini CLI | `plataformas/gemini-cli` | `.gemini/skills/critico` |
| GitHub Copilot | `plataformas/github-copilot` | `.github/skills/critico` |
| Kiro | `plataformas/kiro` | `.kiro/skills/critico` |
| OpenClaw | `plataformas/openclaw` | `skills/critico` |
| Qwen Code | `plataformas/qwen-code` | `.qwen/skills/critico` |
| DeepSeek Harness | `plataformas/deepseek-harness` | `.dsh/skills/critico` |
| Antigravity (Google) | `plataformas/antigravity` | `.agents/skills/critico` |
| Universal (otros clientes) | `plataformas/universal` | raíz de skills del cliente |

  Las variantes provienen de la entrega `skills-cli-ide-v1` (manifiesto
  SHA-256 `3b0a0e3e…`): mismas comprobaciones 172/172, sin scripts, sin
  MCP, sin hooks; instalación y permisos corresponden a cada destino.
  **Instala una sola variante** (la de tu cliente); no copies toda la carpeta
  `plataformas/` a una raíz de descubrimiento automático.
- **Comandos slash:** copiar `commands/*.md` a `~/.config/opencode/command/`
  (Linux/macOS) o `%USERPROFILE%\.config\opencode\command` (Windows); quedan
  disponibles como `/ojocritico`, `/ojo-critico`, `/critico`, `/gateb`,
  `/premortem`, `/punto-ciego`, `/revision-critica`, `/devils-advocate`,
  `/challenge-review`, `/critical-eye`, `/steelman`, `/falsabilidad`,
  `/falsifiability` y `/argumento-de-acero` (alias del mismo Crítico; la skill
  mantiene el id `critico`).
- **Para contribuir:** `CONTRIBUTING.md` (mapa de archivos, congelado y flujo
  de propuestas CAMBIO).
- **Para agentes:** `AGENTS.md` orienta a cualquier agente que trabaje con
  este repositorio (entrada rápida, reglas, instalación).
- **Repos hermanos:** BUP https://github.com/Kuvexta/BUP · Videoteca
  https://github.com/Kuvexta/videoteca
