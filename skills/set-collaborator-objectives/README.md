# `set-collaborator-objectives`

**Tipo:** skill global, pensada para el rol Engineering Manager.

## Instalación

Solo esta skill, en Cursor y para todos tus proyectos:

```bash
npx skills@latest add juanmlf/cursor-ai-tools --skill set-collaborator-objectives -g -a cursor
```

Antes de correr `skills add` o `skills update` sobre una instalación existente, copiá los archivos de Skill Matrix a `~/.agent-skills-data/set-collaborator-objectives/skill-matrix/`. El CLI borra lo que haya dentro de la carpeta de la skill, y esta versión no puede proteger las copias que ya están ahí. No pisa un archivo que ya exista en el destino.

Con `-g` (carpeta de la skill: `~/.agents/skills/set-collaborator-objectives/`):

```bash
mkdir -p ~/.agent-skills-data/set-collaborator-objectives/skill-matrix
for f in jr ssr sr tl em; do
  src=~/.agents/skills/set-collaborator-objectives/skill-matrix/$f.md
  dest=~/.agent-skills-data/set-collaborator-objectives/skill-matrix/$f.md
  [ -e "$dest" ] || [ ! -e "$src" ] || cp "$src" "$dest"
done
```

En una instalación de proyecto la carpeta es `.agents/skills/set-collaborator-objectives/` o la carpeta equivalente de la herramienta:

```bash
mkdir -p ~/.agent-skills-data/set-collaborator-objectives/skill-matrix
for f in jr ssr sr tl em; do
  src=.agents/skills/set-collaborator-objectives/skill-matrix/$f.md
  dest=~/.agent-skills-data/set-collaborator-objectives/skill-matrix/$f.md
  [ -e "$dest" ] || [ ! -e "$src" ] || cp "$src" "$dest"
done
```

Esa instalación copia la carpeta de la skill. Esta skill lee `rules/`; esas rules siguen necesitando `./setup.sh` o esos archivos instalados de otra forma. La instalación completa del repo (agentes, rules y contexto de equipo) es `./setup.sh`; ver el [README principal](../../README.md).

## Para qué sirve

Acompaña al EM en la definición de objetivos individuales de un colaborador: los alinea con los KRs del squad, los objetivos de la Vertical (área) y los objetivos personales del EM que puedan cascadear, toma en cuenta la historia del colaborador y su Skill Matrix, y propone 2–3 objetivos en un formato de 5 campos listo para cargar en la plataforma de objetivos de la organización.

## Cuándo se activa

Cuando pedís setear objetivos de un colaborador, armar su performance plan, cascadear tus objetivos al equipo, o mencionás Skill Matrix, KRs aplicados a una persona o el formulario "Agregar objetivo".

## Requisitos

Toda esta información es de tu organización. La skill la lee de archivos locales o te la pide. `docs/` y `reports/` en este repo están ignorados; en otro proyecto depende de su `.gitignore`, y la skill lo chequea antes de escribir:

| Insumo | Dónde vive |
|---|---|
| KRs del squad | `rules/teams/<equipo>/krs-roadmap.mdc` (o su `.local.mdc`) |
| Objetivos de Vertical | `docs/objetivos-vertical-<año>.md` |
| Objetivos personales del EM | `docs/objetivos-personales-em-<año>.md` |
| Skill Matrix por seniority | Marco de carrera de tu organización, un archivo por nivel. Se copia de `skill-matrix/_template.md` a `~/.agent-skills-data/set-collaborator-objectives/skill-matrix/{jr,ssr,sr,tl,em}.md` |

## Paso a paso

1. **KRs del squad:** los lee de la rule del equipo o te los pide, y confirmás cuáles aplican.
2. **Objetivos de Vertical:** los presenta y confirma que sigan vigentes.
3. **Objetivos personales del EM:** pregunta si alguno cascadea al colaborador (ej. un objetivo de observabilidad del EM puede bajar como objetivo de dashboards).
4. **Historia del colaborador:** pide feedbacks u objetivos previos para dar continuidad (no bloqueante).
5. **Seniority y Skill Matrix:** carga solo la matriz del seniority del colaborador.
6. **Propuestas:** primero indaga contexto adicional (qué reforzar, en qué proyecto tendrá protagonismo) y después genera 2–3 objetivos trazados a un KR, a la Vertical o a una cascada, con Métrica, Meta y Período. Itera hasta tu aprobación.
7. **Cierre:** muestra por objetivo un bloque único con la trazabilidad ("Métricas impulsadas") y los 5 campos para copiar; ofrece guardar el registro del ciclo.

## Qué genera

Bloques de objetivos listos para pegar en el formulario y, si querés, un registro en `reports/objetivos-colaboradores/<colaborador>-<periodo>.md` (este repo lo ignora; en otro proyecto depende de su `.gitignore` y la skill lo chequea), que después usa `track-collaborator-objectives`.

## Límites

- No inventa KRs, objetivos, feedback, seniority ni metas.
- No carga nada en la plataforma de objetivos: esa carga la hacés vos.
- No fuerza cascadas que no tengan relación real con el colaborador.
