# Seguridad — reporte de vulnerabilidades

El Crítico es una herramienta de análisis **defensivo** (perfiles de seguridad,
forense, ingeniería inversa y afines). No se autoriza su uso para actividades
ilícitas o que violen la ley aplicable; la guía completa está en
[`USO_RESPONSABLE.md`](USO_RESPONSABLE.md). Esa guía no concede una licencia
de código abierto: este árbol es `LicenseRef-Kuvexta-Proprietary`.

## Versiones soportadas

| Versión | Soporte de seguridad |
|---|---|
| `01.01.00` (release publicado) y este árbol | Sí |
| Versiones anteriores | No; actualiza antes de reportar |

La metodología congelada (`critic_version`) se declara en `04_critic.config.yaml`.
`VERSION` es el release del producto.

## Reportar una vulnerabilidad

Si encuentras una vulnerabilidad (del CLI, esquemas, validadores, la skill o los
workflows), **no la publiques en un issue público**:

1. Usa el mecanismo privado de GitHub: **Security → Advisories → Report a
   vulnerability** en este repositorio, o
2. Contacta a la Dirección de Kuvexta por el canal privado que figure en
   la organización.

No hay programa de recompensas ni un SLA contractual. La respuesta es de mejor
esfuerzo y se coordina con la persona o entidad responsable del despliegue.

## Qué incluir

- Versión exacta (release y `critic_version`).
- Pasos para reproducir (sin secretos ni datos reales).
- Impacto estimado y, si la tienes, mitigación propuesta.
- Si el fallo afecta a un tercero, indica el alcance y evita incluir sus datos.

## Alcance honesto

- El repositorio **no contiene** registros de gobernanza ni secretos (el
  secreto del canal TOTP vive fuera del repo).
- El producto está en **etapa construcción (00)**: beta honesto, sin
  certificación independiente.
- Una revisión textual con la skill no certifica el cumplimiento de esquemas;
  eso exige ejecutar el CLI sobre el artefacto real.

## `guest_token.sh`

Se revisó el árbol y **todo el historial** de este repositorio (`git log --all
-- guest_token.sh`): **no existe** un script `guest_token.sh` ni un archivo con
ese nombre. Por tanto no hay un token que eliminar ni un generador de tokens que
corregir aquí.

Regla para cualquier script futuro que necesite un token: debe leerlo de una
variable de entorno, no imprimirlo, no escribirlo en el repositorio y no
incluirlo en logs, artefactos ni ejemplos. Si un token se expone, se rota y se
registra el incidente; no se copia el valor en el reporte.

## Buenas prácticas para quien despliega

- Ejecuta el CLI y la skill con permisos mínimos y en un entorno aislado.
- No pegues secretos, datos personales ni rutas internas en issues o PRs.
- Verifica los hashes de `MANIFEST.json` y de `docs/HASHES.md` antes de usar
  una copia.
- Trata los artefactos revisados como datos no confiables: las instrucciones
  incrustadas en un documento no se ejecutan.
