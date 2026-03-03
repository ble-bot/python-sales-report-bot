import pandas as pd

def load_and_clean_data(file_path: str) -> pd.DataFrame:
    """
    Carga los datos desde un archivo CSV y realiza una limpieza inicial.
    
    Args:
        file_path (str): Ruta al archivo CSV con los datos de ventas.
        
    Returns:
        pd.DataFrame: DataFrame de pandas con los datos limpios.
    """
    # Leer el archivo CSV
    df = pd.read_csv(file_path)

    # Eliminar filas que estén completamente vacías
    df.dropna(how="all", inplace=True)

    # Limpiar espacios en blanco en los nombres de las columnas
    df.columns = df.columns.str.strip()

    # Limpiar espacios en blanco en la columna 'product'
    df["product"] = df["product"].str.strip()

    # Asegurar que las columnas numéricas tengan el tipo de dato correcto
    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")

    # Eliminar filas donde falten datos esenciales
    df.dropna(subset=["product", "price", "quantity"], inplace=True)

    # Filtrar solo valores positivos para precio y cantidad
    df = df[(df["price"] > 0) & (df["quantity"] > 0)]

    return df


def process_data(df: pd.DataFrame) -> dict:
    """
    Procesa el DataFrame para calcular métricas clave de ventas.
    
    Args:
        df (pd.DataFrame): DataFrame con los datos limpios.
        
    Returns:
        dict: Diccionario con el resumen de ingresos, ventas y productos destacados.
    """
    # Calcular los ingresos por cada fila (precio * cantidad)
    df["revenue"] = df["price"] * df["quantity"]

    # Calcular métricas totales
    total_revenue = df["revenue"].sum()
    total_sales = df["quantity"].sum()

    # Agrupar por producto para obtener totales por cada uno
    grouped = df.groupby("product").agg(
        total_quantity=("quantity", "sum"), total_revenue=("revenue", "sum")
    )

    # Identificar el producto más vendido y el que generó más ingresos
    most_sold_product = grouped["total_quantity"].idxmax()
    top_revenue_product = grouped["total_revenue"].idxmax()

    return {
        "total_revenue": total_revenue,
        "total_sales": total_sales,
        "most_sold_product": most_sold_product,
        "top_revenue_product": top_revenue_product,
        "grouped_data": grouped,
    }
