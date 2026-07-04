# Task 1 - Web Scraping using BeautifulSoup

## Objective
Scrape book information from a public website and create a structured dataset.

## Website Used
https://books.toscrape.com/

## Technologies Used
- Python
- Requests
- BeautifulSoup
- Pandas

## Features
- Connects to the website
- Extracts book title
- Extracts price
- Extracts rating
- Stores the data in a Pandas DataFrame
- Saves the data as a CSV file

## Output
A CSV file named `books_dataset.csv` containing:

- Title
- Price
- Rating

## How to Run

1. Install the required libraries:

```bash
pip install requests beautifulsoup4 pandas
```

2. Run the program:

```bash
python task1.py
```

## Files

```
Task1_WebScraping/
│── task1.py
│── books_dataset.csv
└── README.md
```

## Author

Thulasi Chowdaboyina