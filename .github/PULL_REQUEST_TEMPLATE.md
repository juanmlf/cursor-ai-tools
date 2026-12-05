## Resumen

<!-- Describí brevemente qué agrega o cambia este PR y para qué sirve. -->

## Checklist antes de pedir review

- [ ] **Estructura (si agregás o editás una skill):** incluye `SKILL.md` + `README.md`, y tanto la carpeta como `name:` en el frontmatter están en `kebab-case` minúscula y coinciden exactamente.
- [ ] **Frontmatter YAML válido:** `description` está entre comillas dobles (`"..."`) o bloque multilínea (`>-`) si contiene `: `.
- [ ] **Rutas relativas:** cualquier recurso interno referenciado en `SKILL.md` usa ruta relativa (`resources/...`, `reference.md`, sin `/` inicial) y el archivo existe (o está documentado como local/gitignored).
- [ ] **Sin datos privados ni secretos:** sin correos personales reales, IDs/URLs internas de Jira/Slack (`*.atlassian.net` debe usar `<ORG>.atlassian.net`), tokens ni datos de personas. Usá placeholders o archivos `_template` + `.gitignore`.
- [ ] **Inventario y tests en verde:** si agregaste, renombraste o quitaste agents/skills/rules, corriste `python3 tests/test_inventory.py --update` y validaste con `python3 tests/run.py -v`.
