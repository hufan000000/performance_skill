"""Validate the repository's shared plugin packaging without client dependencies."""

import json
import re
from pathlib import Path


def validate(root: Path) -> None:
    root = root.resolve()

    def read_json(relative: str) -> dict:
        return json.loads((root / relative).read_text(encoding="utf-8"))

    codex = read_json(".codex-plugin/plugin.json")
    claude = read_json(".claude-plugin/plugin.json")
    for key in ("name", "version", "description"):
        assert codex[key] == claude[key], f"Plugin manifests disagree: {key}"
    assert codex["name"] == "heterogeneous-optimize"
    assert re.fullmatch(r"\d+\.\d+\.\d+", codex["version"])
    assert codex["skills"] == "./skills/"

    def local_path(relative: str) -> Path:
        assert relative.startswith("./"), f"Expected ./ path: {relative}"
        path = (root / relative).resolve()
        assert path.is_relative_to(root), f"Path escapes package: {relative}"
        assert path.exists(), f"Missing package path: {relative}"
        return path

    assert local_path(codex["skills"]).is_dir()
    catalogs = [read_json(path) for path in (
        ".agents/plugins/marketplace.json", ".claude-plugin/marketplace.json"
    )]
    assert catalogs[0]["name"] == catalogs[1]["name"] == "heterogeneous-optimize-marketplace"
    assert catalogs[1]["owner"]["name"]
    for catalog in catalogs:
        assert len(catalog["plugins"]) == 1
        entry = catalog["plugins"][0]
        assert entry["name"] == codex["name"]
        source = entry["source"]
        if isinstance(source, dict):
            assert source["source"] == "local"
            source = source["path"]
        assert local_path(source) == root, "Shared plugin must resolve to repository root"
    policy = catalogs[0]["plugins"][0]["policy"]
    assert policy["installation"] == "AVAILABLE"
    assert policy["authentication"] in ("ON_INSTALL", "ON_USE")

    skill = root / "skills" / codex["name"] / "SKILL.md"
    text = skill.read_text(encoding="utf-8")
    assert text.startswith("---\n"), "Missing skill frontmatter"
    frontmatter = text.split("---", 2)[1]
    assert re.search(r"^name: heterogeneous-optimize$", frontmatter, re.M)
    assert re.search(r"^description: .+", frontmatter, re.M)
    registry = read_json("skills/heterogeneous-optimize/assets/templates/index.json")
    assert registry["schema_version"] == 1
    assert isinstance(registry["templates"], list)

    documents = [root / "README.md", root / "INSTALLATION-VERIFICATION.md"]
    documents.extend((root / "skills").rglob("*.md"))
    for document in documents:
        text = document.read_text(encoding="utf-8")
        assert not re.search(r"[\u3400-\u9fff]", text), f"Non-English text: {document}"
        assert len(re.findall(r"^```", text, re.M)) % 2 == 0, f"Unclosed fence: {document}"
        for target in re.findall(r"\]\(([^)]+)\)", text):
            if "://" in target or target.startswith("#"):
                continue
            path = (document.parent / target.split("#", 1)[0]).resolve()
            assert path.is_relative_to(root), f"Link escapes package: {document}: {target}"
            assert path.exists(), f"Broken link: {document}: {target}"


if __name__ == "__main__":
    validate(Path(__file__).resolve().parents[1])
    print("Plugin packaging checks passed.")
