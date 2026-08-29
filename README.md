# Olympics Data Analysis

A Streamlit-based exploratory data analysis project on the historical Olympics dataset.

## 1. Project structure

```text
olympics_analysis/
├── app.py
├── helper.py
├── preprocessor.py
├── requirements.txt
├── README.md
└── data/
    ├── athlete_events.csv
    └── noc_regions.csv
```

## 2. Dataset

Use the "120 Years of Olympic History: Athletes and Results" dataset.

You need these two files:

- `athlete_events.csv`
- `noc_regions.csv`

Put both files inside the `data/` folder.

## 3. Windows setup

Open Command Prompt / PowerShell in the `olympics_analysis` folder.

Create a virtual environment:

```powershell
python -m venv venv
```

Activate it:

```powershell
venv\Scripts\activate
```

Install packages:

```powershell
pip install -r requirements.txt
```

Run the application:

```powershell
streamlit run app.py
```

The browser will open the Streamlit application.

## 4. VS Code

1. Open the `olympics_analysis` folder in VS Code.
2. Open Terminal.
3. Run the virtual-environment commands above.
4. Make sure the Python interpreter is the one from `venv`.
5. Run:

```powershell
streamlit run app.py
```

## 5. What the app contains

- Medal Tally
- Overall Analysis
- Country-wise Analysis
- Athlete-wise Analysis

The application preprocesses the dataset by keeping Summer Olympics, merging NOC-to-region data, removing duplicate records and creating medal indicator columns.
