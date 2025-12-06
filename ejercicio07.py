import pandas as pd

def main():
    df = pd.read_csv("ventas.csv", encoding="utf-8")
    # Normalizar columna cliente a mayúsculas para búsqueda insensible
    df["Cliente_busqueda"] = df["Cliente"].astype(str).str.upper()

    texto = input("Ingrese texto a buscar en Cliente (insensible a mayúsc/min): ").strip().upper()
    if texto == "":
        print("Texto vacío. Saliendo.")
        return

    coincidencias = df[df["Cliente_busqueda"].str.contains(texto, na=False)]
    if coincidencias.empty:
        print("No se encontraron coincidencias.")
    else:
        print(f"Se encontraron {len(coincidencias)} coincidencias:")
        print(coincidencias[["Fecha","Cliente","Producto","Total"]].head(50))

    coincidencias.to_csv("ventas_busqueda_cliente_ej07.csv", index=False, encoding="utf-8")
    print("Resultados guardados en 'ventas_busqueda_cliente_ej07.csv'")

if __name__ == "__main__":
    main()
