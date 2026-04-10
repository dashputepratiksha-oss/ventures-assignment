def sliding_window(text, window_size = 500, overlap = 100):
    chunks = []
    start = 0

    while start < len(text):
        chunks.append(text[start:start + window_size])
        start += (window_size - overlap)
    return chunks