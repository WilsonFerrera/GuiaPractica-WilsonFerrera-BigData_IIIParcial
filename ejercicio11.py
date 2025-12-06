import pandas as pd

def main():
    chunksize = 5000
    agregados = {}  # producto -> total acumulado
    for chunk in pd.read_csv("ventas.csv", chunksize=chunksize, encoding="utf-8"):
        if "Total" not in chunk.columns:
            chunk["Total"] = pd.to_numeric(chunk["Cantidad"], errors='coerce') * pd.to_numeric(chunk["PrecioUnitario"], errors='coerce')
        grouped = chunk.groupby(chunk["Producto"].astype(str).str.strip().str.title())["Total"].sum()
        for producto, total in grouped.items():
            agregados[producto] = agregados.get(producto, 0.0) + float(total)

    # Convertir a DataFrame ordenado
    resumen = pd.DataFrame(list(agregados.items()), columns=["Producto","Total_Ventas"]).sort_values("Total_Ventas", ascending=False)
    print(resumen.head(20))
    resumen.to_csv("resumen_producto_distribuido_ej11.csv", index=False, encoding="utf-8")
    print("Guardado en 'resumen_producto_distribuido_ej11.csv'")

if __name__ == "__main__":
    main()
