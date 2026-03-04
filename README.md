# ♻️ Bank Sampah Digital - Instagram Analytics Dashboard

An interactive and comprehensive Instagram Analytics Dashboard built with Streamlit. This project serves as the Annual Report 2025 for **Bank Sampah Digital** by **Kelompok 3**, designed to transform raw social media data into actionable creative and strategic insights.

## 🌟 Features

The dashboard is divided into two primary analytical engines and several supporting modules to provide a holistic view of content performance:

* **🏠 Overview:** High-level KPIs, funnel conversion rates (Engagement -> Profile Visit -> Website Tap), and audience awareness distribution.
* **🎯 Strategic Engine (Business Intelligence):** Identifies "High Impact" viral content, analyzes median engagement by post type/theme, and maps out a Content Opportunity Matrix.
* **🎨 Creative Engine:** Analyzes caption length versus engagement, extracts key performance topics, and provides concrete design, layout, and copywriting guidelines.
* **📈 Content Performance:** A granular, filterable data table with time-series trend analysis and a correlation heatmap for deeper metric exploration.
* **💡 Recommendations:** Actionable strategic advice, creative optimization cycles, and a KPI tracking framework for 2026.
* **📅 Content Calendar:** A dynamic monthly planning template and weekly performance breakdown to ensure consistent growth.

## 🛠️ Tech Stack

* **Python 3.x**
* **Streamlit:** For building the interactive web interface.
* **Pandas & NumPy:** For data manipulation and metric calculations.
* **Plotly (Express & Graph Objects):** For interactive, high-quality data visualizations.
* **Matplotlib & Seaborn:** For supplementary plotting capabilities.

## 🚀 Getting Started

### Prerequisites

Make sure you have Python installed. You can install the required dependencies using pip:

```bash
pip install streamlit pandas numpy matplotlib seaborn plotly
```

### Running the App

1. Clone this repository:
   ```bash
   git clone [https://github.com/yourusername/bsd-instagram-analytics.git](https://github.com/yourusername/bsd-instagram-analytics.git)
   cd bsd-instagram-analytics
   ```
2. Run the Streamlit application:
   ```bash
   streamlit run main.py
   ```

### 📁 Data Source

Dashboard ini dirancang agar tetap fleksibel dalam memuat data:
1. Sistem akan mencoba mengambil dataset utama langsung melalui tautan Google Drive yang terhubung.
2. Jika offline atau tautan tidak tersedia, sistem akan otomatis mencari file lokal bernama `data-raw.csv`.
3. Jika kedua metode di atas gagal, dashboard menyediakan fitur *file uploader* agar pengguna dapat mengunggah file CSV Instagram Analytics mereka sendiri secara langsung.

## 👥 Credits

Dikembangkan oleh **Kelompok 3** sebagai bagian dari inisiatif Laporan Tahunan 2025 untuk Bank Sampah Digital. 
*Data-Driven Content Strategy for Environmental Impact.*
