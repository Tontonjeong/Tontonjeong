#!/usr/bin/env python3
"""Incremental public-portfolio audit using only the Python standard library."""

from __future__ import annotations

import hashlib
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
README = ROOT / "README.md"
REGISTRY = ROOT / "portfolio" / "portfolio_registry.yaml"

REQUIRED_PROJECT_FIELDS = {
    "id",
    "name",
    "domain",
    "portfolio_status",
    "profile_visible",
    "repository",
    "github_pages_ko",
    "github_pages_en",
    "notion_page",
    "publication",
    "evidence",
    "validation_status",
    "limitations",
    "last_reviewed",
}

ALLOWED_DOMAINS = {
    "fpga_rtl_dv",
    "radar_biomedical_signal",
    "biomedical_ai_embedded",
    "embedded_edge_vision",
    "defense_systems",
}

ALLOWED_STATUS = {
    "Representative Project",
    "Supporting Project",
    "Coursework / Case Study",
    "Archive Only",
    "Excluded",
    "Embargoed",
}

# Exact restricted phrases are held outside the public repository.
# The scanner compares normalized substring hashes without exposing those names.
RESTRICTED_HASHES = {
    (23, "377d07e27efcb385bd9280f4b9ae0d9283c21efecd560ee40a1a3f6f6473ab82"),
    (6, "c589ba0c14efc9314f697022de18932262bcb2ced04a37bdb87ea8909f882caa"),
    (18, "5b2ee59986bae3d17d51616c9b66b5614f52ce833c7a168e667989d49a8c4e05"),
    (9, "dacf99ef06384462d8cbbb0de861bd8cce5302b1c1f280c3edb59c42f5aa93c9"),
    (7, "d08559dd463ed31123c5a2d66d7da353b62ac679115da7249c391c5d9f27b1a7"),
    (3, "a03b221c6c6eae7122ca51695d456d5222e524889136394944b2f9763b483615"),
    (8, "a239a43a462d0f854179ccb94e17d3cad910a6c2aacdb487ee24135f8e58799a"),
    (7, "42ce8cb0fd5903bfa6a6ff1ac259359e9a578f03d4f52e23470a173e2e64a890"),
    (11, "34d7b3afb03989084d33ea79b4c3fc534e760690e2e26f0c5b5ddf7d3b980cba"),
    (11, "62bfdf0b726cbcc51d7ad57cfd2f03c007306a8a74d477500f92863236d79c13"),
    (17, "a554025e1b38a13f49498f8e7d7f40d4bac98f229c1b287a6c7d91ebaff57899"),
}


def scalar(value: str) -> str | None:
    cleaned = value.strip()
    if cleaned == "null":
        return None
    return cleaned.strip("\"'")


def parse_projects(text: str) -> list[dict[str, str | None]]:
    projects_section = text.split("\nprojects:\n", 1)
    if len(projects_section) != 2:
        raise ValueError("registry is missing projects section")
    projects: list[dict[str, str | None]] = []
    current: dict[str, str | None] | None = None
    for line in projects_section[1].splitlines():
        if line.startswith("  - "):
            if current is not None:
                projects.append(current)
            current = {}
            key, value = line[4:].split(":", 1)
            current[key.strip()] = scalar(value)
        elif current is not None and line.startswith("    ") and ":" in line:
            key, value = line.strip().split(":", 1)
            current[key.strip()] = scalar(value)
    if current is not None:
        projects.append(current)
    return projects


def restricted_scan() -> list[str]:
    issues: list[str] = []
    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts or path.suffix.lower() not in {
            ".md",
            ".yaml",
            ".yml",
            ".py",
            ".json",
        }:
            continue
        normalized = " ".join(path.read_text(encoding="utf-8", errors="ignore").lower().split())
        for length, target_hash in RESTRICTED_HASHES:
            if any(
                hashlib.sha256(normalized[index : index + length].encode()).hexdigest()
                == target_hash
                for index in range(max(0, len(normalized) - length + 1))
            ):
                issues.append(f"{path.relative_to(ROOT)}: restricted phrase detected")
    return issues


def validate_registry(projects: list[dict[str, str | None]], readme: str) -> list[str]:
    issues: list[str] = []
    seen_ids: set[str | None] = set()
    seen_repositories: set[str] = set()
    for project in projects:
        missing = REQUIRED_PROJECT_FIELDS - project.keys()
        if missing:
            issues.append(f"{project.get('id')}: missing fields {sorted(missing)}")
        project_id = project.get("id")
        if project_id in seen_ids:
            issues.append(f"duplicate project id: {project_id}")
        seen_ids.add(project_id)
        if project.get("domain") not in ALLOWED_DOMAINS:
            issues.append(f"{project_id}: invalid domain {project.get('domain')}")
        if project.get("portfolio_status") not in ALLOWED_STATUS:
            issues.append(f"{project_id}: invalid status {project.get('portfolio_status')}")
        repository = project.get("repository")
        if repository:
            if repository in seen_repositories:
                issues.append(f"duplicate repository registration: {repository}")
            seen_repositories.add(repository)
        if project.get("profile_visible") == "true" and str(project.get("name")) not in readme:
            issues.append(f"{project_id}: profile-visible name missing from README")
    return issues


def local_link_scan(readme: str) -> list[str]:
    issues: list[str] = []
    for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", readme):
        if target.startswith(("http://", "https://", "#", "mailto:")):
            continue
        clean = target.split("#", 1)[0]
        if clean and not (README.parent / clean).exists():
            issues.append(f"README missing local link target: {target}")
    return issues


def remote_url_check(projects: list[dict[str, str | None]]) -> list[str]:
    urls = {
        value
        for project in projects
        for key, value in project.items()
        if key in {"repository", "github_pages_ko", "github_pages_en"}
        and value
        and str(value).startswith("https://")
    }
    issues: list[str] = []
    for url in sorted(urls):
        request = urllib.request.Request(str(url), method="HEAD", headers={"User-Agent": "portfolio-audit"})
        try:
            with urllib.request.urlopen(request, timeout=15) as response:
                if response.status >= 400:
                    issues.append(f"remote link HTTP {response.status}: {url}")
        except (urllib.error.URLError, TimeoutError) as error:
            issues.append(f"remote link unavailable: {url} ({error})")
    return issues


def main() -> None:
    registry_text = REGISTRY.read_text(encoding="utf-8")
    readme_text = README.read_text(encoding="utf-8")
    projects = parse_projects(registry_text)
    issues = restricted_scan()
    issues.extend(validate_registry(projects, readme_text))
    issues.extend(local_link_scan(readme_text))

    online = "--online" in sys.argv
    if online:
        issues.extend(remote_url_check(projects))
    else:
        print("MANUAL CHECK REQUIRED: remote GitHub, Pages, and Notion links (--online to check public GitHub URLs)")
        print("MANUAL CHECK REQUIRED: profile status, pinned repositories, Notion sharing, contribution confirmation")

    if issues:
        print("PORTFOLIO_AUDIT=FAIL")
        for issue in issues:
            print(f"- {issue}")
        raise SystemExit(1)

    visible = sum(project.get("profile_visible") == "true" for project in projects)
    print(
        "PORTFOLIO_AUDIT=PASS "
        f"projects={len(projects)} profile_visible={visible} online={online}"
    )


if __name__ == "__main__":
    main()
