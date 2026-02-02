# Sales Analytics Assignment  
**Technology Stack:** Python | SQL | SQLite | Pandas  

---

## 1. Executive Summary
This project demonstrates the ability to translate business requirements into a structured,
scalable, and data-driven solution using Python and SQL.

The objective is to analyze customer purchasing behavior for promotional items (**x, y, z**)
and identify total quantities purchased by customers aged **18–35**, enabling targeted
marketing strategies.

---

## 2. Business Problem Statement
Company XYZ conducted a promotional campaign for selected products and requires insights
into customer purchase patterns across a specific age group.

The business seeks to:
- Identify items purchased by customers aged 18–35
- Aggregate total quantities per item per customer
- Exclude items with no actual purchases
- Consume results in a structured, machine-readable format

---

## 3. Business Rules
- A customer may perform multiple sales transactions.
- Each transaction (receipt) can contain multiple items.
- Quantities are recorded for all items per receipt.
- Items not purchased are stored with `NULL` quantity values.
- Items with aggregated quantity equal to zero must be excluded.
- Only customers aged between **18 and 35** are included in the analysis.

---

## 4. Solution Overview
The solution provides **two independent implementations** to achieve the same business outcome:

1. **SQL-based Solution**
   - Performs aggregation directly at the database layer
   - Optimized for performance and data integrity

2. **Pandas-based Solution**
   - Loads relational data into Python
   - Performs transformations using Pandas operations

Both approaches generate identical output and follow the same business logic.

---

## 5. Database Design
The database follows a normalized relational model:

### Tables
- **customers**
  - Stores customer demographic information
- **receipts**
  - Represents individual sales transactions
- **receipt_items**
  - Stores item-level quantities per transaction

This design supports one-to-many relationships and scalable data growth.

---

## 6. Project Structure
Eastvantage/
│
├── create_dummy_db.py # Initializes SQLite database with sample data
├── sql_solution.py # SQL-based aggregation logic
├── pandas_solution.py # Pandas-based aggregation logic
├── requirements.txt # Python dependencies
├── README.md
│
├── database/
│ └── sales.db # SQLite database
│
└── output/
├── result_sql.csv # SQL output
└── result_pandas.csv # Pandas output


---

## 7. Execution Instructions

### 7.1 Install Dependencies
```bash
pip install -r requirements.txt

##


7.2 Create Dummy Database
python create_dummy_db.py

7.3 Execute SQL Solution
python sql_solution.py

7.4 Execute Pandas Solution
python pandas_solution.py


##8. Output Specification

Both solutions generate CSV files with the following structure:

Customer;Age;Item;Quantity
1;21;x;10
2;23;x;1
2;23;y;1
2;23;z;1
3;35;z;2

Output Characteristics

Delimiter: Semicolon (;)

No decimal quantities

Zero-quantity items excluded

Results are consistent across both implementations

##9. Technical Implementation Details
SQL Approach

Uses COALESCE to handle NULL quantities

Uses GROUP BY and HAVING clauses for aggregation

Filtering applied at the database level for efficiency

Pandas Approach

Uses merge for relational joins

Uses fillna(0) for NULL handling

Uses groupby and aggregation functions

##10. Assumptions and Notes

A dummy database is used to simulate production data as requested.

The solution is compatible with any SQLite database following the same schema.

Code is modular, readable, and extensible for real-world datasets.

##11. Technologies Used

Python 3

SQLite

Pandas
