## Qué cambia

Describe el alcance y enlaza el issue o la propuesta CAMBIO si aplica.

## Checklist (marca lo cumplido)

- [ ] Firmé mis commits con DCO 1.1 (`git commit -s`); el `Signed-off-by` coincide con la identidad del commit.
- [ ] Acepto el `CODE_OF_CONDUCT.md` (Contributor Covenant 2.1).
- [ ] La contribución se licencia bajo Apache-2.0 (código) y CC BY 4.0 (documentación).
- [ ] No incluí secretos, datos personales, tokens ni rutas internas.
- [ ] Si toqué el congelado, la propuesta CAMBIO está enlazada y autorizada.
- [ ] Batería local en verde: `PYTHONDONTWRITEBYTECODE=1 python3 -B probar_todo.py`.
- [ ] Freeze en verde: `PYTHONDONTWRITEBYTECODE=1 python3 -B scripts/verify_freeze.py`.
- [ ] Guarda en verde: `PYTHONDONTWRITEBYTECODE=1 python3 -B scripts/verificar_release.py`.
- [ ] `docs/HASHES.md` y `CHANGELOG.md` actualizados si toqué documentos.

## Notas honestas

Qué probaste, qué no pudiste probar y por qué. No declares «validado» sin
evidencia; si algo no se ejecutó, dilo.
