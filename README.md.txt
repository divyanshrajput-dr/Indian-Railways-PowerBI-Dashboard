# Indian Railways Performance Dashboard (Power BI)

##  Project Overview
This project analyzes the **Indian Railways Annual Statistical Publication 2023–24** using **Power BI**.  
The goal is to transform raw railway data into meaningful insights through **data cleaning, data modelling, and visualization**.

The dashboard highlights important railway performance indicators such as:
- Passenger Traffic
- Freight Traffic
- Capital Investment
- Commodity Share
- Operational Metrics

---

##  Tools Used
- Power BI  
- Power Query  
- Python (for dataset extraction)  
- CSV datasets  

---

##  Dashboard Preview

![Dashboard Preview](images/dashboard_preview.png)

---

##  Project Structure

```
Indian-Railways-PowerBI-Dashboard
│
├── code
│   ├── extract_tables.py
│   └── merge_tables.py
│
├── dashboard
│   └── Indian_Railways_Dashboard.pbix
│
├── dataset
│   ├── necessary_table_1.csv
│   ├── necessary_table_2.csv
│   ├── necessary_table_3.csv
│   ├── necessary_table_4.csv
│   ├── necessary_table_7.csv
│   ├── necessary_table_9.csv
│   ├── necessary_table_12.csv
│   ├── necessary_table_13.csv
│   ├── necessary_table_17.csv
│   ├── necessary_table_19.csv
│   └── necessary_table_27.csv
│
├── images
│   └── dashboard_preview.png
│
├── poster
│   └── project_poster.png
│
├── report
│   └── Indian_Railways_Report.pdf
│
└── README.md
```

---

##  Dataset Description
The dataset was extracted from the **Indian Railways Annual Statistical Publication 2023–24**.

Key datasets include:
- Track Kilometres  
- Passenger Traffic  
- Freight Traffic  
- Commodity-wise Freight Share  
- Capital Investment  
- Operational Performance Metrics  
- Locomotive Fleet Composition  

These datasets were cleaned and transformed before being used in Power BI.

---

##  Data Cleaning Steps
Data cleaning was performed using **Power Query** with the following steps:

- Removed blank rows and repeated headers  
- Renamed columns for consistency  
- Converted data types  
- Unpivoted year columns (2023 & 2024 → Year column)  
- Removed duplicate rows and errors  

This produced structured datasets ready for analysis.

---

##  Data Modelling
A **star schema data model** was created in Power BI.

A **DimYear table** was created and connected to all fact tables using the **Year column**, allowing consistent filtering across all visuals.

---

## Dashboard Features

### KPI Indicators
- Total Track Kilometres  
- Passenger Traffic  
- Freight Traffic  
- Capital Investment  

### Analytical Visualizations
- Passenger vs Freight Traffic Trend  
- Capital Investment Breakdown  
- Freight Commodity Share  
- Operational Performance Metrics  

### Interactive Features
- Year slicer for dynamic filtering  
- Cross-filtering between visuals

---

##  Key Insights
- Freight traffic contributes significantly more than passenger traffic  
- Coal is the largest freight commodity transported  
- Capital investment reflects ongoing railway modernization  
- Passenger movement remains stable across years  

---

## Author
**Divyansh Rajput**

Computer Science Student

---

 If you like this project, consider giving it a **star** on GitHub!