# Tests de automation — agents, rules y skills

Suite que corre en cada PR para detectar regresiones en el “contrato” de los artefactos de IA: estructura, inventario y resultados esperados documentados.

## Qué cubre

| Capa | Archivo | Qué falla si… |
|---|---|---|
| Estructura | `test_structure.py` | Falta frontmatter o YAML inválido (ej. `: ` sin comillas), falta `SKILL.md`/`README.md`, carpeta/`name` fuera de `kebab-case` minúscula o desalineados, rutas de recursos con `/` inicial o inexistentes, teams sin rules mínimas |
| Higiene | `test_hygiene.py` | Se detectan correos reales fuera de dominios placeholder, secretos/tokens o URLs concretas `*.atlassian.net` sin `<ORG>` |
| Inventario | `test_inventory.py` + `inventory.json` | Se agrega/borra un agent/skill/rule sin actualizar el snapshot |
| Contratos | `test_contracts.py` + `contracts.json` | Se elimina un fragmento clave del comportamiento (secciones, pasos, reglas) |
| Fixtures | `test_fixtures.py` + `fixtures/**` | Un escenario deja de estar respaldado por el `SKILL.md` |
| Ruleset | `test_ruleset.py` | `protect-main.json` / `CODEOWNERS` se desalinean de la política Admin-approval |
| Feedback CI | `feedback.py` + `test_feedback.py` | Esquema cerrado, sanitización y renderizado de anotaciones, Job Summary y comentario sticky de PR |
| Setup | `test_setup.sh` | `setup.sh` no linkea bien (o linkea `skills/teams` como skill) |

No llama a un LLM: valida que el texto de agents/rules/skills **siga imponiendo** los mismos resultados esperados. Eso es estable en CI y no necesita API keys.

## Cómo correr

Desde la raíz del repo:

```bash
python3 tests/run.py
```

Solo Python:

```bash
python3 tests/run.py --unit-only
```

Solo setup:

```bash
python3 tests/run.py --setup-only
```

Actualizar el inventario tras un alta/baja intencional:

```bash
python3 tests/test_inventory.py --update
```

## Agregar un fixture de resultado esperado

1. Creá `tests/fixtures/<skill>/<caso>/prompt.md` con el input de ejemplo.
2. Creá `expected.json` con `skill` y `skill_must_still_require` (fragmentos que el `SKILL.md` debe seguir conteniendo para garantizar ese resultado).
3. Corré `python3 tests/run.py --unit-only`.

## Extensión futura (evals con LLM)

Cuando haya secretos y presupuesto de API, se puede agregar un job opcional que tome `fixtures/*/prompt.md`, ejecute el skill con un modelo y compare contra un golden file. El contrato estático de esta suite debe seguir siendo el gate obligatorio del PR.
