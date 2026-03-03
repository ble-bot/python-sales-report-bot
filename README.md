# Bot de Reporte de Ventas en Python 🤖📊

![Versión de Python](https://img.shields.io/badge/python-3.8%2B-blue)
![Licencia](https://img.shields.io/badge/licencia-MIT-green)
![Estado](https://img.shields.io/badge/estado-activo-success)

Una herramienta automatizada diseñada para procesar datos de ventas desde archivos CSV, generar reportes de texto detallados, gráficas visuales y distribuirlos vía correo electrónico.

## 🚀 Características
- **Limpieza de Datos:** Maneja automáticamente valores faltantes y formatea columnas numéricas.
- **Cálculo de Métricas:** Calcula ingresos totales, unidades vendidas e identifica los productos con mejor rendimiento.
- **Reportes Automatizados:** Genera un reporte estructurado en formato `.txt`.
- **Visualización de Datos:** Crea gráficos de barras que muestran la distribución de ingresos por producto.
- **Distribución por Correo:** Envía reportes y gráficas directamente a una dirección configurada mediante SMTP.

## 🛠 Tecnologías Utilizadas
- **Python 3.x**
- **Pandas:** Manipulación y análisis de datos.
- **Matplotlib:** Generación de gráficas estáticas.
- **Python-dotenv:** Gestión de variables de entorno.
- **Smtplib:** Servicio de envío de correos electrónicos.

## 📋 Estructura del Proyecto
```text
python-sales-report-bot/
├── data_processor.py    # Lógica de carga y transformación de datos
├── email_service.py     # Configuración y envío de correos SMTP
├── report_generator.py  # Creación de reportes y gráficas
├── main.py              # Punto de entrada de la aplicación
├── sample_data.csv      # Conjunto de datos de ejemplo
├── .env.example         # Plantilla para variables de entorno
└── requirements.txt     # Dependencias del proyecto
```

## ⚙️ Instalación

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/ble-bot/python-sales-report-bot.git
   cd python-sales-report-bot
   ```

2. **Crear y activar un entorno virtual (opcional pero recomendado):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configurar Variables de Entorno:**
   Crea un archivo `.env` en el directorio raíz basado en `.env.example`:
   ```env
   EMAIL_ADDRESS=tu_correo@gmail.com
   EMAIL_PASSWORD=tu_contraseña_de_aplicacion
   ```

## 📖 Uso
Ejecuta el script principal para procesar el archivo `sample_data.csv` por defecto:
```bash
python main.py
```

## 🔮 Mejoras Futuras
- [ ] Soporte para múltiples formatos de entrada (Excel, JSON).
- [ ] Integración con almacenamiento en la nube (S3, Google Drive).
- [ ] Ejecución programada mediante Cron o Programador de Tareas.
- [ ] Generación de reportes en PDF.

## 📄 Licencia
Este proyecto está bajo la Licencia MIT.
