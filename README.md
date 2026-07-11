# 🌍 Air Quality Analysis Project

## 📌 Overview

The **Air Quality Analysis Project** is a Python-based data analysis application that explores air pollution trends using the **Air Quality UCI Dataset**. The project demonstrates the use of **NumPy**, **Pandas**, **Matplotlib**, and **Seaborn** to clean, analyze, summarize, and visualize environmental data.

The application is **menu-driven** and allows users to interactively generate different analyses and visualizations.

---

# 🎯 Objectives

* Load and preprocess air quality data.
* Handle missing values and prepare the dataset for analysis.
* Analyze pollution trends over time.
* Compare pollutant concentrations across months, weekdays, and hours.
* Study the relationship between weather conditions and pollution.
* Generate meaningful statistical summaries and visualizations.

---

# 🛠️ Technologies Used

* Python 3.x
* Pandas
* NumPy
* Matplotlib
* Seaborn

---

# 📂 Dataset

**Dataset Name:** AirQualityUCI.csv

**Source:** UCI Machine Learning Repository

The dataset contains hourly air quality measurements along with weather-related information such as:

* Carbon Monoxide (CO)
* Nitrogen Oxides (NOx)
* Nitrogen Dioxide (NO₂)
* Benzene (C6H6)
* Temperature
* Relative Humidity
* Absolute Humidity

---

# 📊 Features

The project provides the following analyses:

* Daily average CO and Benzene trend
* Monthly average pollutant levels
* Hourly pollution pattern
* Pollution comparison by day of the week
* Correlation heatmap between pollutants and weather
* Temperature vs Benzene scatter plot
* Humidity vs CO scatter plot
* Pollutant distribution histograms
* Pairwise scatter plots
* Summary statistics

---

# 📋 Menu Options

```
1. Daily Average CO & Benzene Trend
2. Monthly Average Pollutant Levels
3. Hourly Average Pollution Pattern
4. Average Pollution by Day of Week
5. Correlation Heatmap (Pollutants vs Weather)
6. Temperature vs Benzene Scatter Plot
7. Humidity vs CO Scatter Plot
8. Pollutant Distribution Histograms
9. Pairwise Scatter Plots
10. Show Summary Statistics
0. Exit
```

---

# 📈 Data Cleaning

The following preprocessing steps are performed before analysis:

* Load CSV dataset
* Remove empty columns
* Remove empty rows
* Replace missing values (`-200`) with `NaN`
* Create a combined `DateTime` column
* Sort records chronologically
* Fill missing numeric values using the column mean
* Create additional columns such as Hour, Month, Day of Week, and Date

---

# 📊 Visualizations

The project generates:

* 📈 Line Charts
* 📊 Bar Charts
* 🔵 Scatter Plots
* 📉 Histograms
* 🌡️ Correlation Heatmaps

These visualizations help identify pollution patterns and relationships between environmental variables.

---

# ▶️ How to Run

1. Install the required libraries:

```bash
pip install pandas numpy matplotlib seaborn
```

2. Place the following file in the project folder:

```
AirQualityUCI.csv
```

3. Run the program:

```bash
python air_quality_analysis.py
```

4. Select any option from the menu to perform analysis.

---

# 📁 Project Structure

```
Air Quality Analysis/
│
├── AirQualityUCI.csv
├── air_quality_analysis.py
└── README.md
```

---

# 📚 Concepts Demonstrated

### Python

* Functions
* Match-Case
* Loops
* Conditional Statements
* Lists
* Modules

### NumPy

* Missing value handling using `np.nan`

### Pandas

* DataFrame operations
* Reading CSV files
* Data cleaning
* Handling missing values
* Grouping and aggregation
* Sorting
* Summary statistics

### Matplotlib

* Line plots
* Bar charts
* Scatter plots
* Histograms
* Titles
* Labels
* Legends

### Seaborn

* Correlation heatmap

---

# 📌 Learning Outcomes

After completing this project, you will understand how to:

* Import and clean real-world datasets.
* Handle missing data efficiently.
* Perform exploratory data analysis (EDA).
* Summarize and visualize data.
* Discover trends and relationships using graphical representations.
* Build a menu-driven data analysis application in Python.

---

# 🚀 Future Improvements

* Export analysis results to Excel or CSV.
* Save charts automatically.
* Add interactive dashboards.
* Perform predictive air quality analysis using machine learning.
* Integrate real-time air quality APIs.

---

# 👨‍💻 Author

**Kish**

Diploma in Computer Engineering

Python • Data Analysis • Data Visualization

---

# 📄 License

This project is developed for **educational and learning purposes**.
