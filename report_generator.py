from datetime import datetime
import matplotlib.pyplot as plt

def generate_report(results: dict, output_file: str = "sales_report.txt"):
    """
    Genera un archivo de texto con el resumen de las métricas de ventas.
    
    Args:
        results (dict): Datos procesados por la función process_data.
        output_file (str): Nombre del archivo de reporte generado.
    """
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Contenido del reporte en formato texto
    report_content = f"""
========================================
       REPORTE AUTOMATIZADO DE VENTAS
========================================
Generado el: {now}
----------------------------------------

INGRESOS TOTALES:       ${results['total_revenue']:,.2f}
UNIDADES VENDIDAS:      {results['total_sales']}

PRODUCTO MÁS VENDIDO:   {results['most_sold_product']}
PRODUCTO TOP INGRESOS:  {results['top_revenue_product']}

----------------------------------------
Fin del Reporte
========================================
"""

    # Guardar el contenido en el archivo de texto
    with open(output_file, "w", encoding="utf-8") as file:
        file.write(report_content)

    print(f"✅ Reporte generado correctamente: {output_file}")


def generate_chart(grouped_data):
    """
    Genera un gráfico de barras mostrando ingresos por producto.
    
    Args:
        grouped_data (pd.DataFrame): Datos agrupados por producto.
    """
    products = grouped_data.index
    revenues = grouped_data["total_revenue"]

    # Crear la figura para el gráfico
    plt.figure(figsize=(10, 6))
    plt.bar(products, revenues, color='skyblue')
    plt.xticks(rotation=45, ha='right')
    plt.title("Ingresos Totales por Producto")
    plt.xlabel("Productos")
    plt.ylabel("Ingresos ($)")
    plt.tight_layout()
    
    # Guardar la imagen del gráfico
    plt.savefig("sales_chart.png")
    plt.close()

    print("📊 Gráfico generado correctamente: sales_chart.png")
