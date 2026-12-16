def chunk_text(text, chunk_size=500, overlap=100):
    """Split text into chunks of about chunk_size characters, cutting on word
    boundaries. Each chunk repeats the last ~overlap characters of the previous one."""
    words = text.split()
    chunks, current, tail = [], [], []
    length = 0
    for word in words:
        current.append(word)
        length += len(word) + 1
        if length >= chunk_size:
            chunks.append(" ".join(current))
            tail, tail_len = [], 0
            for w in reversed(current):
                if tail_len >= overlap:
                    break
                tail.insert(0, w)
                tail_len += len(w) + 1
            current, length = list(tail), tail_len  # copy, so tail stays overlap-only
    if current and (not chunks or len(current) > len(tail)):
        chunks.append(" ".join(current))
    return chunks