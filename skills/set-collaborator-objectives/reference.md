# Set Collaborator Objectives — Reference

Material de soporte de `SKILL.md`. Contiene dónde viven los objetivos de Vertical, el template verbatim del formulario de carga, y un ejemplo completo del flujo.

---

## 1. Objetivos de Vertical

Los objetivos de Vertical (área/organización) cambian por ciclo y son internos de cada organización. Viven en `docs/objetivos-vertical-<año>.md`. Este repo ignora `docs/`; en otro proyecto depende de su `.gitignore`, y la skill lo chequea antes de escribir (ver `SKILL.md`). Formato sugerido:

```markdown
# Objetivos de Vertical — <año>

> Fuente: <quién los definió / link al documento oficial>. Vigencia: <ciclo>.

a) <objetivo medible, ej. "Aumentar X% la productividad del ciclo de desarrollo sobre el baseline del año anterior">
b) <objetivo medible>
```

Confirmar con el usuario si lo que hay en el archivo sigue vigente antes de usarlo en el Paso 2 del workflow.

---

## 2. Template verbatim del formulario "Agregar objetivo"

Cada objetivo generado debe poder pegarse tal cual en este formulario. Respetar exactamente estos 5 campos, en este orden, con estos valores permitidos:

```markdown
### Objetivo N — <nombre corto de referencia interna>

**Nombre del Indicador a Evaluar:** <máx. 250 caracteres>

**Breve descripción del indicador:** <1-2 líneas>

**Métricas a evaluar:** <Porcentaje | Numérico | Selección simple>

**Meta:** <valor concreto, coherente con la métrica elegida>

**Período o Frecuencia:** <Mensual | Bimestral | Trimestral | Cuatrimestral | Semestral | Anual>
```

Reglas de consistencia entre `Métricas a evaluar` y `Meta`:
- **Porcentaje** → la meta se expresa como `%` (ej. `≥95%`, `Reducción del 20%`).
- **Numérico** → la meta es un número concreto con su unidad (ej. `≤ 3 incidentes`, `12 PRs revisados/mes`).
- **Selección simple** → la meta es un estado/checkbox cumplido o no (ej. `Certificación completada`, `Runbook publicado y aprobado`).

---

## 3. Ejemplo completo de objetivo generado

Contexto: colaborador Ssr, squad de plataforma mobile, KR de squad "2.5 Garantizar cobertura de tests (80–85%)", objetivo de Vertical (a) productividad end-to-end.

```markdown
### Objetivo 1 — Cobertura de tests en módulos propios

**Nombre del Indicador a Evaluar:** % de cobertura de tests unitarios en los módulos que el colaborador mantiene como owner principal

**Breve descripción del indicador:** Mide el avance de cobertura de tests unitarios sobre los módulos bajo su ownership, alineado al KR 2.5 del squad (Defect Escape Rate).

**Métricas a evaluar:** Porcentaje

**Meta:** ≥80% de cobertura al cierre del período

**Período o Frecuencia:** Trimestral
```

---

## 4. Anti-patrones

| Anti-patrón | Por qué evitarlo |
|---|---|
| Objetivo sin ligazón a ningún KR de squad ni objetivo de Vertical | Pierde trazabilidad estratégica; el colaborador no puede explicar "para qué" sirve su objetivo. |
| Meta sin número ("mejorar la calidad") | No es medible ni cerrable al final del período. Forzar siempre un valor concreto en `Meta`. |
| Copiar el mismo objetivo para todo el squad sin ajustar por seniority | El Skill Matrix existe justamente para diferenciar expectativas por seniority — un objetivo Jr no debe verse igual que uno Sr. |
| Mezclar frecuencia del objetivo individual con la cadencia de reporte del squad sin confirmarlo | Si el squad reporta trimestral pero el objetivo es más natural en cadencia mensual (o viceversa), preguntar antes de asumir. |
| Generar y enviar los 2-3 objetivos sin mostrar el borrador completo primero | Igual que en Jira/tickets: siempre mostrar el borrador y esperar aprobación explícita del EM antes de dar el paso final. |

---

## 5. Fuentes de Skill Matrix disponibles

| Seniority | Archivo |
|---|---|
| Jr Engineer | `~/.agent-skills-data/set-collaborator-objectives/skill-matrix/jr.md` |
| Ssr Engineer | `~/.agent-skills-data/set-collaborator-objectives/skill-matrix/ssr.md` |
| Sr Engineer | `~/.agent-skills-data/set-collaborator-objectives/skill-matrix/sr.md` |
| Technical Lead | `~/.agent-skills-data/set-collaborator-objectives/skill-matrix/tl.md` |
| Engineering Manager | `~/.agent-skills-data/set-collaborator-objectives/skill-matrix/em.md` |

Estos archivos son el marco de carrera de **tu** organización: se crean a partir de `skill-matrix/_template.md` en `~/.agent-skills-data/set-collaborator-objectives/skill-matrix/`. `~` es el home del usuario: expandilo a ruta absoluta. Si hay una copia en la ubicación anterior (`skill-matrix/` dentro de la carpeta de la skill), seguir la búsqueda de `SKILL.md`. Si faltan, pedir al usuario el documento de carrera y ofrecer convertirlo al template, guardándolo en la carpeta nueva.

Si el colaborador tiene un seniority/rol no cubierto por esta lista (ej. Expert, roles de otra disciplina), preguntar al usuario qué matriz usar como referencia más cercana, o pedir que la aporte.

---

## 6. Objetivos personales del EM — señales para cascadear

En el Paso 3 se preguntan los objetivos personales del EM (los que le asignó su propio manager). No todos cascadean, pero ciertas señales típicamente sí bajan a nivel colaborador:

| Señal en el objetivo del EM | Qué buscar/proponer en los colaboradores |
|---|---|
| Medición / observabilidad de "sus productos" o del squad | Objetivo de métricas, logs o dashboards en el/los colaborador/es dueños de esos productos. |
| Delegación de responsabilidades (tickets, ceremonias, decisiones técnicas) | Objetivo de ownership/autonomía en quien recibe la responsabilidad delegada (ej. Tech Lead redactando el 100% de los tickets técnicos del backlog). |
| Adopción cross-squad de soluciones lideradas por el equipo | Objetivo de visibilidad/adopción en el colaborador que construyó la solución candidata (demo, documentación, seguimiento de adopción por otros squads). |
| Estandarización o automatización de procesos (ej. frameworks, IA aplicada a gestión) | Objetivo de piloto/adopción de la nueva herramienta o framework en uno o más colaboradores. |

**Ejemplo de cruce:** si el EM tiene el objetivo personal "lograr que ≥3 soluciones del squad se presenten formalmente a otros equipos y ≥2 sean adoptadas por otros squads", y un colaborador construyó una pieza de plataforma reutilizable (ej. un SDK interno), un objetivo natural de cascada para ese colaborador es dar una demo formal de esa pieza y hacer seguimiento de su adopción — contribuye directamente al objetivo del EM y es, a la vez, un objetivo de crecimiento genuino para el colaborador (visibilidad, comunicación técnica).

**Regla:** si ningún objetivo personal del EM se relaciona con el colaborador en curso, no forzar la cascada — dejarlo explícito ("objetivos personales del EM revisados — sin cascada aplicable a este colaborador") y seguir solo con KRs de squad + Vertical.

---

## 7. Formato del bloque de cierre por objetivo (Paso 7 — Cierre)

En el cierre, cada objetivo se presenta como **un único bloque** que combina la trazabilidad ("Métricas impulsadas") con el template obligatorio del formulario (sección 2) — **no** como dos presentaciones separadas (primero el bloque final, después una tabla o bloque de trazabilidad aparte), y **no** como una tabla ancha con una columna por fuente, ni como un párrafo que combine varias citas con "/":

```markdown
### Objetivo N — <nombre del objetivo>

**Métricas impulsadas:**
- Key Metrics `<equipo>`: <KR(s) de squad y/o objetivo(s) de Vertical que traza, en forma abreviada>
- Feedback `<año>`: <qué brecha de una evaluación de desempeño/potencial cierra> (omitir la línea si no aplica)
- Skill Matrix `<Seniority>`: "<cita textual — una línea por cada cita, nunca combinar dos citas en la misma línea con "/">
- Contexto: <aclaración adicional: por qué este enfoque, qué se evita mezclar, cómo se mide en la práctica> (omitir la línea si no aplica)

**Nombre del Indicador a Evaluar:** <máx. 250 caracteres>

**Breve descripción del indicador:** <1-2 líneas>

**Métricas a evaluar:** <Porcentaje | Numérico | Selección simple>

**Meta:** <valor concreto>

**Período o Frecuencia:** <Mensual | Bimestral | Trimestral | Cuatrimestral | Semestral | Anual>
```

Si un objetivo no viene de un KR/Vertical sino de la cascada de un objetivo personal del EM, o es horizontal a todo un seniority, esa aclaración va en la línea `Key Metrics` (ej. `Objetivo Horizontal para todo el equipo con Seniority Sr — cascada del objetivo personal del EM "Liderazgo Sostenible"`).

Nunca inventar una línea si no hay contenido real para ella — omitirla en vez de forzarla. Los campos desde `Nombre del Indicador a Evaluar` hasta `Período o Frecuencia` son exactamente los mismos 5 campos obligatorios de la sección 2 — `Métricas impulsadas` es material adicional de trazabilidad que se agrega arriba, no un reemplazo de ningún campo del template.
