import pandas as pd

def main():
    chunksize = 5000
    dfs = []
    for chunk in pd.read_csv("ventas.csv", chunksize=chunksize, encoding="utf-8"):
        dfs.append(chunk)
    if not dfs:
        print("No se leyeron chunks.")
        return
    df_concatenado = pd.concat(dfs, ignore_index=True)
    print("DataFrame resultante (primeras filas):")
    print(df_concatenado.head())
    print(f"Total registros concatenados: {len(df_concatenado)}")
    df_concatenado.to_csv("ventas_concatenadas_ej12.csv", index=False, encoding="utf-8")
    print("Guardado en 'ventas_concatenadas_ej12.csv'")

if __name__ == "__main__":
    main()
