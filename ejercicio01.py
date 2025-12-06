import pandas as pd

def main():
    try:
        df = pd.read_csv("ventas.csv", encoding="utf-8")
    except FileNotFoundError:
        print("Error: no se encontró 'ventas.csv' en el directorio actual.")
        return
    except Exception as e:
        print("Error al leer 'ventas.csv':", e)
        return

    print("Registros iniciales:", len(df))

    # Mostrar cabeceras para comprobar nombres de columnas (ayuda para detectar KeyError)
    print("\nColumnas detectadas en ventas.csv:", list(df.columns))

    # Detectar nulos por columna
    print("\nValores nulos por columna:\n", df.isnull().sum())

    # Eliminar filas con nulos en columnas clave
    # Ajusta los nombres si tu CSV usa otra forma (ej. 'Precio_Unitario')
    columnas_clave = ["Fecha", "Cliente", "Producto", "Cantidad", "PrecioUnitario"]
    # verificar que las columnas existan
    columnas_existentes = [c for c in columnas_clave if c in df.columns]
    faltantes = set(columnas_clave) - set(columnas_existentes)
    if faltantes:
        print(f"\nAdvertencia: las siguientes columnas clave NO existen en el CSV: {faltantes}")
        print("Se usarán solo las columnas existentes para eliminar nulos.")
    df_clean = df.dropna(subset=columnas_existentes)

    # Eliminar duplicados completos
    before = len(df_clean)
    df_clean = df_clean.drop_duplicates()
    after = len(df_clean)

    print(f"\nRegistros después de eliminar nulos y duplicados: {after} (eliminados {before-after})")

    # Guardar resultado opcional 
    try:
        df_clean.to_csv("ventas_limpias_ej01.csv", index=False, encoding="utf-8")
        print("Archivo 'ventas_limpias_ej01.csv' guardado.")
    except Exception as e:
        print("Error al guardar 'ventas_limpias_ej01.csv':", e)

if __name__ == "__main__":
    main()
