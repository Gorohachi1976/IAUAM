from rapidfuzz import fuzz
from .normalize import normalize_text

def lookup_fuzzy(title, artist, ref_df, threshold=92):
    t = normalize_text(title)
    a = normalize_text(artist)

    choices = (
        ref_df[["title_norm", "artist_norm", "author", "iswc", "publisher"]]
        .drop_duplicates()
        .values.tolist()
    )
    best = None
    best_score = 0
    for row in choices:
        t2, a2, author, iswc, publisher = row
        score = (fuzz.ratio(t, t2) * 0.6) + (fuzz.ratio(a, a2) * 0.4)
        if score > best_score:
            best_score = score
            best = {"author": author, "iswc": iswc, "publisher": publisher, "method": "rule", "score": score/100.0}
    if best and best_score >= threshold:
        return best
    return None

def llm_author_guess(title: str, artist: str):
    """Simula una inferencia de LLM. En producción, integrar API real y validar resultados."""
    a_norm = normalize_text(artist)
    if "feat" in a_norm:
        author = artist.split("feat.")[0].strip()
        return {"author": author, "iswc": None, "publisher": None, "method": "llm", "score": 0.6}
    return None
