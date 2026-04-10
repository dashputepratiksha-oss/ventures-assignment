def summarize_chunk(chunk):
    return chunk[:100] + "..."

def assign_category(chunk):
    if "AI" in chunk:
        return "Technology"
    return "General"

def extract_keywords(chunk):
    return chunk.split()[:5]

def build_pyramid(chunks):
    pyramid = []

    for chunk in chunks:
        pyramid.append({
            "raw": chunk,
            "summary": summarize_chunk(chunk),
            "category": assign_category(chunk),
            "keywords": extract_keywords(chunk)
        })

    return pyramid