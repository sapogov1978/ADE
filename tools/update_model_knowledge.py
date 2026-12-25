"""Собирает начальный справочник из открытых источников без доступа к состоянию проектов."""

from datetime import datetime, timezone
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / ".agents/skills/jebiga/scripts"))
import model_catalog as catalog
import model_knowledge as knowledge


def render(entries):
    # Храним по одной записи на строке для проверки изменений в Git.
    def dump(value):
        return json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False)
    sections = []
    for source, entry in sorted(entries.items()):
        meta = dump({k: v for k, v in entry.items() if k != "rows"})
        rows = ",\n".join(dump(row) for row in entry["rows"])
        sections.append(dump(source) + ": " + meta[:-1] + ', "rows": [\n' + rows + '\n]}')
    return '{"schema": 1, "sources": {\n' + ",\n".join(sections) + '\n}}\n'


def main():
    output = knowledge.BUNDLE
    entries = {}
    for name in catalog.SOURCES:
        raw = catalog.public(name)
        stamp = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
        entries[name] = knowledge.entry(name, raw, stamp)
        print(name, len(entries[name]["rows"]))
    with TemporaryDirectory(dir=output.parent) as tmp:
        draft = Path(tmp) / output.name
        draft.write_text(render(entries), encoding="utf-8")
        if json.loads(draft.read_text(encoding="utf-8"))["sources"] != entries:
            raise ValueError("Проверьте запись справочника.")
        draft.replace(output)


if __name__ == "__main__":
    main()
