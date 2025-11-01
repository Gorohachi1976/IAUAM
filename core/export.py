import pandas as pd

def export_with_logs(input_df: pd.DataFrame, results: list) -> str:
    out_df = input_df.copy()
    logs = []
    authors = []
    for r in results:
        if r is None:
            authors.append("")
            logs.append({"method": "none", "score": 0.0, "notes": "no match"})
        else:
            authors.append(r.get("author", ""))
            logs.append({"method": r.get("method", ""), "score": r.get("score", 0.0), "notes": ""})

    if "autor" in out_df.columns:
        out_df["autor"] = authors
    else:
        out_df.insert(len(out_df.columns), "autor", authors)

    out_path = "resultado_enriquecido.xlsx"
    with pd.ExcelWriter(out_path, engine="openpyxl") as writer:
        out_df.to_excel(writer, index=False, sheet_name="resultado")
        pd.DataFrame(logs).to_excel(writer, index=False, sheet_name="logs")
    return out_path
