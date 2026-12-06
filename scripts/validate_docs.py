"""Validate repository documentation and scan text for common secret indicators."""

from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_SERVICES = {
    "Proxmox VE": ("Host", "IMPLEMENTED"),
    "Cloudflare Tunnel": ("Cloudflare and VM 100", "OPERATIONAL"),
    "Traefik": ("VM 100", "OPERATIONAL"),
    "Authentik": ("Undocumented", "IMPLEMENTED"),
    "Jellyfin": ("CT 102", "OPERATIONAL"),
    "Seerr": ("CT 102", "OPERATIONAL"),
    "Radarr": ("CT 102", "OPERATIONAL"),
    "Sonarr": ("CT 102", "OPERATIONAL"),
    "Prowlarr": ("CT 102", "IMPLEMENTED"),
    "qBittorrent": ("VM 101", "OPERATIONAL"),
    "Navidrome": ("Media stack", "IMPLEMENTED"),
    "Lidarr": ("Media stack", "IMPLEMENTED"),
    "ProxMenux Monitor": ("Proxmox host", "OPERATIONAL"),
}
SECRET = re.compile(
    r"-----BEGIN (?:[A-Z]+ )*PRIVATE KEY-----|"
    r"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{45,}|AKIA[A-Z0-9]{16})\b|"
    r'(?im:^\s*[\w.-]*(?:password|api[_-]?key|token|secret)[\w.-]*\s*[:=]\s*["\x27]?(?!REPLACE_ME\b|EXAMPLE\b)[A-Za-z0-9+/=_-]{16,})'
)
LINK = re.compile(r"\[[^\]\n]*\]\(([^)\s]+)\)")
MERMAID = re.compile(r"^\x60{3}mermaid\s*\n(.*?)^\x60{3}\s*$", re.M | re.S)
INVENTORY = Path("docs/14-reference/services.md")
HISTORICAL = (
    "docs/07-history/",
    "docs/06-architecture-decisions/",
    "docs/08-troubleshooting/",
)
SENSITIVE_IDENTIFIERS = re.compile(
    r"\b(?:192\.168\.|172\.(?:1[6-9]|2\d|3[01])\.|10\.(?!99\.0\.))"
    r"(?:\d{1,3}\.)?\d{1,3}\b"
)


def inspect_mermaid(content):
    lines = content.strip().splitlines()
    return (
        len(lines) > 1
        and lines[0] in {"flowchart LR", "flowchart TD"}
        and all(re.search(r"(?:-->|-\.\->)", line) for line in lines[1:])
        and content.count("[") == content.count("]")
        and content.count('"') % 2 == 0
    )


def main():
    errors = []
    counts = {"Markdown files": 0, "standalone diagrams": 0, "inline diagrams": 0}
    sources = {}
    index_charts = []
    for path in sorted(ROOT.rglob("*")):
        relative = path.relative_to(ROOT)
        if ".git" in relative.parts or "__pycache__" in relative.parts or not path.is_file():
            continue
        if path.suffix.lower() in {".pem", ".key", ".db", ".sqlite", ".pfx"} or (
            path.name.startswith(".env") and path.name != ".env.example"
        ):
            errors.append(f"{relative}: sensitive file type")
        try:
            content = path.read_text(encoding="utf-8")
        except (UnicodeError, OSError):
            errors.append(f"{relative}: unreadable or binary file")
            continue
        if path.name != Path(__file__).name and (SECRET.search(content) or SENSITIVE_IDENTIFIERS.search(content)):
            errors.append(f"{relative}: potential secret or redacted identifier")
        if not content.strip():
            errors.append(f"{relative}: empty file")
        if path.suffix == ".mmd":
            counts["standalone diagrams"] += 1
            sources[content.strip()] = path
            if not inspect_mermaid(content):
                errors.append(f"{relative}: invalid flowchart structure")
        if path.suffix != ".md":
            continue
        counts["Markdown files"] += 1
        for target in LINK.findall(content):
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            destination = (path.parent / unquote(parsed.path)).resolve()
            if not destination.is_relative_to(ROOT) or not destination.exists():
                errors.append(f"{relative}: unresolved link {target}")
        blocks = MERMAID.findall(content)
        counts["inline diagrams"] += len(blocks)
        if content.count("\x60\x60\x60mermaid") != len(blocks) or any(
            not inspect_mermaid(block) for block in blocks
        ):
            errors.append(f"{relative}: invalid or unterminated Mermaid block")
        if relative.as_posix() == "diagrams/README.md":
            index_charts = [block.strip() for block in blocks]
        if re.search(r"\bCleanArr\b", content, re.I) and not relative.as_posix().startswith(HISTORICAL):
            errors.append(f"{relative}: dropped service outside historical documentation")
        if re.search(r"Sonarr[^\n]{0,45}\b(?:unimplemented|planned|not installed|non-functional)\b", content, re.I):
            errors.append(f"{relative}: Sonarr status contradicts current state")
        if re.search(r"^\|\s*Service\s*\|\s*Purpose\s*\|\s*Location\s*\|", content, re.M) and relative != INVENTORY:
            errors.append(f"{relative}: duplicate service inventory")
    if set(index_charts) != set(sources) or len(index_charts) != len(sources):
        errors.append("Diagram index and source files differ")
    inventory = (ROOT / INVENTORY).read_text(encoding="utf-8")
    actual = {}
    for line in inventory.splitlines():
        columns = [cell.strip() for cell in line.strip("|").split("|")]
        if len(columns) == 13 and columns[11].isupper():
            if columns[0] in actual:
                errors.append(f"Duplicate inventory entry: {columns[0]}")
            actual[columns[0]] = (columns[2], columns[11])
    if actual != EXPECTED_SERVICES:
        errors.append("Service inventory differs from the reviewed topology/status baseline")
    diagram_facts = {
        "virtualization-layout.mmd": ("VM 100", "VM 101", "CT 102"),
        "remote-access-flow.mmd": ("HTTP/2", "CT 102 Jellyfin 8096", "CT 102 Seerr 5055"),
        "media-architecture.mmd": ("CT 102 Radarr", "CT 102 Sonarr", "VM 101 qBittorrent"),
        "monitoring-architecture.mmd": ("Proxmox host ProxMenux Monitor 8008",),
    }
    for name, facts in diagram_facts.items():
        chart = (ROOT / "diagrams" / name).read_text(encoding="utf-8")
        if not all(fact in chart for fact in facts):
            errors.append(f"{name}: diagram location or port differs from reviewed baseline")
    if errors:
        print("\n".join(errors))
        return 1
    for label, count in counts.items():
        print(f"{label}: {count}")
    print("Documentation, topology and secret-pattern checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
