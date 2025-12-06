import pandas as pd

def main():
    chunksize = 5000
    total_acumulado = 0.0
    chunk_index = 0
    for chunk in pd.read_csv("ventas.csv", chunksize=chunksize, encoding="utf-8"):
        chunk_index += 1
        if "Total" not in chunk.columns:
            chunk["Total"] = pd.to_numeric(chunk["Cantidad"], errors='coerce') * pd.to_numeric(chunk["PrecioUnitario"], errors='coerce')
        subtotal = pd.to_numeric(chunk["Total"], errors='coerce').sum(skipna=True)
        print(f"Chunk {chunk_index}: subtotal = {subtotal}")
        total_acumulado += subtotal
    print(f"Total global acumulado: {total_acumulado}")

if __name__ == "__main__":
    main()
