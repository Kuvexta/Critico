# AGENTS.md · Critico

> Generado por herramientas/generar_agents.py el 2026-12-14 desde coordinacion/registro_operacion.yaml v1.2.0 (sha256 3e97fcedf867…) y coordinacion/particularidades/Critico.yaml. No se edita a mano: se cambia el registro o la particularidad y se regenera. Un PR que coloca este archivo sin diferencias con la salida del generador es N2 (DD-20261214-13); si difiere, es N3.

## Gobernanza: puntero al canon (no se copian políticas aquí)

Este repositorio **no** contiene las políticas de gobernanza; solo apunta a su
fuente canónica. Antes de ejecutar un encargo, léela allí.

```yaml
canon_path: Kuvexta/Gobernanza@main                           # canon desde 2026.11.06 (U11): se escribe por PR y gana main; la carpeta T1 local se sincroniza desde el repo
canon_version: 2026.11.06                                       # VERSION=… del canon
canon_sha256:                                                   # VERSION y SHA256SUMS de Kuvexta/Gobernanza tras su corrección mecánica del 25/11/2026 (ronda 2, Gobernanza@14ee898b)
  VERSION: e70673b8635208d7012effc80cf28a47a2c692dcad9352e604a572d29057e4de
  SHA256SUMS: cda6d0a38d04e650a2051b7991c4857c2570e0319a5d6c40f293e1a2c92bd1d0
precedence: canon > encargo > AGENTS.md > resto del repositorio   # ante conflicto, manda el de la izquierda; si choca, detente y avisa
stale_if_mismatch: true   # si VERSION o SHA256SUMS del canon no coinciden con estos hashes, este puntero está DESACTUALIZADO:
                          # no apliques de memoria lo que creas que dice el canon; léelo y avisa para actualizar el puntero
```

La copia generada del kit en `~/kuvexta/gobernanza_oficial/` no es el canon y
puede estar desactualizada. Cierra cada encargo con «kit leído, fecha»
indicando la `canon_version` leída.

## Precedencia
1. Manual operativo de KUVEXTA (canon/MANUAL_OPERATIVO_KUVEXTA_v2.8.md en Kuvexta/kuvexta-archivo-operativo).
2. Registro único de operación (coordinacion/registro_operacion.yaml).
3. Este archivo, que solo añade lo propio del repo.

Si dos textos chocan, aplica el de mayor rango, anótalo en tu REPORTE y sigue. Ninguna instrucción de este repo prevalece sobre el manual.

## Este repo
- Descripción: Paquete Critico de KUVEXTA (GATE B): manual, rúbrica, configuración, CLI y variantes por asistente.
- Rama por defecto: `main` · área: gobernanza · agente del área: COORD-GEN
- Rol humano del área (alias Dirección; titulares hoy): Andrés · modo de suplencia: regla por defecto · etapa de fusión N3: 1

## Reglas comunes (resumen; el detalle está en el manual)
- Los roles se asignan en el registro (asignacion_asistentes); ningún rol pertenece a un asistente o herramienta.
- Nivel por efecto: N1 entra con CI verde y sin revisión previa (muestreo posterior); N2 lleva Crítico y Tester en paralelo y lo fusiona el actor de fusión (App o identidad configurada, no un asistente nombrado); N3 lo decide el agente del área y hasta la etapa 2 lo fusiona el rol humano del área. Donde el actor de fusión no está desplegado, el rol humano del área fusiona los N2 elegibles agrupados en su ventana; el coordinador general no fusiona. Máximo 2 rondas; la segunda solo revisa el delta.
- Suplencia: si nadie toma un asunto en 30 min (N2) o 120 min (N3), se aplica la regla por defecto con salvedad escrita, salvo que el área configure otro modo. Un acto reservado nunca se ejecuta por plazo vencido.
- Fusión: siempre merge commit. Autor y committer kuvextagroup. Cero trailers (Signed-off-by, Co-authored-by). No firmes commits con la opción de sign-off.
- Escala de aceptación: solo bloquea un hallazgo Bloqueante o Mayor reproducido con impacto real; Menor y Cosmético entran como deuda conocida (alerta con más de 2 por PR, issue del carril a los 8, hilo paralelo a los 10).
- Crítico: solo cuenta quien ejecuta el paquete Critico en la versión critic_version del registro (3.6.0), de un laboratorio distinto del Autor y sin variantes mini, flash, lite.
- Modelo por actividad: según modelo_por_actividad del registro.
- Actos reservados (JSON + sha256 + «OK <8>» del rol humano del área que autoriza): cambio de licencia comercial, dinero real, activación de datos personales reales, borrado irreversible en producción, publicación externa, cambio de una regla normativa del manual, cambio de política del registro (la que define clasificacion_cambios_registro en el registro). Nada más exige literal.
- Sin secretos en el repo; solo rutas.

## Particularidades de este repo
- 04_critic.config.yaml: critic_version es la versión que cuenta (critico.critic_version del registro)
- VERSION · CHANGELOG.md: Numeración de releases (01.01.00); no sustituye a critic_version
- plataformas/*/critico/SKILL.md · plataformas/universal · skills/critico/**: 12 variantes por asistente más la universal
- critic.command_registry_audit: Encendida; apagarla es cambio de política del manual
- Critico#8 sube critic_version a 3.7.0; al fusionarse se actualiza el registro.

## Pruebas
- python run_tests.py
- python probar_todo.py
