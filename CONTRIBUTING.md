# CONTRIBUTING — cómo aportar al Crítico

El Crítico acepta mejoras de la comunidad. Hay dos carriles y no se mezclan:

1. **Código, documentación, skill, comandos o pruebas** → PR normal con DCO
   (este documento).
2. **Rúbrica, esquemas, configuración congelada o metodología** → propuesta
   numerada **CAMBIO** que decide la Dirección con la frase canónica
   **«OK <8hex>»**. Un PR no sustituye esa decisión.

La fusión de cualquier PR la autoriza la Dirección. Ningún agente ni
contribuidor fusiona por su cuenta.

## DCO — Developer Certificate of Origin 1.1

Al enviar una contribución certificas el **Developer Certificate of Origin
1.1** (<https://developercertificate.org/>). La certification completa es:

> By making a contribution to this project, I certify that:
>
> (a) The contribution was created in whole or in part by me and I have the
> right to submit it under the open source license indicated in the file; or
>
> (b) The contribution is based upon previous work that, to the best of my
> knowledge, is covered under an appropriate open source license and I have the
> right under that license to submit that work with modifications, whether
> created in whole or in part by me, under the same open source license (unless
> I am permitted to submit under a different license), as indicated in the file;
> or
>
> (c) The contribution was provided directly to me by some other person who
> certified (a), (b) or (c) and I have not modified it.
>
> (d) I understand and agree that this project and the contribution are public
> and that a record of the contribution (including all personal information I
> submit with it, including my sign-off) is maintained indefinitely and may be
> redistributed consistent with this project or the open source license(s)
> involved.

Firma cada commit con `git commit -s`. El `Signed-off-by:` debe coincidir con
la identidad del commit. No se exige CLA.

**Licencia de las contribuciones:** el código y los scripts se aportan bajo
Apache-2.0 ([`LICENSE`](LICENSE)); la documentación, prompts y textos de la
skill se aportan bajo CC BY 4.0 ([`LICENSE-docs`](LICENSE-docs)). No se aceptan
contribuciones que no puedan licenciarse bajo esos términos.

## Código de conducta y seguridad

- Al participar aceptas el [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md)
  (Contributor Covenant 2.1).
- Para vulnerabilidades, sigue [`SECURITY.md`](SECURITY.md); no abras un issue
  público con detalles explotables.

## Mapa: qué se actualiza dónde

| Si quieres… | Archivo(s) | Congelado |
|---|---|---|
| Añadir/mejorar **dimensiones** de la rúbrica | `03_rubric.yaml` (niveles, evidencia, v1_angle) | **Sí** (v3.6.0) → CAMBIO + `critic_version` + freeze |
| Añadir/mejorar **perfiles y sub-perfiles** (p. ej. `tech.design`) | `04_critic.config.yaml` → `profiles.universals.<macro>.sub_profiles` con `suggested_dimensions` y `keywords` + recalcular `config_hash` | **Sí** → CAMBIO + freeze |
| Registrar **brechas conocidas** | `04_critic.config.yaml` → `known_gaps` | **Sí** → CAMBIO |
| Cambiar los **esquemas** de triage/objeciones/veredicto/outcome | `05_schema/*.yaml` (+ versión en `$id`) | **Sí** → CAMBIO + freeze |
| Cambiar las **reglas locales** de validación | `evals/validators.py` | **Sí** → CAMBIO (su SHA-256 está en el freeze) |
| Mejorar el **CLI**, i18n o scripts | `critico_cli.py`, `critic_i18n.py`, `locales/`, `scripts/` | No → PR + DCO + batería |
| Añadir **casos de la batería** | `probar_todo.py` (+ `tests/` si se materializa) | No → PR + DCO + batería |
| Mejorar la **skill y los comandos** | `skills/critico/`, `commands/`, `plataformas/` | No (capa comunitaria, fuera del freeze) → PR + DCO + generador |
| Corregir **documentación** | `01_Manual_…`, `02_FROZEN_v3.4.md`, `13_Diseno_…`, `docs/`, `README.md`, `AGENTS.md`, `LEEME.md` | No → PR + DCO + `docs/HASHES.md` |
| Actualizar el **golden set** | `09_golden_set/` | No → PR + DCO + batería |

**Regla de oro:** rúbrica, esquemas y config están congelados en **v3.6.0**;
cualquier cambio exige CAMBIO numerado, autorización y actualización del freeze
(`scripts/verify_freeze.py` debe quedar en verde).

## Flujo de una propuesta CAMBIO

1. **Escribe la propuesta** como JSON con, al menos: `id` (CAMBIO-NN),
   `titulo`, `archivos` (los que toca), `detalle` (qué cambia exactamente en
   cada uno), `no_toca` (lo que queda intacto), `validacion` (cómo se
   comprueba: batería, freeze, casos de aceptación) y `autorizacion`.
2. **Ábrela como issue** en este repositorio (o PR con la propuesta y los
   diffs propuestos, sin aplicarlos al congelado por tu cuenta).
3. **La Dirección decide**: con la frase «OK <8hex>» (hash de la propuesta).
   Sin esa frase, la propuesta no se aplica.
4. Tras la autorización, la aplicación incluye: cambios + batería
   (`PYTHONDONTWRITEBYTECODE=1 python3 -B probar_todo.py`) + freeze +
   `docs/HASHES.md` + `CHANGELOG.md` + `VERSION` — todo verificado por la
   guarda `scripts/verificar_release.py` — y la **sincronización de las copias
   de trabajo** con el reconciliador canónico de Kuvexta/Ecosistema
   (`herramientas/sincronizar_copias.py --aplicar`; en este repo
   `scripts/sincronizar_copias.py` es solo un puntero).

## Ejemplo: añadir un sub-perfil

Propuesta `CAMBIO-NN` que declara:

- `04_critic.config.yaml`: añadir a `profiles.universals.tech.sub_profiles`
  la entrada `tech.<nombre>` con `suggested_dimensions` (ids 1..108 de
  `03_rubric.yaml`) y `keywords`; recalcular `config_hash` (SHA-256 canónico
  del fichero excluyendo el propio campo).
- `no_toca`: `03_rubric.yaml`, esquemas, código, batería.
- `validacion`: `verify_freeze` en verde + batería completa + conteo de
  sub-perfiles coherente + cada `suggested_dimensions ⊆ 1..108`.

## Qué pasa cuando una propuesta se acepta

1. En el issue/PR se deja la etiqueta de decisión y un **comentario de cierre**
   con el `CAMBIO-NN` definitivo y el SHA-256 de la propuesta.
2. La propuesta oficial se registra en el **archivo privado de gobernanza**
   (fuera de este repositorio, junto con la frase de autorización).
3. El cambio se aplica, verifica (batería + freeze + guarda) y sincroniza a
   las copias de trabajo; `CHANGELOG.md`, `docs/HASHES.md` y `VERSION` quedan
   actualizados.

## Límites honestos de una contribución

- Los **registros de gobernanza** (propuestas históricas, actas, entregas)
  viven en un archivo privado: no los reproduzcas ni los inventes.
- **Nada se simula**: una capacidad añadida se declara; «validado» exige
  evidencia con atestación.
- Las **decisiones** (aplicar, rechazar, revertir) son siempre de la Dirección.
- La suite local vigente es de **214 pruebas** (213 pasan, 1 se omite cuando el
  canon privado no está definido); el estado se publica en `README.md`.
