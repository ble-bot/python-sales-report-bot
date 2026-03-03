# Python Sales Report Bot 🤖📊

![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Status](https://img.shields.io/badge/status-active-success)

An automated tool designed to process sales data from CSV files, generate comprehensive text reports and visual charts, and distribute them via email.

## 🚀 Features
- **Data Cleaning:** Automatically handles missing values and formats numeric columns.
- **Metric Calculation:** Computes total revenue, units sold, and identifies top-performing products.
- **Automated Reporting:** Generates a structured `.txt` report.
- **Data Visualization:** Creates bar charts showing revenue distribution per product.
- **Email Distribution:** Sends reports and charts directly to a configured email address using SMTP.

## 🛠 Tech Stack
- **Python 3.x**
- **Pandas:** Data manipulation and analysis.
- **Matplotlib:** Static chart generation.
- **Python-dotenv:** Environment variable management.
- **Smtplib:** Email delivery service.

## 📋 Project Structure
```text
python-sales-report-bot/
├── data_processor.py    # Data loading and transformation logic
├── email_service.py     # SMTP email configuration and sending
├── report_generator.py  # Report and chart creation
├── main.py              # Application entry point
├── sample_data.csv      # Example dataset
├── .env.example         # Template for environment variables
└── requirements.txt     # Project dependencies
```

## ⚙️ Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/ble-bot/python-sales-report-bot.git
   cd python-sales-report-bot
   ```

2. **Create and activate a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure Environment Variables:**
   Create a `.env` file in the root directory based on `.env.example`:
   ```env
   EMAIL_ADDRESS=your_email@gmail.com
   EMAIL_PASSWORD=your_app_password
   ```

## 📖 Usage
Run the main script to process the default `sample_data.csv`:
```bash
python main.py
```

## 🔮 Future Improvements
- [ ] Support for multiple input formats (Excel, JSON).
- [ ] Integration with cloud storage (S3, Google Drive).
- [ ] Scheduled execution via Cron or Task Scheduler.
- [ ] PDF report generation.

## 📄 License
This project is licensed under the MIT License.
