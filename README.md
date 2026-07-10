# 📚 Web Scraping Project

## Project Title
**Book Data Web Scraping using Python**

## Description

This project was developed as part of the **CodeAlpha Data Analytics Internship – Task 1: Web Scraping**.

The application extracts book information from the **Books to Scrape** website using **Python**, **Requests**, and **BeautifulSoup**. It automatically visits all 50 pages of the website, collects book data, and stores it in a CSV file for further use and analysis.

---

## Objective

- Learn web scraping using Python.
- Extract data from a public website.
- Navigate through multiple web pages.
- Create a custom dataset.
- Save the extracted data into a CSV file.

---

## Website Used

https://books.toscrape.com/

---

## Technologies Used

- Python
- Requests
- BeautifulSoup4
- Pandas

---

## Libraries Required

Install the required libraries using:

```bash
py -m pip install requests beautifulsoup4 pandas
```

---

## Features

- Scrapes all 50 pages of the website.
- Collects book titles.
- Collects book prices.
- Collects book ratings.
- Stores the extracted data in a CSV file.
- Creates a custom dataset containing 1000 books.

---

## Project Structure

```
WebScraping_Project/
│
├── scraper.py
├── books.csv
├── analysis.py
├── charts.py
└── README.md
```

---

## How to Run the Project

### Step 1

Open the project folder in Visual Studio Code.

### Step 2

Install the required libraries:

```bash
py -m pip install requests beautifulsoup4 pandas
```

### Step 3

Run the scraper:

```bash
py scraper.py
```

### Step 4

The scraped dataset will be saved as:

```
books.csv
```

### Step 5 (Optional)

Run the analysis:

```bash
py analysis.py
```

### Step 6 (Optional)

Generate charts:

```bash
py charts.py
```

---

## Output

The project generates:

- books.csv
- Analysis results in the terminal
- Charts (if `charts.py` is executed)

---

## Author

**Pooja Yadav**

CodeAlpha Data Analytics Internship