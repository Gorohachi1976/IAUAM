import pandas as pd
from .normalize import normalize_text

class ReferenceCatalog:
    def __init__(self, path_csv: str = "data/reference_catalog.csv"):
        self.df = pd.read_csv(path_csv)
        # Esperado: columns [title, artist, author, iswc, publisher]
        for col in ["title", "artist"]:
            self.df[f"{col}_norm"] = self.df[col].map(normalize_text)

    def lookup_exact(self, title: str, artist: str):
        t = normalize_text(title)
        a = normalize_text(artist)
        hits = self.df[(self.df["title_norm"] == t) & (self.df["artist_norm"] == a)]
        if len(hits):
            row = hits.iloc[0]
            return {
                "author": row["author"],
                "iswc": row.get("iswc", None),
                "publisher": row.get("publisher", None),
                "method": "exact",
                "score": 1.0,
            }
        return None
