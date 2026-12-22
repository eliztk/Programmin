import re
import json
from pathlib import Path

DOCS_DIR = Path("data/docs")
OUTPUT_FILE = Path("data/chunks.json")

CHUNK_SIZE = 1500
OVERLAP = 200



def split_into_chunks(text):
    paragraphs = [
        paragraph.strip()
        for paragraph in text.split("\n\n")
        if paragraph.strip()
    ]

    chunks = []
    current = ""

    for paragraph in paragraphs:
        if len(paragraph) > CHUNK_SIZE:
            if current:
                chunks.append(current.strip())
                current = ""

            start = 0
            while start < len(paragraph):
                chunks.append(
                    paragraph[start:start + CHUNK_SIZE].strip()
                )
                start += CHUNK_SIZE - OVERLAP

            continue

        candidate = (
            current + "\n\n" + paragraph
            if current else paragraph
        )

        if len(candidate) <= CHUNK_SIZE:
            current = candidate
        else:
            if current:
                chunks.append(current.strip())

                overlap_text = current[-OVERLAP:]
            else:
                overlap_text = ""

            if len(overlap_text) + len(paragraph) + 2 <= CHUNK_SIZE:
                current = overlap_text + "\n\n" + paragraph
            else:
                current = paragraph

    if current.strip():
        chunks.append(current.strip())

    return chunks


def process_document(path):
    text = path.read_text(encoding="utf-8")

    metadata_match = re.search(
        r"^---\s*\n(.*?)\n---",
        text,
        re.DOTALL
    )

    if not metadata_match:
        print(f"Пропущено: {path.name}")
        return []

    metadata = {}

    for line in metadata_match.group(1).splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            metadata[key.strip()] = value.strip().strip('"')

    content = text[metadata_match.end():].strip()

    sections = []
    current_section = "Introduction"
    current_text = []

    for line in content.splitlines():
        heading = re.match(r"^#{1,6}\s+(.+)", line)

        if heading:
            if current_text:
                sections.append((
                    current_section,
                    "\n".join(current_text).strip()
                ))

            current_section = heading.group(1).strip()
            current_text = [line]
        else:
            current_text.append(line)

    if current_text:
        sections.append((
            current_section,
            "\n".join(current_text).strip()
        ))

    results = []
    chunk_number = 0

    for section, section_text in sections:
        lines = section_text.splitlines()

        if not "\n".join(lines[1:]).strip():
            continue

        chunks = split_into_chunks(section_text)

        for chunk in chunks:
            results.append({
                "id": f"{metadata['slug']}_{chunk_number}",
                "text": chunk,
                "metadata": {
                    "doc": metadata["slug"],
                    "title": metadata["title"],
                    "section": section,
                    "topic": metadata["topic"],
                    "url": metadata["url"]
                }
            })

            chunk_number += 1

    return results


def main():
    all_chunks = []

    for path in sorted(DOCS_DIR.glob("*.md")):
        chunks = process_document(path)
        all_chunks.extend(chunks)
        print(f"{path.name}: {len(chunks)} фрагментів")

    OUTPUT_FILE.write_text(
        json.dumps(all_chunks, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )

    print(f"\nУсього фрагментів: {len(all_chunks)}")
    print(f"Результат збережено у {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
