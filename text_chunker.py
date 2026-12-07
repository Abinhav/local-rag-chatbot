
def split_text(text, chunk_size=500, overlap=100):
    if chunk_size <= 0:
        raise ValueError("Chunk size must be positive")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("Invalid overlap value")

    separators = ["\n\n", "\n", ". ", "? ", "! ", " "]

    def recursive_split(text, separators):
        text = text.strip()

        if not text:
            return []

        if len(text) <= chunk_size:
            return [text]

        if not separators:
            words = text.split()
            chunks = []
            current = ""

            for word in words:
                candidate = (current + " " + word).strip()

                if len(candidate) <= chunk_size:
                    current = candidate
                else:
                    if current:
                        chunks.append(current)
                    current = word

            if current:
                chunks.append(current)

            return chunks

        separator = separators[0]
        parts = text.split(separator)

        if len(parts) == 1:
            return recursive_split(text, separators[1:])

        chunks = []
        current = ""

        for part in parts:
            part = part.strip()

            if not part:
                continue

            candidate = (current + separator + part).strip()

            if len(candidate) <= chunk_size:
                current = candidate
            else:
                if current:
                    chunks.append(current)

                if len(part) > chunk_size:
                    chunks.extend(
                        recursive_split(part, separators[1:])
                    )
                    current = ""
                else:
                    current = part

        if current:
            chunks.append(current)

        return chunks

    raw_chunks = recursive_split(text, separators)

    final_chunks = []

    for index, chunk in enumerate(raw_chunks):
        if index == 0 or overlap == 0:
            final_chunks.append(chunk)
            continue

        previous_words = raw_chunks[index - 1].split()
        overlap_words = []

        for word in reversed(previous_words):
            candidate = " ".join([word] + overlap_words)

            if len(candidate) > overlap:
                break

            overlap_words.insert(0, word)

        # Keep overlap only if the combined chunk fits
        while overlap_words:
            combined = " ".join(overlap_words) + " " + chunk

            if len(combined) <= chunk_size:
                break

            overlap_words.pop(0)

        if overlap_words:
            chunk = " ".join(overlap_words) + " " + chunk

        final_chunks.append(chunk)

    return final_chunks


if __name__ == "__main__":
    sample_text = """
Machine Learning is a branch of Artificial Intelligence.

It allows computers to learn from data without being
explicitly programmed.

Deep Learning is a subset of Machine Learning.
It uses neural networks to identify complex patterns.

Natural Language Processing helps computers understand
human language.
"""

    chunks = split_text(sample_text, chunk_size=100, overlap=20)

    print("Total chunks:", len(chunks))

    for index, chunk in enumerate(chunks, start=1):
        print(f"\nChunk {index}:")
        print(chunk)
        print("Characters:", len(chunk))

        if len(chunk) > 100:
            print("ERROR: Chunk size exceeded!")
