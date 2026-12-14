# CHANGELOG

## Sin release — registro del Crítico de respaldo (13/12/2026)

- `04_critic.config.yaml`: puntero `registro_respaldo` al documento `PD-FAMILIA-RESPALDO-02` en kuvexta-archivo-operativo (ruta en la configuración, sin copiar filas), `variantes_menores` `[mini, flash, lite]` y flag `critic.command_registry_audit` con `enabled: true`. Apagarla exige un literal de Dirección registrado. Si está apagada, el dictamen lo anota. `critic_version` `3.6.0` → `3.7.0` (solo el número en `03_rubric.yaml`, para que el freeze siga igualando las dos versiones). `config_hash` recalculado.
- `evals/registro_respaldo.py`: lee ese registro desde `registro_respaldo.ruta`. Aplica a cualquier herramienta el laboratorio distinto del Autor, del Tester si lo hay y de los demás revisores del mismo PR, las variantes menores de la lista, la plataforma requerida y los límites de la instrucción. Un estado fuera de `vigente`/`retirada` es error explícito.
- Skill (`metodo`, `formato-salida`, es/en) alineada con la sección 6 del registro. Variantes regeneradas. `plataformas/gemini-cli` sigue como paquete de instalación.
- Propuesta: `docs/propuestas/CAMBIO-18.json`. Autorización, 13/12/2026, 9:44 p.m. COT: «Autorizo CAMBIO-18 de Critico: 04_critic.config.yaml a critic_version 3.7.0, según Critico#8 cabeza 1a55fc6b» (sha256 `c28948c0046c0e4b8afe9675216db21e9343894a6dc2d3e80928223a23345159`).
- Tests: `test_registro_respaldo` (214 → 233; `docs/SUITE_BASELINE` 214 → 233).

## Sin release — licencia propietaria (13/12/2026)

Decisión de Dirección del 13/12/2026: este árbol usa licencia propietaria
(`LicenseRef-Kuvexta-Proprietary`, clasificación Other). No es Apache-2.0.
No se publica en PyPI. No relicencia el tag `v01.01.00` ni los releases
anteriores, que conservan la declaración que tenían entonces (MIT abreviado
para el código listado y CC BY-SA 4.0 para los .md).

- `LICENSE`, `NOTICE`, `AUTHORS`, `USO_RESPONSABLE.md`, `pyproject.toml` y
  `setup.py` quedan coherentes con esa licencia. `pyproject.toml` declara
  `License :: Other/Proprietary License` y `license.file = LICENSE`.
- Se retira el catálogo de opciones no activadas (`licencias/DECISION_PENDIENTE.json`
  y `docs/en/licensing/`) porque afirmaba que ninguna licencia nueva estaba
  activada. Los avisos de terceros pasan a `THIRD_PARTY_NOTICES.md`.
- `CODE_OF_CONDUCT.md` (Contributor Covenant 2.1, licencia del propio pacto)
  y el refuerzo de `SECURITY.md` no conceden licencia sobre el producto.
- No incluye CAMBIO-17 (configuración congelada `E-3` / `plataforma_terceros`).
  Ese cambio queda fuera de esta rama.
- `critic_version` sigue en `3.6.0`. `VERSION` sigue en `01.01.00`.

## Sin release — puntero al canon (25/11/2026)

- `AGENTS.md`: el canon de gobernanza es `Kuvexta/Gobernanza@main` desde `2026.11.06` (U11); se actualizan `canon_path` y los hashes de `VERSION` y `SHA256SUMS` (el de `SHA256SUMS` ya no coincidía con `main`). Corrección mecánica por literal de Dirección del 25/11/2026 (sha256 `8a79099ce819ccc37dde132e742e0f0999b928264a3ca6d23cebfd4557a746de`). No toca el congelado: `critic_version` sigue en `3.6.0`.
- `AGENTS.md` (ronda 2, 25/11/2026): el hash de `SHA256SUMS` del canon pasa a `cda6d0a3…` tras la segunda corrección mecánica de Gobernanza#9 (`14ee898b`); `VERSION` no cambia.
- `README.md`: el release `01.01.00` está publicado (tag `v01.01.00` → `a22682f`).

## 01.01.00 — publicado el 06/11/2026 (tag `v01.01.00` → `a22682f`) — CRITICO-SKILL-02

Release de **producto**: skill v3.6 con modo/ligadura, variantes, manifest,
escaneo público y golden set de contrato. **`critic_version` sigue en `3.6.0`**:
la propuesta de CAMBIO a `3.7.0` (`docs/propuestas/PROP-SKILL02-CRITIC370-001.md`)
se resolvió con la opción A (Dirección, 06/11, comentario en #3): no se aplica.

- **Rollback:** volver a `d23241c` (tag `v3.6.0`, metodología `3.6.0`). En
  orden inverso: revertir PR-B (punto 10–12), PR-A (skill, variantes, manifest,
  escaneo) y PR-0 (`config_hash`); ningún paso deja estado fuera del repo. La
  instalación local se reinstala desde el tag `v3.6.0` con su `SKILL.md`.

### PR-B — integraciones, golden set y release

- **Skill:** `references/integraciones.md` y `en/integrations.md` (C1–C7), cargadas solo si el artefacto toca pagos, marketplace, envíos o APIs externas; proveedores solo como ejemplo neutro. Las 13 variantes se regeneran con el generador.
- **Golden set de contrato de la skill:** `09_golden_set/skill_cases/sc-001..004` (sintéticos) + `evals/skill_contract.py` + `python -m evals.cli --skill-version old|new` con `baseline/skill_contract.json` y ratchet: la skill v3.6.0 pasa 1/4 y la nueva 4/4. Determinista: no ejecuta ni simula un modelo.
- **Release:** `VERSION` 01.00.01 → 01.01.00 (producto) separado de `critic_version` (metodología, sin cambio). README con mapa VERSION · critic_version · tag · commit · config_hash; registra que los `config_hash` declarados en `v01.00.00`, `v01.00.01` y `v3.6.0` no coincidían con la convención (los tags no se modifican).
- Tests nuevos: `test_skill_integraciones`, `test_skill_contract` (192 → 203; `docs/SUITE_BASELINE` 192 → 203).
- **Cambios declarados por Dirección tras el GATE B de PR-A (06/11):**
  - `.gitattributes`: `* text=auto eol=lf`; los 15 archivos versionados con CRLF a propósito (`licencias/DECISION_PENDIENTE.json` y sus 13 copias, `docs/en/licensing/THIRD_PARTY_NOTICES.md`) quedan `-text`. En `main` con `core.autocrlf=true`, `verificar_release` y `verify_freeze` fallaban; `tests/test_crlf_checkout.py` exige el mismo resultado con y sin CRLF.
  - O1: una línea de evidencia por campo en la ficha de independencia; sin evidencia el campo cuenta como verdadero (AUTOCONTROL). Golden set de contrato: SC-005; la versión vieja pasa 1/5 y la nueva 5/5.
  - O2: `same_context` = contexto de elaboración (recibir el encargo no cuenta).
  - `AGENTS.md`, regla 1: el «solo lectura» aplica a la revisión con la skill; una revisión cruzada con encargo de verificación puede ejecutar pruebas y escribir en `_tmp_pruebas/` sin tocar el repo.
  - O3: `escaneo_publico.py` sin nombres propios en el código (solo `ESCANEO_NOMBRES`; aviso si falta).
  - `.coverage` fuera del índice y en `.gitignore` (contenía rutas locales).
  - Tests 203 → 209; `docs/SUITE_BASELINE` 203 → 209.
- **Decisiones de Dirección en #3 (06/11):** D1 = A (`critic_version` sigue en 3.6.0) y `ESCANEO_NOMBRES` como secreto del repositorio.
  - CI: el paso «Escaneo público — correos, NIT, nombres e IDs internos» recibe `ESCANEO_NOMBRES: ${{ secrets.ESCANEO_NOMBRES }}`. Sin el secreto (p. ej. un PR desde un fork) o con el secreto vacío, el escáner emite `ESCANEO_AVISO` y no falla.
  - `escaneo_publico.py` nunca imprime la coincidencia en claro. Las reglas de correo, NIT e IDs dan ruta, línea y regla. **`nombre_real` da solo el número de coincidencias**, sin ruta ni línea, porque en un log público de Actions ruta y línea bastan para deducir el nombre (decisión de Dirección en #3 tras dos runs con exposición, cuyos logs borró Dirección). En local, `--detalle` con `ESCANEO_NOMBRES` en el entorno muestra ruta y línea; en CI (`CI`/`GITHUB_ACTIONS`) `--detalle` se rechaza (rc 2).
  - El secreto contiene solo nombres completos de personas; un término de producto que daba falsos positivos se retiró de la lista.
  - Tests: `test_08` (modo CI: `regla nombre_real: 1 coincidencia(s)`, sin ruta, línea ni término; mutación que imprime la ubicación detectada), `test_08b` (`--detalle` local: ruta y línea, sin término), `test_08c` (`--detalle` rechazado en CI o sin secreto), `test_09` (sin secreto o vacío: aviso, rc 0), `test_10` (el workflow pasa el secreto al paso). Tests 209 → 214; `docs/SUITE_BASELINE` 209 → 214.

### PR-A — skill: modo, ligadura y método v3.6 (sin freeze)

- **Documentación:** `prompts/critico_system.md` y `critic_system.en.md` nombran los 15 ángulos de `critico_cli.ANGLES` (antes anunciaban 15 y nombraban 11; el EN decía «law/licensing» frente a «Legal/licensing» de `locales/en.json`). `09_golden_set/README.md` refleja que el harness offline sí corre.
- **Skill** (`skills/critico/`): modo AUTOCONTROL/INDEPENDIENTE con ficha de independencia (solo INDEPENDIENTE emite GATE B); `artifact_binding` en el encabezado de salida (el veredicto no se extiende a otro binding: delta + adenda); 15 ángulos; Pre-Report Gate como bloque generado desde el paso 4-bis del prompt (fuente única); matriz declared/neighbor/boundary/failure; precedencia tests/mutaciones/escáneres/hashes > Crítico; `control_cost` en el ángulo de costos (P31); scorecard de 5 ejes opcional (sin tocar esquemas); `kuvexta.md`: P31, dos niveles, separación, expediente formal aparte y protocolo de AUTOCONTROL.
- **Herramienta:** `scripts/package_cli_ide_skills.py` gana `--check` (idempotente, byte a byte) y `--write` con manifest en el repo (`docs/propuestas/SKILLS-CLI-IDE-01.manifest.json`; el hash de la propuesta anterior queda como referencia); `make_skill` deja de duplicar la cabecera; `licencias/DECISION_PENDIENTE.json` restaurado en la raíz como entrada declarada del generador. Las 13 variantes se regeneran con él (sin edición manual).
- **NUEVO** `MANIFEST.json` + `scripts/build_manifest.py` (bundle_sha256 reproducible del artefacto). **NUEVO** `scripts/escaneo_publico.py` + `docs/escaneo_publico_baseline.json`; CI con gitleaks, generador `--check` y manifest `--check`.
- `AGENTS.md`: bloque puntero al canon (2026.11.05.1) en lugar del kit copiado.
- Tests nuevos: `test_skill_sync`, `test_skill_variants`, `test_manifest`, `test_agents_pointer`, `test_escaneo_publico` (166 → 192). `docs/SUITE_BASELINE` 166 → 192 (el ratchet solo sube).
- **No toca** `03_rubric.yaml`, `04_critic.config.yaml`, `05_schema/`, `evals/validators.py`, `critic_version` ni `VERSION`. Rollback: revertir los commits del PR (vuelve a PR-0 / `d23241c`).

### PR-0 — corrección de `config_hash` (CAMBIO PROP-CONFIGHASH-001)

- `04_critic.config.yaml`: **solo** `config_hash` `b9532948…` → `9aabf3a9b34f3b75…` (convención CONTRIBUTING: SHA-256 excluyendo la línea del propio campo). El valor de v3.6.0 no correspondía al fichero; `critic_version` sigue en 3.6.0 y ningún otro campo cambia.
- `scripts/verify_freeze.py`: comprueba ahora que `config_hash` coincide con el recalculado (antes no lo hacía, por eso la deriva pasó el freeze). Prueba de mutación: con el valor viejo → rc 1.
- **NUEVO** `docs/propuestas/PROP-CONFIGHASH-001.md`. `docs/HASHES.md`: filas de `04_critic.config.yaml`, `scripts/verify_freeze.py` y `CHANGELOG.md` regeneradas.
- Autorización: literal de Dirección (06/11/2026, encargo CRITICO-SKILL-02, opción A). Sin tag ni cambio de `VERSION`.
- Rollback: revertir el commit (vuelve a `d23241c` / `v3.6.0`).

## v3.6.0 — 2026-10-31 — M1 ángulo 15 · M2 Pre-Report Gate · M3 scorecard 5 ejes

- **M1 · Ángulo 15 «Fallos silenciosos»** (patrón interno BZ-20261031-030): `critico_cli.py` `ANGLES` +1 tupla · `locales/es.json` y `en.json` `angle.15.*` · `prompts/critico_system.md`/`critic_system.en.md` lista 14→15 (11 canónicos + 3 opcionales + fallos-silenciosos). Rúbrica 108 dims y esquemas INTACTOS (patrón R-FIX-07).
- **M2 · Pre-Report Gate (anti-ruido)** (patrón interno BZ-20261031-030): paso 4-bis en los prompts ES/EN — 4 preguntas antes de emitir objeción (línea exacta citable · modo de fallo concreto · contexto leído · severidad defendible), «cero objeciones es válido», blocker|major exigen prueba triple.
- **M3 · Scorecard 5 ejes** (patrón interno BZ-20261031-030): `05_schema/verdict.yaml` propiedad OPCIONAL `scorecard` (accuracy/completeness/clarity/actionability/conciseness 0–5; si CUALQUIER eje < 5 ⇒ `evidence` obligatorio — validado con jsonschema) · `templates/verdict.yaml` ejemplo. Retrocompatible: veredictos sin scorecard siguen válidos; `$id` sin bump.
- `04_critic.config.yaml`: `critic_version` 3.5.0→3.6.0 · `config_hash` recalculado (`b9532948…`) · `03_rubric.yaml`: `rubric_version`→3.6.0 · `scripts/verify_freeze.py` espera 3.6.0 · locales con «Freeze OK: v3.6.0».
- **NUEVO** `docs/propuestas/PROP-M1-ANGULO15-001.md` · `PROP-M2-ANTIRRUIDO-001.md` · `PROP-M3-SCORECARD-001.md`.
- Autorización: mandato de Andrés «si realizamos los 5 puntos» (31/10/2026, plan BZ-20261031-028/030) — commit SOLO LOCAL; push/merge/tag pendientes de OK literal (doctrina e8311ea).
- Verificación (salida REAL, 31/10): batería `probar_todo.py` → **100 aprobadas / 0 fallidas** · scorecard validado en 4 escenarios (sin scorecard OK · 5/5 OK · 4/5 sin evidence RECHAZADO · 4/5 con evidence OK) · `verify_freeze` → Freeze OK: v3.6.0 · `verificar_release` OK · `docs/HASHES.md` regenerado.


## v3.5.0 — 2026-10-30 — Sub-perfil ops.cosecha (CAMBIO PROP-COSECHA-001, aditivo)

- `04_critic.config.yaml`: `critic_version` 3.4.0→3.5.0 · sub-perfil `ops.cosecha` en `profiles.universals.ops.sub_profiles` con `suggested_dimensions` = 15 IDs reales (C01–C13) · sección nueva `cosecha_prc` (domain prc, `pointer_enforcement_strict`, `snapshot_hash_validation`, matriz P29 binaria con BYPASS, slots C01–C13 con composición/severidades) · flag `critic.cosecha_prc` · `config_hash` recalculado → `797898e6…` (convención CONTRIBUTING verificada por test).
- Bundle de diseño (v3 §5/§6 + v4 §5 + v5 §2.2): **C02 compuesto** (consistencia ∧ no-inferioridad con δ; replay comparativo como evidencia separada — NO alias de la dimensión 3) · **C07 AND** (88+57, ambas bloqueantes, reporte separado) · **C11 severidad condicional** (bloqueante si `tipo ∈ {SKILL_*}`; advisory si `tipo ∈ {PROMPT_CANONICO, DEGRADAR}`) · **C12/C13 advisory** con escalado Advisory→Bloqueante vía Beta/Wilson (`n_min_baseline=50`, baseline rodante 4 semanas, `baseline_version`).
- `03_rubric.yaml`: `rubric_version` 3.4.0→3.5.0 (dimensiones, esquemas y máquina de estados INTACTOS). `scripts/verify_freeze.py`: versión esperada 3.5.0 + checks del sub-perfil. Locales es/en con «Freeze OK: v3.5.0 …».
- **NUEVO** `docs/guia_subperfil_ops_cosecha.md` (guía normativa del bundle) · **NUEVO** `docs/propuestas/PROP-COSECHA-001.md` (propuesta numerada) · **NUEVO** `tests/test_subprofile_cosecha.py` (13 tests, FROZEN §8.4).
- `02_FROZEN_v3.4.md`: §2/§3/§5.1/§6/§9/§10 actualizados + nota del cambio v3.5.0. `docs/SUITE_BASELINE` 153→166 (ratchet solo sube). `docs/HASHES.md` regenerado. README: mapeo de versiones y conteo de suite.
- Autorización: mandato global de Andrés «te doy autorización para que ejecutes todo hasta el final» (**BZ-20261030-136**, 2026-10-30) — cubre propuesta, implementación, verificación, commit **y push**. No existe «OK <8hex>` para esta propuesta y no se inventa; el hash del diff queda como referencia (documentado en la propuesta).
- Verificación (salida REAL de la terminal, 30/10): batería `probar_todo.py` → **100 aprobadas / 0 fallidas / 0 no comprobables** · suite `pytest tests/ -v` → **166 passed** (153 históricos + 13 nuevos) · `verify_freeze` → Freeze OK: v3.5.0 · `verificar_release` OK · ratchet 166 ≥ 166.



## v3.4.1 — 2026-10-30 — Mutación BZ-109: tabla de stacks al Registro Canónico F/T/S/E (MD-4, GATE C)

- `04_critic.config.yaml → integration.bz109_stack_mapping`: tabla vieja (stack_1…stack_5, stack_seguridad) reemplazada por el Registro Canónico F/T/S/E v1: E-1…E-10, E-S1…E-S5, F1/F4–F8, T1–T5, S01–S08 (**34 entradas**). `stack_3` eliminado: la incógnita de BZ-109 queda resuelta por el registro (E-3 y T3).
- Estados `en_construccion` (E-6…E-10, aprobados 30/10): **no existen** en el esquema del config (solo `frozen`/`pending_confirmation`) y añadirlos exigiría descongelar → registrados `status: frozen` con la condición anotada en `description` (permitido explícitamente por la propuesta MD-4, nota 3).
- `known_gaps.stack_3_pending` marcado `cerrado — v3.4.1`. `config_hash` recalculado y verificado (SHA-256 del fichero excluyendo la línea del propio campo, convención de CONTRIBUTING) → `262e9289…`.
- `tests/test_integration_i1.py::test_04`: **CAMBIO INTENCIONAL DE CONTRATO** — no es un ajuste para que el test pase. Aprobado por Dirección (MD-4, BZ-20261030-094 + condiciones de Andrés del 30/10). Motivo documentado DENTRO del test: «el registro F/T/S/E resuelve la incógnita stack_3; el estado viejo queda eliminado». La aserción vieja (`stack_3.status == pending_confirmation`) queda derogada; el test verifica ahora: `stack_3` ausente del mapping, las 34 entradas F/T/S/E exactas, y un stack NO mapeado con id nuevo («X-1») → `NECESITA_INFO` con `STACK_NOT_MAPPED`. Diff exacto del test preservado en el respaldo de la mutación.
- `02_FROZEN_v3.4.md`: §5 con la tabla nueva + nota del cambio; filas stale de §7 (deuda) y §9 (roadmap) ajustadas. Esquemas y máquina de estados INTACTOS.
- `docs/HASHES.md` actualizado con los hashes de los tres ficheros cambiados.
- Autorización: MD-4 aprobada por Andrés («sí», GATE C concedido — **BZ-20261030-094**) · Registro Canónico v1 `d7d2d870…`.
- Verificación (salida REAL de la terminal, 30/10): suite `pytest tests/ -v` → **153 passed in 0.37s** · batería `probar_todo.py` → **100 aprobadas / 0 fallidas / 0 no comprobables** · ratchet 153 ≥ 153 · `verify_freeze` OK · `verificar_release` OK · evals offline sin regresión.
- Condiciones de Andrés (30/10): (1) test_04 documentado como cambio intencional con motivo y diff exacto ✔; (2) 153/153 CALCULADO, salida real de pytest ✔; (3) commit SOLO local — push, merge y tag **PROHIBIDOS** hasta el OK literal de Andrés; (4) verificación de segundo nivel por un verificador aparte (pendiente).
- Kit leído (P22).

- La guarda cazó que el README aún citaba `01.00.00` tras el bump: corregido en la línea de release y en el mapeo. El tag `v01.00.01` se RE-APUNTÓ al commit corregido (BUP-REL-01 §7.4: solo a commits ya en main, registrado aquí).



## 01.00.01 — 2026-10-29 — README revisado: 5 derivas corregidas (auto-revisión pedida por Dirección)

- (1) Mapeo de versiones decía «se emitirá cuando BUP esté listo» → release CORTADO junto a BUP (gates cerrados, suite 153/153).
- (2) Macro-perfiles listaba 4 → son 6 congelados (tech, ops, legal, business, personal, health).
- (3) Borrados: «los hace Andrés» → responsable designado por Dirección (paridad con BUP 01.00.03).
- (4) Suite 153 decía «pendiente» → materializada con ratchet en CI (SUITE_BASELINE).
- (5) Línea de etapa contradictoria («CORTADO … llegará cuando BUP esté listo») + typo «se sigue declara» → corregidos.
- Kit leído (P22).



## 01.00.00 — 2026-10-29 — RELEASE DEFINITIVO del Crítico

- Etapa `01` (definitivo): suite histórica 153/153 materializada con ratchet (umbral solo sube, probado en ambas direcciones EN CI) · R-FIX-07/08 aplicados (14 ángulos + UTF-8) · harness de evals materializado (comparator/panel/history/cli con baseline calculable) · GATE B espejo de la suite PASA_CON_CONDICIONES con condiciones atendidas · GATE B espejo del release PASA_CON_CONDICIONES (C1 purga de scratch, atendida en 00.02.11).
- Congelado v3.4.0 intacto (verify_freeze OK) · batería 100/0/0 · make cover operativo.
- Corte con la disciplina BUP-REL-01: bump → push verificado → tag ANOTADO v01.00.00 → push del tag.
- Kit leído (P22). Autorización: GO de Dirección («sí», 2026-10-29).



## 00.02.11 — purga de scratch de _tmp_pruebas (condición C1 del GATE B espejo del release)
- Autorización: condición C1 del GATE B espejo del release 01.00.00 (2026-10-29), dentro del corte autorizado por Dirección.
- Archivos purgados (nunca debieron committearse; _tmp_pruebas es zona de corridas):
- Regla: `_tmp_pruebas/` entra a .gitignore para que no vuelva a ocurrir.


## 00.02.10 — 2026-10-29 — etapa DEFINITIVO (pre-corte 01.00.00): README a etapa 01

- README: etapa `00` (construcción) → `01` (definitivo): suite histórica 153/153 materializada y con ratchet, R-FIX-07/08 aplicados, GATE B espejo PASA_CON_CONDICIONES con condiciones atendidas. El corte del tag v01.00.00 queda pendiente del GATE B espejo del release y del GO de Dirección (GATE C).
- Orden directa de Dirección (pasos 1–2 del corte, 2026-10-29). Kit leído (P22).



## 00.02.09 — 2026-10-29 — make cover reparado (comando documentado que fallaba)

- `make cover` fallaba con Error 4 (pytest-cov ausente y objetivo de cobertura mal apuntado). Reparado: `--cov=evals --cov=critico_cli --cov=critic_i18n` + `pytest-cov` en tests/requirements.txt. Verificado: 153 passed + informe de cobertura (TOTAL 36%).
- Detectado en la auto-revisión (el manual §12.2 documenta `make cover`; un comando documentado no debe fallar). Kit leído (P22).



## 00.02.08 — 2026-10-29 — AGENTS.md con kit obligatorio y disciplina de release

- `AGENTS.md`: sección «KIT OBLIGATORIO DE GOBERNANZA» (P22: declarar «kit leído, fecha»), disciplina de release BUP-REL-01 (push verificado → tag ANOTADO) y ratchet de la suite (docs/SUITE_BASELINE, BUP-RATCHET-01) — para que un agente nuevo no se equivoque.
- Orden directa de Dirección («tiene archivo de inicio para los agentes…», 2026-10-29). Kit leído (P22).



## 00.02.07 — 2026-10-29 — BUP-RATCHET-01 (cierre): la prueba de la bajada también EN CI

- `workflow_dispatch` con `ratchet_baseline` para SIMULAR la bajada en el propio CI (doctrina ODD/gentle: el gate debe fallar el CI cuando el umbral baja); el valor vacío usa docs/SUITE_BASELINE. La corrida normal (push) sigue protegiendo el umbral real.
- La simulación de bajada se dispara manualmente en CI (run registrado en el REPORTE_BUP_PRERELEASE) y se verifica que el paso ratchet FALLA como se espera.
- Autorización: «OK 05294564…» (BUP-RATCHET-01, Dirección 2026-10-29). Kit leído (P22).



## 00.02.06 — 2026-10-29 — BUP-RATCHET-01: ratchet de la suite histórica (el umbral solo sube)

- `docs/SUITE_BASELINE` = 153 (línea base de la suite histórica) y `scripts/ratchet_suite.py`: gate que FALLA si el conteo de tests recolectados baja de la línea base (bajar el umbral exige PR con justificación + revisión; alternativa #9 — engram deadcode-ratchet).
- CI: paso «Suite ratchet» tras la suite — el conteo se verifica en cada corrida (falla del CI si baja).
- Prueba del gate en ambas direcciones: subida (línea base 153 → RATCHET OK rc 0) y bajada simulada (RATCHET_BASELINE=999 → RATCHET FAIL rc 1) — evidencia registrada.
- Nota de ubicación honesta: la propuesta BUP-RATCHET-01 lo ubicaba en el CI del BUP; la suite de 153 vive en el Crítico (su dueño), y el ratchet protege la suite DONDE CORRE (CI del Crítico) — registrado.
- Invariante de release adoptado en esta misma entrega (BUP-REL-01): «el tag va después del push» — este incremento se publicó con push verificado + tag ANOTADO.
- Autorización: «OK 05294564582de710200691a98978daaf98de68bd35f56c606bf3870280b76846» (BUP-RATCHET-01 + BUP-REL-01, BZ-20261028-029, Dirección 2026-10-29). Kit leído (P22).



## 00.02.05 — 2026-10-29 — R-FIX-07 y R-FIX-08 (autorización «C-1: sí», BZ-20261027-041, PENDIENTE desde el 27/10)

- R-FIX-07: el CLI (`critico_cli.py angulos`) y los prompts muestran ahora los **14 ángulos (11 canónicos + 3 opcionales marcados)** conforme al diseño universal v1.1.0 §5 — añadidos 12 Sostenibilidad, 13 Tiempo y oportunidad, 14 Reputación y confianza (opcionales) con sus claves es/en; cabecera corregida (antes decía «11»). Cierra la inconsistencia de presentación.
- R-FIX-08 (LA-06): `sys.stdout/stderr.reconfigure(encoding="utf-8", errors="replace")` al inicio de `main()` en `critico_cli.py` y `probar_todo.py` (cp1252 rompía ⭐/═/acentos en consola Windows).
- Verificación: CLI 14 ángulos · suite 153 passed · batería 100/0/0 · verify_freeze OK v3.4.0 · catálogos es/en con paridad.
- Registro honesto: la autorización existía desde el 27/10 y la ejecución quedó pendiente por omisión de esta sesión — detectada en la auto-revisión del 29/10 y ejecutada con el literal original.



## 00.02.04 — 2026-10-29 — Suite histórica de 153 tests MATERIALIZADA (+ GATE B espejo)

- `tests/` materializado: 15 archivos, 153 tests (8+5+4+10+5+10+15+12+23+11+20+4+5+5+16), reconstruidos desde la especificación del manual §12.1 (invariantes M1/M2/M3, R1/R2/R4, G1/G1-bis/G2, I1/I2/I3, M-A…M-F y harness §13–14). El anexo histórico no era recuperable de los paquetes (verificado en cierre-v1/v2 y bilingue-v1) — reconstrucción fiel a la especificación, declarada en la adenda del manual.
- Módulos materializados: `evals/comparator.py` (métricas globales + por-dimensión + detección de regresión), `evals/html_report.py` (panel self-contained, WCAG AA, sección de skips M-E), `evals/history.py` + `evals/html_history.py` (store, tendencias, sparklines, skip_incident_rate con flecha invertida M-F), `scripts/render_eval_history.py`, `baseline/v3.4.0.json`, `history/manifest.yaml`, `tests/requirements.txt`.
- Regla R4 en `evals/risk_rules.py` (NO congelado — `evals/validators.py` congelado por CAMBIO-16 queda INTACTO, freeze OK). Su cableado al pipeline `validate_record` es candidata de CAMBIO (backlog).
- Verificación: `make test` 153 passed · batería `probar_todo.py` 100/100 · `make verify-freeze` OK v3.4.0 · CI ampliado con la suite.
- Kit de gobernanza leído (2026-10-29, P22). Autorización: literal de Dirección «suite 153 + GATE B» (2026-10-29).

 — Crítico (sistema + documentos + carpeta)

> Formato: por fecha. Sistema v3.4.0 congelado; documento manual v1.0.0; diseño universal v1.1.0.
> Repositorio público desde REPO-CRITICO-02 (2026-10-28); las rutas `registros/…` citadas abajo apuntan al archivo privado de gobernanza.

## 00.02.03+audit — 2026-10-28 — AUDIT-CRI-01: honestidad documental y limpieza de producción

- `09_golden_set/README.md`: declara lo pendiente (baseline solo v3.3.0; maquinaria no materializada) — sin promesas no demostradas.
- `07_Makefile`: cabecera v3.4; targets test/eval marcados historicos.
- `02_FROZEN_v3.4.md` §8: puntero al flujo canonico (CONTRIBUTING + Ecosistema MUTACIONES); el procedimiento numerado queda historico.
- `CONTRIBUTING.md`: referencia correcta del reconciliador (Kuvexta/Ecosistema).
- `README.md`: nota de scripts historicos.
- Limpieza de produccion con acta (registros_privados): borrados 08_critico-ci.yml (acciones sin fijar) y _freeze_migracion.log (v3.3.0); conservada entrega/.
- Autorizacion: `OK 34d59a62` (AUDIT-CRI-01, auditoria espejo 2026-10-28).

## 00.02.03+ecosistema — 2026-10-28 — El know-how operativo pasa a Kuvexta/Ecosistema

- Nuevo repo publico **Kuvexta/Ecosistema** (00.01.00): playbooks (mutaciones, GATE B espejo, publicacion, respaldo, limpieza, replicacion), herramientas (reconciliador canonico con config por estacion, instalador systemd), unidades del loop y plantillas.
- `scripts/sincronizar_copias.py` de este repo queda como puntero a la copia canonica (sin borrar: los borrados los hace Andres).
- AGENTS.md apunta al nuevo repo; el timer systemd de la estacion ya usa la copia canonica.
- Autorizacion: orden directa de Andres («organizar el know-how para replicar el ecosistema», 2026-10-28).

## 00.02.03+gitops — 2026-10-28 — Reconciliación automática (GitOps en miniatura)

- `scripts/sincronizar_copias.py` ampliado a reconciliador completo: `--pull` (git fetch + merge --ff-only, nunca reescribe historia), `--log` (bitacora JSONL), `--bup` (espejo curado de BUP en D:\, incluidos docs/diseno e INSTALACION) y salida de ciclo sano.
- Automatizado con systemd: `kuvexta-reconciliar.timer` (cada 10 min, Persistent) + servicio oneshot, linger activado; primer ciclo en verde (corrigio su propia deriva y completo INSTALACION.md y diseno/HASHES.md en el espejo BUP).
- Metodologia documentada en AGENTS.md (principios OpenGitOps: declarativo, versionado, pull automatico, reconciliacion continua) + CI de GitHub como segunda red.
- Autorizacion: orden directa de Andres («investiga como se hace con sistemas agenticos y automatiza los espejos», 2026-10-28).

## 00.02.03+sync — 2026-10-28 — Herramienta de sincronización de copias

- `scripts/sincronizar_copias.py`: sincroniza producción y workspace desde el clon del repo (dry-run por defecto; copia solo lo rastreado por git, compara por SHA-256, no borra nada). Evita la deriva que dejó 37 archivos desincronizados en producción.
- AGENTS.md y CONTRIBUTING.md documentan su uso en cada CAMBIO.
- Autorizacion: orden directa de Andres («que mas te falta organizar ya que no tenia nada sincronizado», 2026-10-28).

## 00.02.03+github — 2026-10-28 — Proceso de interacción en GitHub mejorado

- Plantillas de issues (propuesta CAMBIO estructurada, reporte de error, pregunta) y PR; `SECURITY.md` para reporte privado de vulnerabilidades.
- CI real: `.github/workflows/critico-ci.yml` (bateria + freeze + guarda en cada push y PR); retirado el `08_critico-ci.yml` obsoleto (rutas v3.3).
- Etiquetas de clasificacion y flujo de aceptacion documentado en CONTRIBUTING (comentario de cierre con CAMBIO id y SHA; registro en el archivo privado).
- Autorizacion: orden directa de Andres («Que consideras que lo podamos mejorar mas ese proceso de interacion en github», 2026-10-28).

## 00.02.03+contribucion — 2026-10-28 — CONTRIBUTING.md: cómo aportar desde cualquier plataforma

- `CONTRIBUTING.md` nuevo: mapa de archivos (qué se actualiza dónde, congelado sí/no), flujo de propuesta CAMBIO («OK <8hex>»), ejemplo de sub-perfil y limites honestos.
- `AGENTS.md`: seccion «Si quieres mejorar el Critico»; README: enlace a CONTRIBUTING.
- Autorizacion: orden directa de Andres («que el agente de cualquier plataforma sepa donde se actualiza y como mejorar el Critico», 2026-10-28).

## 00.02.03+estructura — 2026-10-28 — Orientación para agentes y estructura del repo

- `AGENTS.md` nuevo: orientación para cualquier agente (entrada rápida, reglas de solo lectura, instalación por plataforma).
- `skills/critico/` actualizada a la versión de la entrega (cláusula de seguridad: «solo tras solicitud explícita del usuario» y autoría).
- `LEEME.md` reescrito como puntero al README canónico; `README_PRODUCTO.md` con nota de documento histórico (sus rutas entrega/ y licencias/ viven en el archivo privado).
- README: advertencia de instalar una sola variante y enlace a AGENTS.md.
- Autorizacion: orden directa de Andres («revisar si cualquier agente no se pierda que todo este bien estructurado», 2026-10-28).

## 00.02.03+plataformas — 2026-10-28 — Variantes de skill para las 12 plataformas + universal

- `plataformas/` incorpora las 13 variantes de la entrega skills-cli-ide-v1 (manifiesto SHA-256 3b0a0e3e…): opencode, claude-code, cursor, codex, cline, gemini-cli, github-copilot, kiro, openclaw, qwen-code, deepseek-harness, antigravity y universal; cada una con README (ruta exacta), LICENSE y AUTORIA.
- README: tabla de plataformas con destinos de instalacion.
- Autorizacion: orden directa de Andres («el dice skill para opencode pero debe mencionar a todos los que hicimos para cada plataforma», 2026-10-28).

## 00.02.03+readme — 2026-10-28 — README ampliado para la comunidad

- Qué es (GATE B, objeciones falsables, steelman, veredicto, outcomes), requisitos (Python >=3.10), flujo GATE B en 6 pasos, CLI completo, dimensiones/perfiles, limites honestos y repos hermanos.
- Correcciones: la tabla de estructura ya no lista `registros/` (fuera del repo publico) y la regla cita la frase canonica corregida «OK <8hex>» (sin «OK-escribir»).
- Autorizacion: orden directa de Andres («Actualizar todas las documentaciones y repositorios y sincronizar o coordinar lo que consideres», 2026-10-28).

## 00.02.03+repo — 2026-10-28 — REPO-CRITICO-02: repositorio publicado a la comunidad

- Kuvexta/Critico pasa a **publico** (decision de Andres): codigo MIT, documentacion CC BY-SA 4.0, etapa construccion 00.02.03 declarada como beta honesto.
- Historia nueva sin `registros/` (borrar+recrear, patron del protocolo de cero reescritura); respaldo del historial privado conservado fuera del repositorio.
- Correccion de textos obsoletos del README (02_FROZEN_v3.4, mapeo 3.4.0) y seccion «Comunidad».
- Comandos slash para la comunidad: `commands/` con 14 alias — `/ojocritico` (principal), `/ojo-critico`, `/critico`, `/gateb`, `/premortem`, `/punto-ciego`, `/revision-critica`, `/devils-advocate`, `/challenge-review`, `/critical-eye`, `/steelman`, `/falsabilidad`, `/falsifiability` y `/argumento-de-acero` (la skill mantiene el id `critico`).
- Autorizacion: orden directa de Andres (respuestas «Publico sin registros/» y «Si, como beta honesto», 2026-10-28).

## 00.02.03 — 2026-10-28 — CAMBIO-16: el freeze ancla el SHA-256 de evals/validators.py

- `scripts/verify_freeze.py`: comprueba que `evals/validators.py` coincide con el SHA-256 congelado (26471259…, estado tras CAMBIO-15); el mensaje de exito pasa a «… · reglas locales congeladas · …». Cierra la leccion del CAMBIO-15: el freeze integral ahora cubre las reglas locales.
- Origen: leccion CAMBIO-15. Propuesta: registros/propuestas/CAMBIO-16.json.
- Autorizacion: orden directa de Andres (seleccion «CAMBIO-16 del Critico», 2026-10-28).
- Validacion: verify_freeze OK en las tres copias + caso de aceptacion (validators.py mutado → freeze exit 1 con la clave nueva; restaurado → exit 0) + bateria 99/0/1 (workspace y produccion) y 100/0/0 (repo).
- Sin cambios en rubrica, config (config_hash intacto), esquemas ni critic_version (3.4.0).

## 00.02.02 — 2026-10-28 — CAMBIO-15: el validador T1 admite las dimensiones 107 y 108

- `evals/validators.py`: la regex de active_dimensions pasa de 1..106 a 1..108 (los ids 109+ siguen rechazados con T1). CAMBIO-14 añadió las dimensiones 107/108 pero la regla local T1 no se actualizó; el mensaje T1 ya decía «entre 1 y 108».
- Origen: seis GATE B espejo independientes (campaña del diseño multiplataforma BUP v1.18) documentaron el rechazo. Propuesta: registros/propuestas/CAMBIO-15.json (SHA-256 821904b8…).
- Autorización: orden directa de Andrés («Realice lo que consideres», 2026-10-28).
- Validación: batería 99/0/1 (workspace y producción) y 100/0/0 (repo) + verify_freeze OK v3.4.0 en las tres copias + caso de aceptación: triage con 107/108 valida exit 0 y con 109 se rechaza (T1).
- Lección: el freeze integral cubre 8 esquemas + config + rúbrica, pero no las reglas locales de `evals/validators.py`; el desajuste 106/108 sobrevivió a CAMBIO-14 por esa vía. Candidato futuro: incluir el hash de `evals/validators.py` en el freeze.

## 00.02.01 — 2026-10-28 — Documentación actualizada a v3.4.0/108 dimensiones

- Manual (es/en), diseño universal (roadmap real), prompts, guías, golden set y cabeceras de changelog actualizados; la historia conserva «106» donde corresponde.

## 2026-10-27 — BILINGUE-CRITICO-01

- Implementación interna inglesa con alias y argumentos por nombre compatibles; nuevas entradas al mismo motor.
- Catálogos ES/EN, selección de idioma, ayuda y panel HTML traducidos; campos y decisiones de protocolo sin cambios.
- Documentación vigente, manual, diseño universal y una sola skill manual de solo lectura en ambos idiomas.
- Registro de hashes de traducción y paquete propio. RESULTS.json acredita los ensayos efectivamente realizados; no hay certificación independiente.

[English](docs/en/CHANGELOG.md).

## 2026-10-27 — AUTORIA-LICENCIAS-01

- Autor del proyecto identificado como KUVEXTA GROUP, sin atribuir materiales de terceros.
- Catálogo no activado: MIT, Apache-2.0, MPL-2.0, GPL-3.0-only, AGPL-3.0-only, CC BY y CC BY-SA 4.0; copias de referencia con URL, fecha y SHA-256.
- Borradores no vigentes de modelo propietario comercial, código visible y estrategia de doble licencia.
- Inventario de avisos de dependencias observadas en el entorno, sin relicenciarlas.
- Se conserva la declaración previa de LICENSE. La licencia futura y su aplicación requieren decisión aparte.
- Nuevo paquete con manifiesto propio; código funcional y entrega cierre-v1 conservados. Fuente: `entrega/licencias-v1/INFORME.md` y sus inventarios.

## 2026-10-26 — CIERRE-CRITICO-01 (versión asistida local)

- Validación compartida entre CLI, inicializador y métricas: fechas operativas, borradores explícitos, estados bidireccionales, conteos y seguimiento coherentes.
- M3 rechaza históricos inválidos y suspensiones ambiguas; compara la suspensión identificada con el hash actual calculado.
- Evidencias locales relativas al documento y manejo de inaccesibilidad; HASH_VERIFICADO acredita integridad, no veracidad.
- Migración con validación real obligatoria, idempotencia revalidada, entrada preservada y cuarentena. Patrones aceptan lista o contenedor.
- Batería distingue aprobadas/fallidas/no comprobables, reporta fallos de limpieza y usa temporales propios. Añade recorrido sintético y regresiones de contratos, migración y reporte.
- Skill manual de solo lectura y separación entre método, política, contratos e integración. Paquete con manifiesto SHA-256, inventarios, logs y matriz de cobertura.
- Entorno aislado autorizado por ENTORNO-CIERRE-01. Dependencias exactas y resultados en la entrega; no se instala ni migra al workspace.
- Las entradas anteriores son historia del proyecto. Sus cifras no son resultados actuales ni ratificación independiente. Los incidentes históricos permanecen pendientes de decisión humana.

Fuente del cierre: código, `entrega/cierre-v1/RESULTADOS.json` y logs asociados del 26/10/2026. Cualquier resultado posterior debe indicar sus propios hashes de fuentes.

## 2026-10-26 — Nacimiento y consolidación

### Sistema (v2.0 → v3.3.0)
- v2.0: 11 ángulos, diseño inicial · v3.0: C1–C6 + U1–U4 (106 dimensiones) · v3.1: B1–B4 + R1–R5 + M1–M3 · v3.2: enforcement G1/G1-bis/G2 · v3.3: integración I1–I3 + M-A a M-F (153 tests diseñados).
- Esquemas: objection, triage, verdict, risk_accepted, skip_incident (v3.3); golden_case (v3.3); outcome, pattern (v3.4).

### Documentos de la carpeta
- `01_Manual_completo_del_Critico_v1.0.0.md` — consolidación del fuente roto (12.282 líneas, 13 entregas) a manual profesional.
- `02_FROZEN_v3.3.md` — acta de congelación (34 invariantes).
- `13_Diseno_Completo_Universal_Critico.md` v1.0.0 → **v1.1.0**: bucle de mejora (§15), multi sub-perfil (§7.5), 20 macro-perfiles y 164→**153 sub-perfiles** tras la auditoría de fusiones (§7.6).
- `14_AUDITORIA_FINAL.md` — ronda 1 (9 correcciones) + ronda 2 (fusiones).
- `16_GATE_B_Autoauditoria.md` — auto-GATE B del producto: **PASA_CON_CONDICIONES** con 6 condiciones.

### Herramientas (modo asistido)
- `critico_cli.py`, `prompts/critico_system.md`, `templates/` (7), `README_PRODUCTO.md`, `probar_todo.py` (PASS 17/17).
- Bucle: `scripts/outcome_runner.py`, `evals/calibration.py`, `evals/patterns.py`, `evals/calibration_panel.py`, `scripts/autopopulate_v1_angle.py`.

### Correcciones notables
- Escapes `\_` residuales (bug del conversor) · monólogo interno eliminado del anexo · enum YAML 1.1 `no`→False (outcome/pattern) · f-string 3.12 → compatible 3.10 · conteo de esquemas 9→8.

### Ronda 3 — Revisión independiente (verificador externo)
- 8 hallazgos aceptados y corregidos: contrato veredicto→outcome · validadores unificados (M1/M2/M3/I3/G5/X1) · `required` en I3 · protección de escrituras (4 herramientas) · migración con JSON Schema real · perfiles de extensión bloqueados en triage · prompt corregido (RIESGO_NO_EVALUADO terminal) · actas honestas sobre la suite.
- `probar_todo.py` con casos negativos → **PASS 31/31**.

### Ronda 4 — Segunda revisión independiente
- 4 huecos corregidos: prueba de campo AUSENTE (del key) · `verificar` valida esquemas primero · M3 profunda (preguntas resueltas + cambio de hash demostrable) · inicializador RECHAZA objeciones incompatibles (`--ignorar-incompatibles` opcional).
- `probar_todo.py` → PASS 37/37 (con casos negativos rondas 1–4). README matiza: el validador NO es garantía técnica hasta acreditar la suite.

### Pendiente
- Ejecutar los 153 tests (materializar repo) · decisiones de Dirección (§4 de la auditoría).
