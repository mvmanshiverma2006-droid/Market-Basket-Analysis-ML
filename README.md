\# Market Basket Analysis and Intelligent Product Recommendation System



\## Project Overview

This project uses Machine Learning and Data Mining techniques to analyze retail transactions and discover products frequently purchased together.



It generates association rules, recommends related products, creates product relationship networks, and provides useful business insights.



\## Dataset

\- Dataset: UCI Online Retail II

\- Original Records: 1,067,371

\- Cleaned Records: 1,007,913

\- UK Transactions: 36,535



\## Features

\- Retail Data Preprocessing

\- Transaction Analysis

\- Shopping Basket Creation

\- Apriori Algorithm

\- FP-Growth Algorithm

\- Association Rule Mining

\- Product Recommendation Engine

\- Product Relationship Network

\- Business Insights and Recommendations

\- Data Visualizations

\- PDF Project Report



\## Technologies Used

\- Python

\- Pandas

\- NumPy

\- Mlxtend

\- Matplotlib

\- Seaborn

\- NetworkX

\- Flask

\- ReportLab



\## Project Results

\- Frequent Itemsets using Apriori: 6,077

\- Frequent Itemsets using FP-Growth: 6,077

\- Association Rules: 4,737

\- Original Product Network: 568 Products and 1,234 Connections



\## Project Structure



```text

Market\_Basket\_Analysis\_Project/

│

├── data/

│   ├── raw/

│   └── processed/

│

├── docs/

├── outputs/

│   └── graphs/

├── reports/

├── src/

├── static/

├── templates/

├── requirements.txt

└── README.md

```



\## How to Run



1\. Clone or download the project.

2\. Install dependencies:



```bash

pip install -r requirements.txt

```



3\. Run the project scripts in this order:



```bash

python src/preprocessing.py

python src/transaction\_analysis.py

python src/create\_basket.py

python src/frequent\_itemsets.py

python src/fpgrowth\_analysis.py

python src/association\_rules.py

python src/recommendation\_engine.py

python src/product\_network.py

python src/business\_insights.py

python src/visualizations.py

python src/generate\_report.py

```



\## Output

The project generates:

\- Frequent itemsets

\- Association rules

\- Product recommendations

\- Business recommendations

\- Product network graphs

\- Data visualization graphs

\- PDF project report



\## Conclusion

This project demonstrates how Market Basket Analysis can help retailers understand customer purchasing patterns, recommend related products, and develop effective cross-selling and product bundling strategies.


## Live Project Demo
https://market-basket-analysis-ml.onrender.com
