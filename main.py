"""
Script Principal de Auto_report
Este archivo coordina el flujo completo:
1. Cargar y limpiar datos de ventas.
2. Procesar los datos para obtener métricas clave.
3. Generar un reporte en texto y un gráfico estadístico.
4. Enviar el reporte y el gráfico por correo electrónico.
"""

from data_processor import load_and_clean_data, process_data
from report_generator import generate_report, generate_chart
from email_service import send_email
import os

def main():
    # 1. Configuración de archivos
    csv_file = "sample_data.csv"
    report_file = "sales_report.txt"
    chart_file = "sales_chart.png"

    # Verificar si el archivo CSV existe
    if not os.path.exists(csv_file):
        print(f"❌ Error: El archivo '{csv_file}' no existe.")
        return

    print(f"🚀 Iniciando proceso de generación de reporte para: {csv_file}")

    try:
        # 2. Cargar y limpiar los datos
        df_limpio = load_and_clean_data(csv_file)
        
        # 3. Procesar los datos
        resultados = process_data(df_limpio)
        
        # 4. Generar el reporte de texto
        generate_report(resultados, report_file)
        
        # 5. Generar el gráfico (usando los datos agrupados obtenidos en el paso 3)
        generate_chart(resultados['grouped_data'])
        
        # 6. Enviar por correo electrónico
        # (Asegúrate de configurar el archivo .env con tus credenciales)
        send_email(
            subject=f"Reporte Automático de Ventas - {os.path.basename(csv_file)}",
            body="Hola, se adjunta el resumen de ventas generado automáticamente por el sistema.",
            attachments=[report_file, chart_file]
        )
        
        print("\n✨ Proceso completado exitosamente.")

    except Exception as e:
        print(f"❌ Ocurrió un error inesperado durante el proceso: {e}")

if __name__ == "__main__":
    main()
