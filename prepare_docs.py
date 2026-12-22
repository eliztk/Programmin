
import re
import html
from pathlib import Path
from datetime import date

documents = [
    ("Authentication_Cheat_Sheet.md", "authentication",
     "Authentication Cheat Sheet", "authentication"),

    ("Password_Storage_Cheat_Sheet.md", "password-storage",
     "Password Storage Cheat Sheet", "authentication"),

    ("Session_Management_Cheat_Sheet.md", "session-management",
     "Session Management Cheat Sheet", "sessions"),

    ("SQL_Injection_Prevention_Cheat_Sheet.md", "sql-injection",
     "SQL Injection Prevention Cheat Sheet", "injection"),

    ("Cross_Site_Scripting_Prevention_Cheat_Sheet.md", "xss-prevention",
     "Cross Site Scripting Prevention Cheat Sheet", "injection"),

    ("Input_Validation_Cheat_Sheet.md", "input-validation",
     "Input Validation Cheat Sheet", "validation"),

    ("Logging_Cheat_Sheet.md", "logging",
     "Logging Cheat Sheet", "monitoring"),

    ("LLM_Prompt_Injection_Prevention_Cheat_Sheet.md",
     "llm-prompt-injection",
     "LLM Prompt Injection Prevention Cheat Sheet", "ai"),
]

raw_dir = Path("data/raw")
docs_dir = Path("data/docs")

for filename, slug, title, topic in documents:
    source = raw_dir / filename
    destination = docs_dir / f"{slug}.md"

    text = source.read_text(encoding="utf-8")

    # Видаляємо References та Related Articles,
    # якщо відповідний розділ знаходиться наприкінці документа.
    lines = text.splitlines()
    headings = []

    for i, line in enumerate(lines):
        match = re.match(r"^(#{1,6})\s+(.*)", line)
        if match:
            headings.append((i, len(match.group(1)), match.group(2).strip()))

    cut_at = len(lines)

    for index, (line_no, level, heading) in enumerate(headings):
        if heading.lower() in ("references", "related articles"):
            next_section = [
                item for item in headings[index + 1:]
                if item[1] <= level
            ]

            if not next_section:
                cut_at = line_no
                break

    text = "\n".join(lines[:cut_at])

    # Очищуємо Markdown, не змінюючи блоки коду.
    lines = text.splitlines()
    cleaned_lines = []
    in_code = False

    for line in lines:
        if line.strip().startswith("```"):
            in_code = not in_code
            cleaned_lines.append(line)
            continue

        if not in_code:
            line = re.sub(r"!\[([^\]]*)\]\([^)]+\)", r"\1", line)
            line = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", line)
            line = re.sub(r"<[^>]+>", "", line)
            line = html.unescape(line)

        cleaned_lines.append(line.rstrip())

    text = "\n".join(cleaned_lines).strip()

    metadata = f"""---
title: "{title}"
slug: "{slug}"
url: "https://cheatsheetseries.owasp.org/cheatsheets/{filename.removesuffix('.md')}.html"
source: "OWASP Cheat Sheet Series"
topic: "{topic}"
accessed: "{date.today().isoformat()}"
license: "CC BY-SA 4.0"
---

"""

    destination.write_text(metadata + text + "\n", encoding="utf-8")

    print(f"Підготовлено: {destination}")

print("\nПідготовку документів завершено!")
