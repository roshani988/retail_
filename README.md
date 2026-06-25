# 🛒 Shopper Spectrum: Customer Segmentation and Product Recommendation in E-Commerce

## 📌 Project Overview

Shopper Spectrum is an E-Commerce Analytics project that combines **Customer Segmentation** and **Product Recommendation** to help businesses understand customer behavior and provide personalized shopping experiences.

The project uses **RFM Analysis** and **K-Means Clustering** for customer segmentation and **Item-Based Collaborative Filtering** for product recommendations.

---

## 🎯 Objectives

* Analyze customer purchasing behavior.
* Segment customers into meaningful groups.
* Recommend similar products based on purchase history.
* Build an interactive Streamlit web application.

---

## 🗂 Dataset Features

| Column      | Description         |
| ----------- | ------------------- |
| InvoiceNo   | Transaction Number  |
| StockCode   | Product Code        |
| Description | Product Name        |
| Quantity    | Quantity Purchased  |
| InvoiceDate | Purchase Date       |
| UnitPrice   | Product Price       |
| CustomerID  | Customer Identifier |
| Country     | Customer Country    |

---

## ⚙️ Project Workflow

### 1. Data Preprocessing

* Removed missing CustomerID values
* Removed cancelled transactions
* Removed invalid Quantity and UnitPrice values
* Removed duplicate records

### 2. Feature Engineering

* Created TotalAmount feature
* Extracted date-related features

### 3. Exploratory Data Analysis (EDA)

* Country-wise transaction analysis
* Top-selling products analysis
* Monthly sales trends
* Customer spending analysis
* Outlier detection

### 4. RFM Analysis

* Recency
* Frequency
* Monetary

### 5. Customer Segmentation

* Log Transformation
* Standardization
* K-Means Clustering
* Elbow Method
* Silhouette Score

### 6. Product Recommendation System

* Customer-Product Matrix
* Item-Based Collaborative Filtering
* Cosine Similarity
* Top 5 Product Recommendations

---

## 👥 Customer Segments

### ⭐ High Value

Customers with recent purchases, high frequency, and high spending.

### 👍 Regular

Customers with moderate purchase frequency and spending.

### 🛒 Occasional

Customers who purchase infrequently and spend less.

### ⚠️ At Risk

Customers who have not purchased recently and may churn.

---

## 💻 Streamlit Application

### 🎯 Product Recommendation Module

* Enter a product name
* Get Top 5 similar product recommendations

### 👥 Customer Segmentation Module

* Input Recency, Frequency, and Monetary values
* Predict customer segment

---

## 🛠 Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-Learn
* Joblib
* Streamlit

---

## 📁 Project Structure

```text
project/
│
├── app.py
├── kmeans_model.pkl
├── scaler.pkl
├── similarity.pkl
├── customer_segments.csv
├── requirements.txt
└── README.md
```

---

## 🚀 How to Run

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Streamlit App

```bash
streamlit run app.py
```

---

## 📊 Results

* Successfully segmented customers into 4 categories.
* Identified High Value and At Risk customers.
* Generated product recommendations using collaborative filtering.
* Developed an interactive Streamlit application.

---

## 🔮 Future Scope

* Real-time recommendation engine
* Deep Learning-based recommendation systems
* Customer Lifetime Value prediction
* Integration with live e-commerce platforms

---

## 👩‍💻 Author

**Roshani Patle**

Machine Learning & Data Analytics Enthusiast
