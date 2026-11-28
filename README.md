# 🌦️ Weather Data Analysis

## 📌 Project Overview

**Weather Data Analysis** is a Python-based data analysis project that analyzes historical weather data and presents meaningful insights through data visualization and an interactive dashboard.

The project focuses on exploring weather patterns, analyzing temperature variations, identifying the hottest and coldest months, and visualizing weather trends over selected years.

## 🎯 Project Objectives

- Analyze historical weather datasets.
- Calculate average, maximum, and minimum temperatures.
- Identify the hottest and coldest months.
- Analyze yearly and monthly temperature trends.
- Visualize weather patterns using interactive charts.
- Filter weather data by starting and ending years.
- Download filtered datasets in CSV format.

## 🛠️ Technologies Used

- **Python** – Programming language
- **Pandas** – Data manipulation and analysis
- **NumPy** – Numerical calculations
- **Matplotlib** – Data visualization
- **Seaborn** – Statistical visualization (if used)
- **Plotly** – Interactive charts
- **Streamlit** – Interactive dashboard

## 📂 Project Structure

```text
Weather-Data-Analysis/
│
├── data/
│   └── weather.csv
│
├── output/
│   ├── temperature_trend.png
│   ├── monthly_temperature.png
│   └── temperature_heatmap.png
│
├── analysis.py
├── app.py
├── requirements.txt
└── README.md
```

## ⚙️ Features

### 1. Weather Data Analysis
- Load and analyze historical weather data.
- Calculate average temperature.
- Identify maximum and minimum temperatures.
- Analyze monthly and yearly weather patterns.

### 2. Temperature Analysis
- Analyze temperature variations.
- Identify the hottest month.
- Identify the coldest month.
- Compare temperature trends across years.

### 3. Data Visualization
- Temperature trend charts.
- Monthly temperature analysis.
- Yearly temperature comparisons.
- Temperature heatmaps.
- Interactive Plotly visualizations.

### 4. Interactive Streamlit Dashboard
- Select starting and ending years.
- Filter historical weather records.
- Display the hottest month.
- Display the coldest month.
- Explore interactive charts.
- Download filtered weather data as CSV.

## 🚀 Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/weather-data-analysis.git
```

### Step 2: Navigate to the Project

```bash
cd weather-data-analysis
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run Data Analysis

```bash
python analysis.py
```

### Step 6: Run the Streamlit Dashboard

```bash
streamlit run app.py
```

Open the dashboard in your browser:

```text
http://localhost:8501
```

## 📦 Requirements

Create a `requirements.txt` file:

```text
pandas
numpy
matplotlib
seaborn
plotly
streamlit
```

Remove any package that your project does not actually use.

## 📊 Expected Outcomes

- Better understanding of historical weather patterns.
- Identification of temperature trends.
- Monthly and yearly weather comparisons.
- Interactive weather visualization dashboard.
- Downloadable filtered weather datasets.

## 🔮 Future Enhancements

- Rainfall analysis.
- Humidity analysis.
- Weather forecasting using Machine Learning.
- Interactive geographical weather visualization.
- Additional weather parameter comparisons.

## 👩‍💻 Author

**Aarti Makwana**

Python | Pandas | NumPy | Data Analysis | Streamlit

---

⭐ If you find this project useful, consider giving the repository a star!
