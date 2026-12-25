"""Собрать граф JEBIGA по содержимому индекса Git без локальных данных задач."""

import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import tomllib


OUTPUTS = ("graph.json", "graph.html", "GRAPH_REPORT.md", "manifest.json")
SKILL = Path(".agents/skills/jebiga")


def snapshot(root):
    files = subprocess.check_output(["git", "ls-files", "-z"]).split(b"\0")
    selected = []
    for raw in filter(None, files):
        path = Path(os.fsdecode(raw))
        if (set(path.parts) & {".ade", ".jebiga", ".rms-memory", "secrets"} or
                path.name.startswith(".env") or ".sqlite" in path.name or
                path.suffix in {".key", ".pem"} or path.is_relative_to("docs/review")):
            sys.exit(f"Исключите локальные данные из индекса Git — {path}")
        if path.is_relative_to("graphify-out"):
            if path.parent != Path("graphify-out") or path.name not in (*OUTPUTS, "README.md"):
                sys.exit(f"Исключите локальный файл Graphify из индекса Git — {path}")
            continue
        selected.append(raw)
    subprocess.run(["git", "checkout-index", "--prefix", str(root) + "/", "--stdin", "-z"],
                   input=b"\0".join(selected) + b"\0", check=True)


def add_catalog(root):
    """Добавить роли TOML и области интервью, которые отсутствуют в графе кода."""
    path = root / "graphify-out/graph.json"
    graph = json.loads(path.read_text(encoding="utf-8"))
    functions = {(n["source_file"], n["label"]): n["id"] for n in graph["nodes"]}

    def link(file, label, module, function):
        source = str(module)
        parent = functions[source, function]
        relative = str(file.relative_to(root))
        node = "jebiga_catalog:" + relative
        graph["nodes"].append(dict(id=node, label=label, source_file=relative,
                                   file_type="document", source_location="L1"))
        graph["links"].append(dict(source=parent, target=node, relation="reads",
                                   source_file=source, confidence="EXTRACTED",
                                   confidence_score=1.0, weight=1.0))
        return node

    def connect(source, target, relation, file):
        graph["links"].append(dict(source=source, target=target, relation=relation,
                                   source_file=str(file.relative_to(root)), confidence="EXTRACTED",
                                   confidence_score=1.0, weight=1.0))

    core = SKILL / "scripts/jebiga.py"
    roles = {}
    for file in sorted((root / "roles").rglob("*.toml")):
        role = tomllib.loads(file.read_text(encoding="utf-8"))
        roles[role["name"]] = link(file, role["name"], core, "profiles()")
    topics = {}
    components = root / "components"
    for file in sorted((root / "expertise").rglob("*.toml")) + sorted(components.rglob("*.expertise")):
        topic = tomllib.loads(file.read_text(encoding="utf-8"))
        node = topics[file] = link(file, file.stem, core, "agent_brief()")
        for name in topic["instructions"]:
            if name not in roles:
                sys.exit(f"В экспертизе {file.stem} не найдена роль {name}.")
            connect(node, roles[name], "supports", file)
    for file in sorted(components.rglob("*.methodology")):
        item = tomllib.loads(file.read_text(encoding="utf-8"))
        topics[file] = link(file, item["title"], SKILL / "scripts/policy/governance.py", "method()")
    parts = {file.parent.name: (link(file, file.parent.name, SKILL / "scripts/policy/compose.py",
                                      "describe()"), file) for file in sorted(components.glob("*/component.toml"))}
    for node, file in parts.values():
        part = tomllib.loads(file.read_text(encoding="utf-8"))
        for name in part.get("needs", []):
            connect(node, parts[name][0], "uses", file)
        for name in part.get("optional_needs", []):
            connect(node, parts[name][0], "conditionally_uses", file)
        for name in part.get("requires", []):
            connect(node, roles[name], "requires", file)
        if "audit" in part:
            connect(node, roles[part["audit"]["role"]], "requires", file)
        for method in part.get("methods", []):
            if method.endswith((".expertise", ".methodology")):
                connect(node, topics[file.parent / method], "uses", file)
        for group in part.get("optional_methods", {}).values():
            for method in group:
                if method.endswith(".methodology"):
                    connect(node, topics[file.parent / method], "offers", file)
    for file in sorted((components / "publications").glob("*.publication")):
        link(file, file.name, SKILL / "scripts/policy/publications.py", "template()")
    tool = Path("components/interview/tools/interview.py")
    refs = components / "interview/methods/interview"
    link(refs / "coverage.json", "core", tool, "method()")
    for file in sorted((refs / "profiles").glob("*.json")):
        profile = json.loads(file.read_text(encoding="utf-8"))
        link(file, f"{file.stem} — {profile['use']}", tool, "read_profile()")
    path.write_text(json.dumps(graph, ensure_ascii=False), encoding="utf-8")


def build(root, test):
    snapshot(root)
    # Хук Git передаёт путь к индексу. Тестовые репозитории работают независимо.
    local = subprocess.check_output(["git", "rev-parse", "--local-env-vars"], text=True).splitlines()
    env = {k: v for k, v in os.environ.items() if k not in local and k != "JEBIGA_HOME"}

    def run(*args):
        subprocess.run(args, cwd=root, env=env, check=True)

    if test:
        run(sys.executable, "-m", "unittest", "discover", "-s", "tests")
    run("graphify", "extract", ".", "--code-only")
    run("graphify", "update", ".")
    add_catalog(root)
    run("graphify", "cluster-only", ".")
    target = Path("graphify-out")
    target.mkdir(exist_ok=True)
    for name in OUTPUTS:
        data = (root / target / name).read_bytes()
        if os.fsencode(root.parent) in data or os.fsencode(Path.home()) in data:
            sys.exit(f"Graphify включил локальный путь в {name}.")
        if target.is_symlink() or (target / name).is_symlink():
            sys.exit("Проверьте символические ссылки в graphify-out.")
        (target / name).write_bytes(data)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--test", action="store_true", help="Проверить код перед сборкой.")
    args = parser.parse_args()
    if subprocess.check_output(["graphify", "--version"], text=True).strip() != "graphify 0.9.96":
        sys.exit("Для графа JEBIGA установите graphifyy==0.9.96.")
    with tempfile.TemporaryDirectory() as tmp:
        build(Path(tmp).resolve() / "JEBIGA", args.test)
