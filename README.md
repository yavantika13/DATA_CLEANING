# 📊 Online Retail Data Cleaning & Analytics Dashboard

## 👋 Welcome to My Project!

This project focuses on cleaning, analyzing, and visualizing an Online Retail dataset using Python.

The main objective is to transform raw retail data into clean, meaningful, and useful business insights through data cleaning techniques and interactive visualizations.

## 🎯 Project Objectives

- Clean raw retail transaction data.
- Identify and handle missing values.
- Detect and remove duplicate records.
- Perform data analysis.
- Visualize sales and product trends.
- Build an interactive analytics dashboard.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Streamlit
- Plotly
- Excel
- VS Code

## 📁 Project Structure

```text
Data_Cleaning/
│
├── data/
│   ├── Online Retail.xlsx
│   └── cleaned_sales.csv
│
├── notebook/
│   └── online+retail/
│
├── outputs/
│   ├── country_sales.png
│   ├── data_quality_report.txt
│   ├── missing_values.png
│   ├── monthly_sales.png
│   ├── outlier_detection.png
│   ├── quantity_distribution.png
│   └── top_products.png
│
├── src/
│   ├── cleaning_report.py
│   ├── data_cleaning.py
│   ├── data_visualization.py
│   └── dashboard.py
│
├── .github/
├── venv/
└── README.md
```

## 🧹 Data Cleaning Process

The following operations were performed:

1. Loaded the raw Excel dataset.
2. Checked dataset structure and column names.
3. Identified missing values.
4. Detected and removed duplicate records.
5. Standardized product descriptions and country names.
6. Converted columns into appropriate data types.
7. Removed records missing essential transaction details.
8. Removed zero quantities and negative prices.
9. Calculated total sales using:

   `Total Sales = Quantity × Unit Price`

10. Exported the cleaned dataset into CSV format.

Missing Customer IDs were retained rather than deleting those records.

## 📈 Data Visualization

The project includes the following visualizations:

- Top 10 Products by Net Quantity Sold
- Monthly Sales Trend
- Top 10 Countries by Net Sales
- Distribution of Product Quantity
- Unit Price Outlier Detection
- Missing Values Analysis
- Correlation Heatmap

## 📊 Interactive Dashboard

The Streamlit dashboard provides:

- Key Performance Indicators (KPIs)
- Country filters
- Date range filters
- Data quality analysis
- Interactive charts and graphs
- Cleaned dataset preview
- CSV download functionality

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/yavantika13/Data_Cleaning.git
```

### 2. Open the project folder

```bash
cd Data_Cleaning
```

### 3. Install required libraries

```bash
pip install pandas numpy matplotlib seaborn openpyxl streamlit plotly
```

### 4. Run the data cleaning script

```bash
python src/data_cleaning.py
```

### 5. Run the visualization script

```bash
python src/data_visualization.py
```

### 6. Launch the interactive dashboard

```bash
streamlit run src/dashboard.py
```

The dashboard will open in your web browser.

## 💡 Key Learnings

Through this project, I learned:

- Practical data cleaning using Pandas.
- Handling missing and duplicate values.
- Exploratory Data Analysis (EDA).
- Data visualization techniques.
- Creating interactive dashboards.
- Extracting meaningful insights from retail data.

## 🚀 Future Improvements

- Add more interactive visualizations.
- Improve dashboard design and user experience.
- Add advanced sales analysis.
- Generate automated data quality reports.

## 👩‍💻 Author

**Avantika Yadav**

B.Tech – Computer Science Engineering

GitHub: [@yavantika13](https://github.com/yavantika13)

---

## 🙏 Thank You!

Thank you for visiting my Online Retail Data Cleaning & Analytics Project!
