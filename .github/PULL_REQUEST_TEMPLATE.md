## Qué cambia

Describe el alcance y enlaza el issue o la propuesta CAMBIO si aplica.

## Checklist (marca lo cumplido)

- [ ] Acepto el `CODE_OF_CONDUCT.md` (Contributor Covenant 2.1).
- [ ] No relicencio el proyecto bajo Apache-2.0, MIT, CC BY 4.0 ni CC BY-SA 4.0. La licencia de este árbol es `LicenseRef-Kuvexta-Proprietary`.
- [ ] No incluí secretos, datos personales, tokens ni rutas internas.
- [ ] No firmé con DCO (`git commit -s`): este repositorio no usa esa certificación.
- [ ] Si toqué el congelado, la propuesta CAMBIO está enlazada y autorizada.
- [ ] Batería local en verde: `PYTHONDONTWRITEBYTECODE=1 python3 -B probar_todo.py`.
- [ ] Freeze en verde: `PYTHONDONTWRITEBYTECODE=1 python3 -B scripts/verify_freeze.py`.
- [ ] Guarda en verde: `PYTHONDONTWRITEBYTECODE=1 python3 -B scripts/verificar_release.py`.
- [ ] `docs/HASHES.md` y `CHANGELOG.md` actualizados si toqué documentos del registro.

## Notas honestas

Qué probaste, qué no pudiste probar y por qué. No declares «validado» sin
evidencia; si algo no se ejecutó, dilo.
