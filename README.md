# Türkiye Macroeconomic Data Analysis (`PythonEconProject`)

A Python script that fetches Türkiye's annual **CPI Inflation** and **GDP Growth Rate** data (2010–2024) from the **World Bank Open Data API**, merges the series by year using `pandas`, and plots them together with `matplotlib`.

## Overview

1. **Data Fetching:** Sends GET requests (`requests`) to the World Bank v2 API for Türkiye's annual CPI inflation and GDP growth indicators (2010–2024).
2. **Data Processing:** Converts the JSON responses into `pandas` DataFrames, renames columns, and merges both indicators on `Year`.
3. **Visualization:** Plots Türkiye's Inflation and GDP Growth Rate side by side on a comparative line chart using `matplotlib`.

## Data Sources

| Indicator | World Bank Code | Description |
| :--- | :--- | :--- |
| **CPI Inflation** | `FP.CPI.TOTL.ZG` | Inflation, consumer prices (annual %) |
| **GDP Growth Rate** | `NY.GDP.MKTP.KD.ZG` | GDP growth (annual %) |

- **Country:** Türkiye (`TUR`)
- **Period:** 2010–2024

## Quick Start

```bash
git clone https://github.com/AbdullahU-econ/PythonEconProject.git
cd PythonEconProject
pip install -r requirements.txt
python main.py
```

## Author

**Abdullah Uzun** — Economics Undergraduate (Dual Degree: Istanbul Technical University & International University of Sarajevo)  
[LinkedIn](https://www.linkedin.com/in/abdullah-uzun-41a20139b) · [GitHub](https://github.com/AbdullahU-econ)
