import pandas as pd
import time

def metodo_normal(path):
    df = pd.read_csv(path, encoding="utf-8")
    if "Total" not in df.columns:
        df["Total"] = pd.to_numeric(df["Cantidad"], errors='coerce') * pd.to_numeric(df["PrecioUnitario"], errors='coerce')
    return df["Total"].sum(skipna=True)

def metodo_chunks(path, chunksize=5000):
    total = 0.0
    for chunk in pd.read_csv(path, chunksize=chunksize, encoding="utf-8"):
        if "Total" not in chunk.columns:
            chunk["Total"] = pd.to_numeric(chunk["Cantidad"], errors='coerce') * pd.to_numeric(chunk["PrecioUnitario"], errors='coerce')
        total += chunk["Total"].sum(skipna=True)
    return total

def main():
    path = "ventas.csv"
    t0 = time.perf_counter()
    total_normal = metodo_normal(path)
    t1 = time.perf_counter()
    total_chunks = metodo_chunks(path, chunksize=5000)
    t2 = time.perf_counter()

    print(f"Total (método normal): {total_normal}  — tiempo: {t1-t0:.4f}s")
    print(f"Total (chunks): {total_chunks}  — tiempo: {t2-t1:.4f}s")
    print(f"Diferencia absoluta: {abs(total_normal-total_chunks)}")

if __name__ == "__main__":
    main()
