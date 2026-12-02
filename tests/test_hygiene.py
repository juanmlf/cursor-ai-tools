"""Validaciones de higiene y privacidad: evita commitear emails reales, secretos o URLs internas."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

from feedback import Issue
from helpers import REPO_ROOT, rel_path

EMAIL_RE = re.compile(
    r"(?<![A-Za-z0-9._%+-])([A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,})(?![A-Za-z0-9._%+-])"
)
ATLASSIAN_URL_RE = re.compile(
    r"(?<![A-Za-z0-9_<{-])([A-Za-z0-9][A-Za-z0-9-]{1,62})\.atlassian\.net\b",
    re.IGNORECASE,
)

PLACEHOLDER_EMAIL_DOMAINS = frozenset(
    {
        "dominio.com",
        "example.com",
        "example.org",
        "example.net",
        "tu-empresa.com",
        "empresa.com",
        "mi-empresa.com",
        "org.com",
        "company.com",
        "acme.com",
        "placeholder.com",
        "users.noreply.github.com",
    }
)

PLACEHOLDER_ATLASSIAN_SUBDOMAINS = frozenset(
    {
        "org",
        "example",
        "empresa",
        "mi-empresa",
        "tu-empresa",
        "tu-org",
        "my-org",
        "your-org",
        "company",
        "acme",
    }
)

SECRET_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("AWS Access Key ID", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    (
        "GitHub token",
        re.compile(r"\b(?:ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|gho_[A-Za-z0-9]{20,}|ghs_[A-Za-z0-9]{20,})\b"),
    ),
    ("Slack token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b")),
    ("Atlassian API token", re.compile(r"\bATATT3x[A-Za-z0-9_-]{20,}\b")),
    ("API key (sk-...)", re.compile(r"\bsk-(?:proj-|ant-)?[A-Za-z0-9_-]{20,}\b")),
    (
        "Clave privada PEM",
        re.compile(r"-----BEGIN (?:RSA |EC |DSA |OPENSSH |PGP )?PRIVATE KEY-----"),
    ),
]

SCANNED_DIRS = ("agents", "rules", "skills")
SCANNED_ROOT_FILES = ("README.md", "CONTRIBUTING.md", "CONTRIBUTING.en.md", "AGENTS.md")
IGNORED_DIR_NAMES = frozenset({"local", ".git", "__pycache__"})
BINARY_EXTENSIONS = frozenset({".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".pdf", ".zip", ".gz", ".tgz"})


def _mask_email(email: str) -> str:
    local, _, domain = email.partition("@")
    if len(local) <= 1:
        masked_local = "*"
    else:
        masked_local = f"{local[0]}***"
    return f"{masked_local}@{domain}"


def _mask_secret(token: str) -> str:
    if len(token) <= 8:
        return "***"
    return f"{token[:4]}…{token[-2:]}"


def _is_ignored_file(path: Path) -> bool:
    name = path.name
    if ".local." in name or name.endswith(".local"):
        return True
    if path.suffix.lower() in BINARY_EXTENSIONS:
        return True
    if any(part in IGNORED_DIR_NAMES for part in path.parts):
        return True
    return False


def discover_hygiene_files(repo_root: Path = REPO_ROOT) -> list[Path]:
    files: list[Path] = []
    for root_name in SCANNED_ROOT_FILES:
        candidate = repo_root / root_name
        if candidate.is_file():
            files.append(candidate)

    bugbot = repo_root / ".cursor" / "BUGBOT.md"
    if bugbot.is_file():
        files.append(bugbot)

    for dir_name in SCANNED_DIRS:
        base = repo_root / dir_name
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*")):
            if not path.is_file():
                continue
            rel_parts = path.relative_to(repo_root).parts
            if any(part in IGNORED_DIR_NAMES for part in rel_parts):
                continue
            if _is_ignored_file(path):
                continue
            files.append(path)
    return files


def scan_file_hygiene(path: Path, *, repo_root: Path = REPO_ROOT) -> list[Issue]:
    issues: list[Issue] = []
    rel = rel_path(path, repo_root)
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return issues

    for line_no, line in enumerate(text.splitlines(), start=1):
        for match in EMAIL_RE.finditer(line):
            email = match.group(1)
            start = match.start(1)
            end = match.end(1)
            # Ignorar placeholders envueltos en <...>
            if start > 0 and end < len(line) and line[start - 1] == "<" and line[end] == ">":
                continue
            domain = email.rsplit("@", 1)[1].lower()
            if domain in PLACEHOLDER_EMAIL_DOMAINS:
                continue
            issues.append(
                Issue(
                    rule_id="pii_email_detected",
                    file=rel,
                    line=line_no,
                    detail=(
                        f"Posible correo personal/real detectado ({_mask_email(email)}). "
                        "Usá un dominio placeholder (p. ej. @dominio.com o @example.com) o un archivo _template."
                    ),
                )
            )

        for label, pattern in SECRET_PATTERNS:
            for match in pattern.finditer(line):
                token = match.group(0)
                issues.append(
                    Issue(
                        rule_id="secret_or_token_detected",
                        file=rel,
                        line=line_no,
                        detail=f"Se detectó patrón de {label} ({_mask_secret(token)}).",
                    )
                )

        for match in ATLASSIAN_URL_RE.finditer(line):
            subdomain = match.group(1).lower()
            if subdomain in PLACEHOLDER_ATLASSIAN_SUBDOMAINS:
                continue
            issues.append(
                Issue(
                    rule_id="org_specific_url_detected",
                    file=rel,
                    line=line_no,
                    detail=(
                        f"Subdominio Atlassian concreto '{subdomain}.atlassian.net'. "
                        "Usá '<ORG>.atlassian.net' en archivos versionados."
                    ),
                )
            )

    return issues


def collect_hygiene_issues(repo_root: Path = REPO_ROOT) -> list[Issue]:
    issues: list[Issue] = []
    for path in discover_hygiene_files(repo_root):
        issues.extend(scan_file_hygiene(path, repo_root=repo_root))
    return issues


class HygieneTests(unittest.TestCase):
    def test_no_pii_secrets_or_org_urls_in_repo(self) -> None:
        issues = collect_hygiene_issues()
        if issues:
            rendered = "\n".join(issue.format_cli() for issue in issues)
            self.fail(f"Se encontraron {len(issues)} problema(s) de privacidad/higiene:\n{rendered}")


if __name__ == "__main__":
    unittest.main()
