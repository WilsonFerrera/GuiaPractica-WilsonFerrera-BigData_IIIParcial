import pandas as pd

def main():
    df = pd.read_csv("ventas.csv", encoding="utf-8")

    # Mostrar algunos valores antes
    print("Antes (primeros 5 Clientes):")
    print(df["Cliente"].head(5).tolist())
    print("Antes (primeros 5 Productos):")
    print(df["Producto"].head(5).tolist())

    # Normalizar: Cliente -> Title Case, Producto -> Title Case (o MAYUS si prefieres)
    df["Cliente_antes"] = df["Cliente"]
    df["Producto_antes"] = df["Producto"]

    df["Cliente"] = df["Cliente"].astype(str).str.strip().str.title()
    df["Producto"] = df["Producto"].astype(str).str.strip().str.title()

    print("\nDespués (primeros 5 Clientes):")
    print(df["Cliente"].head(5).tolist())
    print("Después (primeros 5 Productos):")
    print(df["Producto"].head(5).tolist())

    df.head(5).to_csv("ventas_normalizadas_ej02_preview.csv", index=False, encoding="utf-8")
    print("\nGuardado preview en 'ventas_normalizadas_ej02_preview.csv'")

if __name__ == "__main__":
    main()
