# 🛍️ Customer Segmentation using K-Means Clustering

## 📌 Project Overview

Customer Segmentation is a Machine Learning project that uses **K-Means Clustering**, an unsupervised learning algorithm, to group mall customers based on their annual income and spending score.

The main objective of this project is to identify different customer groups and understand their spending behavior. This segmentation can help businesses develop better marketing strategies, improve customer targeting, and make data-driven decisions.

## 🎯 Project Objectives

- Analyze mall customer data using Python.
- Understand customer purchasing and spending patterns.
- Apply the K-Means Clustering algorithm.
- Determine the optimal number of clusters using the Elbow Method.
- Visualize different customer segments.
- Identify customer groups based on annual income and spending scores.

## 📂 Dataset Information

**Dataset:** `Mall_Customers.csv`

The dataset contains 200 customer records with the following five attributes:

| Column | Description |
|---|---|
| CustomerID | Unique customer identification number |
| Gender | Gender of the customer |
| Age | Age of the customer |
| Annual Income (k$) | Annual income in thousands of dollars |
| Spending Score (1-100) | Spending score assigned to the customer |

**Features selected for clustering:**
- Annual Income (k$)
- Spending Score (1-100)

## 🛠️ Technologies & Libraries Used

- **Python** – Programming language
- **Jupyter Notebook** – Development environment
- **NumPy** – Numerical operations
- **Pandas** – Data manipulation and analysis
- **Matplotlib** – Data visualization
- **Seaborn** – Statistical data visualization
- **Scikit-learn** – Machine Learning and K-Means Clustering

## ⚙️ Project Workflow

### 1. Data Collection
- Imported the Mall Customers dataset using Pandas.
- Loaded the CSV file into a DataFrame.

### 2. Data Analysis
- Displayed the first five records.
- Checked the number of rows and columns.
- Examined dataset information.
- Checked for missing values.

### 3. Feature Selection
Selected two important features:
- Annual Income
- Spending Score

These features are used as input for the clustering algorithm.

### 4. Finding the Optimal Number of Clusters

Used the **Elbow Method** to determine the appropriate number of clusters.

- Calculated Within-Cluster Sum of Squares (WCSS).
- Tested cluster values from 1 to 10.
- Plotted the Elbow Graph.
- Selected 5 clusters for the final model.

### 5. Model Training

Applied the K-Means Clustering algorithm with the following configuration:

- Algorithm: K-Means Clustering
- Number of Clusters: 5
- Initialization: K-Means++
- Random State: 42

### 6. Data Visualization

Visualized the five customer segments using a scatter plot.

The cluster centers are also displayed to represent the center of each customer group.

## 📊 Results

The K-Means algorithm divides the 200 customers into five different clusters based on annual income and spending score.

The visualization helps identify different customer behavior patterns, such as:

- High-income customers with high spending scores.
- High-income customers with low spending scores.
- Low-income customers with high spending scores.
- Low-income customers with low spending scores.
- Customers with moderate income and spending scores.

## 📁 Project Structure

```text
Customer-Segmentation/
│
├── Mall_Customers.csv
├── model.py
├── README.md
└── requirements.txt
```

## 🚀 Installation & Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/Customer-Segmentation.git
```

### Step 2: Navigate to the Project Directory

```bash
cd Customer-Segmentation
```

### Step 3: Install Required Libraries

```bash
pip install numpy pandas matplotlib seaborn scikit-learn
```

Alternatively, install dependencies using:

```bash
pip install -r requirements.txt
```

### Step 4: Run the Project

Using Python:

```bash
python model.py
```

Or open the project in Jupyter Notebook and execute the cells.

**Note:** Keep `Mall_Customers.csv` in the same directory as `model.py`.

## 🧠 Key Learning Outcomes

Through this project, I learned:

- Fundamentals of Unsupervised Machine Learning.
- Data loading and exploration using Pandas.
- Feature selection for clustering.
- Implementation of K-Means Clustering.
- Understanding the Elbow Method and WCSS.
- Visualizing customer segments using Matplotlib and Seaborn.
- Practical implementation of Machine Learning using Scikit-learn.

## 🔮 Future Improvements

- Apply customer segmentation using additional features.
- Compare different clustering algorithms.
- Create an interactive customer segmentation dashboard.
- Develop a web application to visualize customer groups.

## 👨‍💻 Author

**Shubh Gudka**

Diploma Computer Engineering Student | Data Science & Machine Learning Explorer

- GitHub: [@shubhgudka16](https://github.com/shubhgudka16)
- LinkedIn: [Shubh Gudka](https://www.linkedin.com/in/shubh-gudka-473b732b3/)

---

⭐ If you find this project interesting, consider giving it a star!

**Thank you for visiting my project!**
