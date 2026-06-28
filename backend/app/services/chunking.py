from dataclasses import dataclass


@dataclass(frozen=True)
class Chunk:
    section_name: str
    chunk_index: int
    text: str


def chunk_text(section_name: str, text: str, max_chars: int = 1200) -> list[Chunk]:
    normalized = " ".join(text.split())
    if not normalized:
        return []

    chunks: list[Chunk] = []
    start = 0
    chunk_index = 0

    while start < len(normalized):
        end = min(start + max_chars, len(normalized))
        chunk = normalized[start:end].strip()
        if chunk:
            chunks.append(
                Chunk(section_name=section_name, chunk_index=chunk_index, text=chunk)
            )
            chunk_index += 1
        start = end

    return chunks
