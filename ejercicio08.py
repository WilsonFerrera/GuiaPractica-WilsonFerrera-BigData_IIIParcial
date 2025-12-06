import pandas as pd

# Función de normalización simple
def norm(t):
    return str(t).strip().lower()

def main():
    df = pd.read_csv("ventas.csv", encoding="utf-8")

    # Convertir Total a numérico
    df["Total"] = pd.to_numeric(df["Total"], errors="coerce")

    # Parámetros reales del filtro
    min_total = 200
    max_total = 2000
    producto_especifico = "Mouse inalámbrico"
    clientes_lista = ["María López", "Carlos Pérez"]

    # Normalizamos columnas relevantes
    df["Producto_norm"] = df["Producto"].apply(norm)
    df["Cliente_norm"] = df["Cliente"].apply(norm)

    prod_norm = norm(producto_especifico)
    clientes_norm = [norm(c) for c in clientes_lista]

    # Filtro real con datos que sí existen
    mask = (
        df["Total"].between(min_total, max_total) &
        (df["Producto_norm"] == prod_norm) &
        (df["Cliente_norm"].isin(clientes_norm))
    )

    resultado = df[mask]

    print(f"Registros encontrados: {len(resultado)}\n")
    print(resultado[["Fecha", "Cliente", "Producto", "Total"]])

    # Guardar CSV si hay coincidencias
    if len(resultado) > 0:
        resultado.to_csv("ventas_filtrado_multiple_ej08.csv", index=False, encoding="utf-8")
        print("\nArchivo 'ventas_filtrado_multiple_ej08.csv' generado correctamente.")
    else:
        print("\nNo se generó archivo porque no hubo coincidencias.")

if __name__ == "__main__":
    main()
