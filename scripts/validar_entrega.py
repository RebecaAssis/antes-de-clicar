"""Validação estrutural dos documentos do projeto, sem dependências externas."""
import argparse
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
PRD = "docs/produto/prd.md"
LEAN = "docs/produto/lean-canvas.md"
DISCOVERY = "docs/produto/discovery.md"
CANVAS = "docs/produto/ai-canvas.md"
MOSCOW = "docs/produto/moscow.md"
STORIES = "docs/specs/historias-usuario.md"
BASE = ["README.md", "AGENTS.md", PRD, LEAN, "docs/produto/hipotese.md",
        "docs/diario/checkpoint-01.md"]
# Caminhos adotados pelo projeto para os artefatos da disciplina.
CURRENT = [DISCOVERY, CANVAS, MOSCOW, STORIES, "docs/produto/evidencias-iniciais.md",
           "docs/diario/checkpoint-02.md", ".github/pull_request_template.md"]
TOKEN = r"\b(?:RF\d+|RNF\d+|CA\d+|HU\d+|MVP-\d+|EVD-\d+)\b"


def check_traceability(docs, errors):
    definitions = [
        (PRD, r"^\| ((?:RF|RNF)\d+)\b"),
        (DISCOVERY, r"^### (EVD-\d+)\b"),
        (MOSCOW, r"^\| (MVP-\d+)\b"),
        (STORIES, r"^## (HU\d+)\b"),
        (STORIES, r"^- \*\*(CA\d+)\*\*"),
    ]
    known = set()
    for name, pattern in definitions:
        found = re.findall(pattern, docs[name], re.M)
        if not found or len(found) != len(set(found)):
            errors.append(f"{name}: conjunto de identificadores ausente ou repetido ({pattern})")
        known.update(found)

    for name, content in docs.items():
        if name == "docs/diario/checkpoint-01.md":
            continue
        for token in sorted(set(re.findall(TOKEN, content)) - known):
            errors.append(f"{name}: referência sem definição: {token}")

    matrix = {line.split()[1]: line for line in docs[PRD].splitlines()
              if re.match(r"^\| HU\d+ ", line)}
    priorities = {line.split()[1]: line for line in docs[MOSCOW].splitlines()
                  if re.match(r"^\| MVP-\d+ ", line)}
    covered = set()
    for story in re.split(r"(?m)^## (?=HU\d+\b)", docs[STORIES])[1:]:
        identifier = story.split()[0]
        links = set(re.findall(TOKEN, story))
        covered.update(links)
        if links != set(re.findall(TOKEN, matrix.get(identifier, ""))):
            errors.append(f"{identifier}: vínculos diferentes na história e na matriz do PRD")
        for priority in links:
            if priority.startswith("MVP-") and identifier not in re.findall(TOKEN, priorities.get(priority, "")):
                errors.append(f"{identifier}: vínculo ausente em {priority}")
        if not re.search(r"(?m)^Como .+, quero .+, para .+\.$", story):
            errors.append(f"{identifier}: história incompleta")
        criteria = [line for line in story.splitlines() if line.startswith("- **CA")]
        if not criteria or any(not re.search(r" — Dado .+, quando .+, então .+", line)
                               for line in criteria):
            errors.append(f"{identifier}: critério Dado/Quando/Então incompleto")
    for token in sorted(known - covered):
        if token.startswith(("RF", "RNF")):
            errors.append(f"{token}: requisito sem história na matriz")


def validate(checkpoint):
    errors = []
    docs = {}
    for name in BASE + (CURRENT if checkpoint == "02" else []):
        path = ROOT / name
        content = path.read_text(encoding="utf-8") if path.is_file() else ""
        docs[name] = content
        if not content.strip():
            errors.append(f"Arquivo ausente ou vazio: {name}")
        for target in re.findall(r"(?<!\\)\[[^\]\n]+\]\(([^)\n]+)\)", content):
            if "://" in target or target.startswith("#"):
                continue
            if not (path.parent / target.split("#")[0]).exists():
                errors.append(f"{name}: destino local inexistente: {target}")
    if re.search(r"PREENCHER_[A-Z_]+", docs["README.md"]):
        errors.append("README.md: identificação incompleta")
    sections = [(PRD, 6), (LEAN, 9)]
    if checkpoint == "02":
        sections.append((CANVAS, 7))
        check_traceability(docs, errors)
        for priority in ("Must have", "Should have", "Could have", "Won’t have this time"):
            if priority not in docs[MOSCOW]:
                errors.append(f"MoSCoW: categoria ausente: {priority}")
        for block in re.split(r"(?m)^### (?=EVD-\d+)", docs[DISCOVERY])[1:]:
            if "](https://" not in block.split("\n## ")[0]:
                errors.append(f"{block.split()[0]}: ficha sem fonte vinculada")
    for name, number in sections:
        for index in range(1, number + 1):
            if not re.search(rf"^## {index}\. ", docs[name], re.M):
                errors.append(f"{name}: seção {index} ausente")
    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checkpoint", choices=("01", "02"), default="01")
    checkpoint = parser.parse_args().checkpoint
    problems = validate(checkpoint)
    if problems:
        print("\n".join(f"- {problem}" for problem in problems))
        raise SystemExit(1)
    print(f"Checkpoint {checkpoint}: estrutura documental OK.")
