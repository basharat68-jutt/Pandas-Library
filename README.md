# Pandas Functions and Concepts

This folder contains beginner-friendly Python programs for practicing **Pandas** and its commonly used functions and data manipulation techniques.

The code covers the basic concepts of **Series, DataFrames, data selection, filtering, missing values, data transformation, merging, concatenation, grouping, sorting, and Excel file handling**.

## Topics Covered

### 1. Series

A **Series** is a one-dimensional labeled data structure in Pandas.

Example:

```python
s = pd.Series([1, 2, 3, 4, 5], index=['a', 'b', 'c', 'd', 'e'])
```

---

### 2. DataFrame

A **DataFrame** is a two-dimensional tabular data structure consisting of rows and columns.

```python
df = pd.DataFrame({
    "name": ["jutt", "bajwa", "arain"],
    "marks": [100, 23, 45]
})
```

---

### 3. Reading Excel Files

Practice reading data from Excel files using:

```python
pd.read_excel()
```

---

### 4. Viewing Data

The following functions are used to inspect and understand DataFrame data:

* `head()` – Displays the first 5 rows.
* `tail()` – Displays the last 5 rows.
* `describe()` – Provides statistical information about numerical columns.
* `info()` – Displays information about columns, data types, and non-null values.
* `shape` – Returns the number of rows and columns.
* `columns` – Returns the column names.

---

### 5. Data Selection

Different methods are used to select data from a DataFrame:

* `df["Column"]` – Select a single column.
* `df[["Column1", "Column2"]]` – Select multiple columns.
* `iloc[]` – Select data using integer-based indexing.
* `loc[]` – Select data using labels.

---

### 6. Handling Missing Values

Practice handling missing data using:

* `dropna()` – Removes rows containing missing values.
* `fillna()` – Fills missing values.
* `isna()` – Checks for missing values.
* `notna()` – Checks for non-missing values.

---

### 7. Renaming Columns

Rename DataFrame columns using:

```python
df.rename(columns={"Name": "naam"})
```

---

### 8. Changing Data Types

The `astype()` function is used to convert a column from one data type to another.

```python
df["Roll_No"] = df["Roll_No"].astype(int)
```

---

### 9. Adding New Columns

Practice creating new columns and adding calculated values to a DataFrame.

```python
df["zero"] = [0 for i in range(len(df))]
```

---

### 10. Applying Functions

Use the `apply()` function to apply a custom function to DataFrame columns.

```python
df["zero+1"] = df["Roll_No"].apply(fx)
```

---

### 11. Exporting Data to Excel

Save a DataFrame to an Excel file using:

```python
df.to_excel("Book3.xlsx", index=False)
```

---

### 12. Concatenating DataFrames

Combine multiple DataFrames using:

```python
pd.concat([df1, df2])
```

---

### 13. Merging DataFrames

Merge two DataFrames based on a common column using:

```python
pd.merge(df1, df2, on="name")
```

---

### 14. Filtering Data

Filter rows based on a condition.

Example:

```python
high_roll_no = df[df["Roll_No"] > 3]
```

---

### 15. Creating Conditional Columns

Create a new column based on conditions using `apply()`.

Example:

```python
def ba(a):
    if a > 10:
        return "Pass"
    else:
        return "Fail"

df["Grade"] = df["zero+1"].apply(ba)
```

---

### 16. Grouping Data

Practice grouping data using `groupby()`.

```python
df.groupby("Grade")
```

Grouping allows data to be organized into categories for further analysis.

---

### 17. Sorting Data

Sort DataFrame values using:

```python
df.sort_values(by="Salary", ascending=False)
```

---

### 18. Unique Values

Find unique values in a column using:

```python
df["Grade"].unique()
```

Count the number of unique values using:

```python
df["Grade"].nunique()
```

---

### 19. Removing Duplicate Values

Practice removing duplicate rows using:

```python
df.drop_duplicates()
```

---

### 20. Counting Values

Count how frequently each value appears in a column using:

```python
df["Grade"].value_counts()
```

---

## Pandas Functions Practiced

The main Pandas functions and methods covered in this practice are:

```text
Series
DataFrame
read_excel()
head()
tail()
describe()
info()
loc[]
iloc[]
dropna()
fillna()
rename()
astype()
apply()
to_excel()
concat()
merge()
groupby()
sort_values()
unique()
nunique()
drop_duplicates()
value_counts()
isna()
notna()
shape
columns
```

## Concepts Used

This practice covers:

* Pandas Series
* Pandas DataFrames
* Reading and writing Excel files
* Data selection
* Indexing
* Missing data handling
* Data type conversion
* Creating new columns
* Applying functions
* Data filtering
* Data merging
* Data concatenation
* Grouping data
* Sorting data
* Duplicate handling
* Basic data analysis

## Requirements

* Python 3.x
* Pandas
* OpenPyXL (for Excel file handling)

Install Pandas using:

```bash
pip install pandas
```

For Excel file support:

```bash
pip install openpyxl
```

## Purpose

This practice is intended to strengthen the understanding of **Pandas functions and data manipulation techniques** through simple examples and hands-on practice.

It serves as a foundation for further learning in **Data Analysis, Data Cleaning, and Machine Learning** using Python.
