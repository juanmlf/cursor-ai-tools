#!/usr/bin/env python3
"""Esquema cerrado, sanitización y renderizado de feedback automático de CI para PRs.

Este módulo usa únicamente biblioteca estándar de Python para poder ejecutarse
en workflows confiables (`workflow_run` desde `main`) sin instalar dependencias.
"""

from __future__ import annotations

import argparse
import html
import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

COMMENT_MARKER = "<!-- ai-tools-ci-feedback -->"
SCHEMA_VERSION = 1
MAX_ISSUES_RENDERED = 30
MAX_DETAIL_LEN = 240
MAX_FILE_LEN = 200

SAFE_FILE_RE = re.compile(r"^[A-Za-z0-9._/@ -]{1,200}$")
MENTION_RE = re.compile(r"(?<![A-Za-z0-9._%+-])@([A-Za-z0-9](?:[A-Za-z0-9-]{0,38}))")
MD_LINK_RE = re.compile(r"(!?)\[([^\]]*)\]\(([^)]*)\)")


@dataclass(frozen=True)
class RuleSpec:
    title: str
    fix: str


RULE_CATALOG: dict[str, RuleSpec] = {
    "missing_frontmatter": RuleSpec(
        title="Falta frontmatter YAML (`--- ... ---`)",
        fix="Agregá un bloque YAML al inicio del archivo delimitado por `---` con los campos requeridos (`name` y `description`, o `description` y `alwaysApply` en rules).",
    ),
    "invalid_yaml_frontmatter": RuleSpec(
        title="Frontmatter YAML inválido",
        fix='Revisá la sintaxis YAML entre `---`. Si `description` contiene `: ` (dos puntos + espacio), envolvé el valor entre comillas dobles (`"..."`) o usá un bloque multilínea (`>-`).',
    ),
    "missing_required_file": RuleSpec(
        title="Falta un archivo obligatorio",
        fix="Creá el archivo faltante (cada skill requiere `SKILL.md` + `README.md`; cada equipo configurado requiere `project-context.mdc` + `jira-standards.mdc`).",
    ),
    "invalid_kebab_case": RuleSpec(
        title="Nombre fuera de convención `kebab-case` minúscula",
        fix="Usá solo minúsculas, números y guiones (`^[a-z0-9]+(-[a-z0-9]+)*$`) tanto en la carpeta de la skill como en `name` del frontmatter (por ejemplo `calculo-fte` en vez de `calculo-FTE`).",
    ),
    "skill_name_mismatch": RuleSpec(
        title="El campo `name` no coincide con la carpeta de la skill",
        fix="Asegurate de que `name:` en `SKILL.md` sea exactamente igual al nombre de la carpeta que lo contiene.",
    ),
    "empty_frontmatter_field": RuleSpec(
        title="Campo obligatorio o cuerpo vacío",
        fix="Completá los campos obligatorios del frontmatter (`name`, `description`, `alwaysApply` según corresponda) y asegurate de que el archivo tenga contenido debajo del `---`.",
    ),
    "absolute_resource_path": RuleSpec(
        title="Ruta de recurso con `/` inicial",
        fix="Usá rutas relativas a la carpeta de la skill (por ejemplo `resources/tablaEstimacion.txt` en lugar de `/resources/tablaEstimacion.txt`).",
    ),
    "missing_resource_file": RuleSpec(
        title="Archivo de recurso referenciado no encontrado",
        fix="Agregá el archivo en la ruta relativa indicada dentro de la skill, corregí el nombre en `SKILL.md` o documentalo como archivo local/ignorado por git (`_template` / `.local`).",
    ),
    "inventory_out_of_sync": RuleSpec(
        title="`tests/inventory.json` desactualizado",
        fix="Si agregaste, renombraste o eliminaste un agent, skill o rule de forma intencional, ejecutá `python3 tests/test_inventory.py --update` y commiteá `tests/inventory.json`.",
    ),
    "pii_email_detected": RuleSpec(
        title="Posible correo personal/real en archivo versionado",
        fix="Reemplazalo por un placeholder (por ejemplo `correo@dominio.com` o `usuario@example.com`). Si el archivo mapea personas reales, versioná un `_template` y agregá el archivo real a `.gitignore`.",
    ),
    "secret_or_token_detected": RuleSpec(
        title="Posible secreto, token o clave privada detectada",
        fix="Eliminá el secreto del archivo (y rotalo si era real). Guardá credenciales únicamente en archivos locales ignorados por git (`.env`, `*.local.mdc`).",
    ),
    "org_specific_url_detected": RuleSpec(
        title="URL interna de organización (`*.atlassian.net`) sin placeholder",
        fix="Reemplazá el subdominio concreto por `<ORG>.atlassian.net` y documentá el valor real únicamente en `*.local.mdc` (ignorado por git).",
    ),
    "contract_violation": RuleSpec(
        title="Contrato de comportamiento incumplido",
        fix="Restaurá las secciones/fragmentos esperados en el artefacto o actualizá `tests/contracts.json` si el cambio de contrato es intencional.",
    ),
    "fixture_violation": RuleSpec(
        title="Regresión en fixture de skill",
        fix="Verificá que `SKILL.md` siga cubriendo los requisitos de `tests/fixtures/**` o actualizá el fixture si el cambio es intencional.",
    ),
    "ruleset_mismatch": RuleSpec(
        title="Desalineación en ruleset / CODEOWNERS de `main`",
        fix="Mantené `.github/rulesets/protect-main.json`, `.github/CODEOWNERS` y `.github/scripts/apply-protect-main-ruleset.sh` alineados con la política de protección de `main`.",
    ),
    "setup_smoke_failed": RuleSpec(
        title="Falló el smoke test de `setup.sh`",
        fix="Corré `python3 tests/run.py --setup-only` localmente para ver el detalle y asegurate de que `setup.sh` enlace correctamente todos los artefactos sin linkear `skills/teams` ni `skills/local`.",
    ),
    "unexpected_test_failure": RuleSpec(
        title="Error inesperado en la suite de tests",
        fix="Corré `python3 tests/run.py -v` localmente y revisá el log del job en GitHub Actions para ver el traceback completo.",
    ),
}


@dataclass(frozen=True)
class Issue:
    rule_id: str
    file: str
    detail: str
    line: int | None = None

    def to_dict(self) -> dict[str, Any]:
        if self.rule_id not in RULE_CATALOG:
            raise ValueError(f"Unknown rule_id: {self.rule_id!r}")
        item: dict[str, Any] = {
            "rule_id": self.rule_id,
            "file": self.file,
            "detail": self.detail,
        }
        if self.line is not None:
            item["line"] = self.line
        return item

    def format_cli(self) -> str:
        loc = f"{self.file}:{self.line}" if self.line else self.file
        spec = RULE_CATALOG[self.rule_id]
        return f"[{self.rule_id}] {loc}: {self.detail}\n  Cómo arreglarlo: {spec.fix}"


def sanitize_file_path(value: Any) -> str:
    if not isinstance(value, str):
        raise ValueError("Issue 'file' must be a string")
    cleaned = value.strip().replace("\\", "/")
    if not cleaned or len(cleaned) > MAX_FILE_LEN:
        raise ValueError(f"Invalid file path length: {value!r}")
    if ".." in cleaned.split("/") or cleaned.startswith("/"):
        raise ValueError(f"Unsafe file path: {value!r}")
    if not SAFE_FILE_RE.match(cleaned):
        raise ValueError(f"Disallowed characters in file path: {value!r}")
    return cleaned


def sanitize_detail(value: Any) -> str:
    if not isinstance(value, str):
        raise ValueError("Issue 'detail' must be a string")
    # Collapse whitespace/newlines into single spaces and remove control characters.
    cleaned = re.sub(r"[\x00-\x1f\x7f]+", " ", value)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    # Prevent forging comment markers or injecting raw HTML.
    cleaned = cleaned.replace("<!--", "").replace("-->", "")
    cleaned = html.escape(cleaned, quote=False)
    # Neutralize Markdown links/images so untrusted URLs cannot be injected.
    cleaned = MD_LINK_RE.sub(lambda m: f"{m.group(2)} ({m.group(3)})", cleaned)
    # Prevent @mentions from pinging GitHub users/teams.
    cleaned = MENTION_RE.sub(lambda m: f"@\u200b{m.group(1)}", cleaned)
    # Prevent breaking inline formatting or table cells.
    cleaned = cleaned.replace("|", "\\|").replace("`", "'")
    if len(cleaned) > MAX_DETAIL_LEN:
        cleaned = cleaned[: MAX_DETAIL_LEN - 1].rstrip() + "…"
    return cleaned


def build_payload(
    issues: list[Issue],
    *,
    passed: bool,
    pr_number: int | None = None,
) -> dict[str, Any]:
    deduped: list[dict[str, Any]] = []
    seen: set[tuple[str, str, int | None, str]] = set()
    for issue in issues:
        key = (issue.rule_id, issue.file, issue.line, issue.detail)
        if key in seen:
            continue
        seen.add(key)
        deduped.append(issue.to_dict())
    return {
        "schema_version": SCHEMA_VERSION,
        "pr_number": pr_number,
        "passed": bool(passed and len(deduped) == 0),
        "issues": deduped,
    }


def validate_payload(payload: Any) -> dict[str, Any]:
    if not isinstance(payload, dict):
        raise ValueError("Feedback payload must be a JSON object")

    if payload.get("schema_version") != SCHEMA_VERSION:
        raise ValueError(
            f"Unsupported schema_version: {payload.get('schema_version')!r}"
        )

    passed = payload.get("passed")
    if not isinstance(passed, bool):
        raise ValueError("'passed' must be a boolean")

    pr_number = payload.get("pr_number")
    if pr_number is not None:
        if isinstance(pr_number, bool) or not isinstance(pr_number, int) or pr_number <= 0:
            raise ValueError(f"Invalid 'pr_number': {pr_number!r}")

    raw_issues = payload.get("issues")
    if not isinstance(raw_issues, list):
        raise ValueError("'issues' must be a list")

    validated_issues: list[dict[str, Any]] = []
    for item in raw_issues:
        if not isinstance(item, dict):
            raise ValueError("Each issue must be an object")
        rule_id = item.get("rule_id")
        if not isinstance(rule_id, str) or rule_id not in RULE_CATALOG:
            raise ValueError(f"Unknown or disallowed rule_id: {rule_id!r}")
        file_path = sanitize_file_path(item.get("file"))
        detail = sanitize_detail(item.get("detail", ""))
        line = item.get("line")
        if line is not None:
            if isinstance(line, bool) or not isinstance(line, int) or line < 1:
                raise ValueError(f"Invalid 'line': {line!r}")
        validated: dict[str, Any] = {
            "rule_id": rule_id,
            "file": file_path,
            "detail": detail,
        }
        if line is not None:
            validated["line"] = line
        validated_issues.append(validated)

    return {
        "schema_version": SCHEMA_VERSION,
        "pr_number": pr_number,
        "passed": passed and len(validated_issues) == 0,
        "issues": validated_issues,
    }


def _escape_gh_annotation(value: str) -> str:
    return (
        value.replace("%", "%25")
        .replace("\r", "%0D")
        .replace("\n", "%0A")
    )


def render_github_annotations(issues: list[Issue]) -> list[str]:
    lines: list[str] = []
    for issue in issues:
        spec = RULE_CATALOG[issue.rule_id]
        props = [f"file={issue.file}"]
        if issue.line is not None:
            props.append(f"line={issue.line}")
        props.append(f"title={_escape_gh_annotation(spec.title)}")
        body = _escape_gh_annotation(f"{issue.detail} — Fix: {spec.fix}")
        lines.append(f"::error {','.join(props)}::{body}")
    return lines


def _sanitize_run_url(run_url: str | None) -> str | None:
    if not run_url:
        return None
    cleaned = run_url.strip()
    if re.match(r"^https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+/actions/runs/\d+$", cleaned):
        return cleaned
    return None


def render_job_summary(payload: dict[str, Any]) -> str:
    data = validate_payload(payload)
    issues = data["issues"]
    if data["passed"]:
        return (
            "## AI tools tests — Todo OK\n\n"
            "Todos los checks de estructura, YAML, rutas, privacidad, inventario, contratos, fixtures y `setup.sh` pasaron.\n"
        )

    lines = [
        "## AI tools tests — Errores encontrados",
        "",
        f"Se encontraron **{len(issues)}** problema(s) en este PR:",
        "",
        "| Archivo | Regla | Detalle | Cómo arreglarlo |",
        "| --- | --- | --- | --- |",
    ]
    for item in issues[:MAX_ISSUES_RENDERED]:
        spec = RULE_CATALOG[item["rule_id"]]
        loc = f"`{item['file']}:{item['line']}`" if "line" in item else f"`{item['file']}`"
        lines.append(
            f"| {loc} | {spec.title} | {item['detail']} | {spec.fix} |"
        )
    if len(issues) > MAX_ISSUES_RENDERED:
        remaining = len(issues) - MAX_ISSUES_RENDERED
        lines.append(f"\n_…y {remaining} problema(s) más en el log del job._")

    lines.extend(
        [
            "",
            "### Comandos útiles para verificar localmente",
            "",
            "```bash",
            "# Si agregaste/renombraste/quitaste agents, skills o rules:",
            "python3 tests/test_inventory.py --update",
            "",
            "# Correr toda la suite antes de pushear:",
            "python3 tests/run.py -v",
            "```",
            "",
        ]
    )
    return "\n".join(lines)


def render_pr_comment(
    payload: dict[str, Any],
    *,
    run_url: str | None = None,
) -> str:
    data = validate_payload(payload)
    safe_url = _sanitize_run_url(run_url)
    issues = data["issues"]

    if data["passed"]:
        parts = [
            COMMENT_MARKER,
            "### ✅ Checks automáticos de `cursor-ai-tools` en verde",
            "",
            "Todos los checks de estructura, YAML, rutas de recursos, privacidad, inventario, contratos, fixtures y `setup.sh` pasaron correctamente.",
        ]
        if safe_url:
            parts.extend(["", f"[Ver corrida completa en GitHub Actions]({safe_url})"])
        return "\n".join(parts) + "\n"

    parts = [
        COMMENT_MARKER,
        "### ❌ Checks automáticos de `cursor-ai-tools` fallaron",
        "",
        f"Se detectaron **{len(issues)}** problema(s) para corregir antes de mergear:",
        "",
    ]

    for idx, item in enumerate(issues[:MAX_ISSUES_RENDERED], start=1):
        spec = RULE_CATALOG[item["rule_id"]]
        loc = f"`{item['file']}:{item['line']}`" if "line" in item else f"`{item['file']}`"
        parts.append(f"{idx}. **{spec.title}** ({loc})")
        if item["detail"]:
            parts.append(f"   - **Detalle:** {item['detail']}")
        parts.append(f"   - **Cómo arreglarlo:** {spec.fix}")

    if len(issues) > MAX_ISSUES_RENDERED:
        remaining = len(issues) - MAX_ISSUES_RENDERED
        parts.extend(["", f"_…y {remaining} problema(s) más. Revisá el resumen del job para la lista completa._"])

    needs_inventory = any(i["rule_id"] == "inventory_out_of_sync" for i in issues)
    parts.extend(["", "#### Cómo verificar localmente", "", "```bash"])
    if needs_inventory:
        parts.append("python3 tests/test_inventory.py --update")
    parts.append("python3 tests/run.py -v")
    parts.append("```")

    if safe_url:
        parts.extend(["", f"[Ver detalle y resumen completo en GitHub Actions]({safe_url})"])

    return "\n".join(parts) + "\n"


def _cli() -> int:
    parser = argparse.ArgumentParser(
        description="Valida y renderiza feedback de CI de cursor-ai-tools"
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_val = sub.add_parser("validate", help="Valida un archivo pr-feedback.json")
    p_val.add_argument("--input", required=True, type=Path)

    p_ren = sub.add_parser("render", help="Valida y renderiza comentario Markdown para PR")
    p_ren.add_argument("--input", required=True, type=Path)
    p_ren.add_argument("--output", required=True, type=Path)
    p_ren.add_argument("--run-url", default=None)
    p_ren.add_argument("--meta-output", default=None, type=Path)

    args = parser.parse_args()
    raw = json.loads(args.input.read_text(encoding="utf-8"))
    validated = validate_payload(raw)

    if args.cmd == "validate":
        print(f"OK: schema v{validated['schema_version']}, issues={len(validated['issues'])}")
        return 0

    comment = render_pr_comment(validated, run_url=args.run_url)
    args.output.write_text(comment, encoding="utf-8")
    if args.meta_output is not None:
        meta = {
            "pr_number": validated["pr_number"],
            "passed": validated["passed"],
            "issue_count": len(validated["issues"]),
        }
        args.meta_output.write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(_cli())
