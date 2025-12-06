import pandas as pd

def clasificar_total(t):
    try:
        t = float(t)
    except:
        return "Desconocido"
    if t < 50:
        return "Bajo"
    if t < 200:
        return "Medio"
    return "Alto"

def main():
    df = pd.read_csv("ventas.csv", encoding="utf-8")
    # Asegurar Total
    if "Total" not in df.columns:
        df["Total"] = pd.to_numeric(df["Cantidad"], errors='coerce') * pd.to_numeric(df["PrecioUnitario"], errors='coerce')

    # Impuesto: ejemplo 15% sobre el total
    df["Impuesto"] = df["Total"] * 0.15
    df["Total_Final"] = df["Total"] + df["Impuesto"]
    df["Clasificacion"] = df["Total_Final"].apply(clasificar_total)

    print(df[["Cliente","Producto","Total","Impuesto","Total_Final","Clasificacion"]].head(8))
    df.to_csv("ventas_totales_clasificados_ej05.csv", index=False, encoding="utf-8")
    print("Guardado en 'ventas_totales_clasificados_ej05.csv'")

if __name__ == "__main__":
    main()
