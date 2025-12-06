import pandas as pd
import re
import os

def sanitize_windows_filename(name, max_len=200):
    # Quitar caracteres inválidos en Windows <>:"/\|?* y recortar
    if not isinstance(name, str):
        name = str(name)
    # reemplazar espacios múltiples por uno
    name = name.strip()
    name = re.sub(r'[<>:"/\\|?*\n\r\t]+', '_', name)
    name = re.sub(r'\s+', ' ', name)
    name = name[:max_len]
    return name

def main():
    df = pd.read_csv("ventas.csv", encoding="utf-8")
    if "Total" not in df.columns:
        df["Total"] = pd.to_numeric(df["Cantidad"], errors='coerce') * pd.to_numeric(df["PrecioUnitario"], errors='coerce')

    # Resumen por producto
    resumen_producto = df.groupby(df["Producto"].astype(str).str.strip().str.title())["Total"].sum().reset_index()
    resumen_producto.columns = ["Producto","Total_Ventas"]
    resumen_producto = resumen_producto.sort_values("Total_Ventas", ascending=False)

    # Resumen por cliente
    resumen_cliente = df.groupby(df["Cliente"].astype(str).str.strip().str.title())["Total"].sum().reset_index()
    resumen_cliente.columns = ["Cliente","Total_Compras"]
    resumen_cliente = resumen_cliente.sort_values("Total_Compras", ascending=False)

    resumen_producto.to_csv("resumen_ventas_por_producto_ej15.csv", index=False, encoding="utf-8")
    resumen_cliente.to_csv("resumen_compras_por_cliente_ej15.csv", index=False, encoding="utf-8")
    print("Resúmenes globales guardados.")

    # Exportar archivos por partición de producto (carpeta)
    output_dir = "particiones_por_producto"
    os.makedirs(output_dir, exist_ok=True)

    productos = df["Producto"].astype(str).str.strip().str.title().unique()
    for prod in productos:
        df_prod = df[df["Producto"].astype(str).str.strip().str.title() == prod]
        safe_name = sanitize_windows_filename(prod)
        filename = os.path.join(output_dir, f"ventas_{safe_name}.csv")
        # Evitar archivos vacíos
        if len(df_prod) == 0:
            continue
        df_prod.to_csv(filename, index=False, encoding="utf-8")
    print(f"Particiones por producto guardadas en carpeta '{output_dir}'")

if __name__ == "__main__":
    main()
