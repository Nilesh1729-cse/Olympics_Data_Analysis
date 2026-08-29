# 🏅 Olympics Data Analysis

An interactive **Olympics Data Analysis Web Application** built using Python, Pandas, Plotly, Seaborn, and Streamlit.

The application analyzes **120 years of Olympic history** and allows users to explore medal statistics, country-wise performance, athlete performance, sports trends, and other insights through interactive visualizations.

## 🚀 Live Demo

👉 **[Open the Olympics Data Analysis Web App](https://olympicsdataanalysis-ewenm7eewgsbz8mceatqwh.streamlit.app/)**

---

## 📌 Project Overview

The Olympics dataset contains historical information about athletes, countries, sports, events, Olympic Games, and medals.

This project takes the raw Olympic data, performs data preprocessing and transformation, and presents the resulting analysis through an interactive Streamlit web application.

The application is divided into four major analysis sections:

- 🏅 Overall Analysis
- 🌍 Country Analysis
- 🏃 Sports Analysis
- 👤 Athlete Analysis

It also provides an interactive **Medal Tally** section for exploring medal counts across different years and countries.

---

## ✨ Features

### 🏅 Medal Tally

The Medal Tally section allows users to:

- View the overall medal tally
- Select a specific Olympic year
- Select a specific country
- Compare Gold, Silver, and Bronze medals
- Explore country-wise medal performance

---

### 📊 Overall Analysis

The Overall Analysis section provides insights into the complete Olympic dataset.

It includes:

- Number of Olympic editions
- Participating nations
- Number of sports and events
- Athlete participation trends
- Male vs Female participation
- Most successful athletes
- Age distribution of athletes
- Medal distribution
- Other overall Olympic statistics

---

### 🌍 Country Analysis

The Country Analysis section allows users to select a country and explore its Olympic performance.

It includes:

- Medal performance over the years
- Gold, Silver, and Bronze medal trends
- Participation trends
- Country-wise performance
- Historical Olympic performance

---

### 🏃 Sports Analysis

The Sports Analysis section provides insights into different Olympic sports.

Users can explore:

- Sports participation trends
- Athlete participation
- Medal distribution
- Age distribution
- Performance across different Olympic editions

---

### 👤 Athlete Analysis

The Athlete Analysis section focuses on individual athlete performance.

It provides insights such as:

- Athlete participation
- Medal-winning athletes
- Age distribution
- Gold, Silver, and Bronze medal performance
- Athlete performance across Olympic Games

---

## 🛠️ Tech Stack

### Programming Language

- Python

### Data Analysis

- Pandas
- NumPy

### Data Visualization

- Plotly
- Seaborn
- Matplotlib

### Web Application

- Streamlit

### Development

- PyCharm
- Jupyter Notebook
- Git
- GitHub
- Git LFS

### Deployment

- Streamlit Community Cloud

---

## 📂 Project Structure

```text
Olympics_Data_Analysis/
│
├── data/
│   ├── athlete_events.csv
│   └── noc_regions.csv
│
├── app.py
├── helper.py
├── preprocessor.py
├── requirements.txt
├── Procfile
├── setup.sh
├── .gitignore
├── .gitattributes
└── README.md
