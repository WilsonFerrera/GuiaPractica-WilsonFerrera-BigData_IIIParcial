import pandas as pd

def main():
    chunksize = 5000  # ajustar según memoria
    total_registros = 0
    for chunk in pd.read_csv("ventas.csv", chunksize=chunksize, encoding="utf-8"):
        total_registros += len(chunk)
        # (Opcional) procesar chunk aquí
    print(f"Total de registros procesados por chunks (chunksize={chunksize}): {total_registros}")

if __name__ == "__main__":
    main()
