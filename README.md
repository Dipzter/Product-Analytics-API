# Product Analytics API

A lightweight Flask API that exposes product analytics from a large Amazon e-commerce dataset using pandas.

## Overview

This project is a Flask-based API that serves analytics from a large Amazon e-commerce dataset.

The API provides endpoints that return product insights such as:

- number of products per category
- average price by category
- top-performing products based on ratings and review counts

The project demonstrates backend API development and data analysis using Python, Flask, and pandas. The application can also be run inside a Docker container for reproducible execution.

---
## Tools Used

- Python
- Flask
- pandas
- Docker

---
## Project Structure

product-analytics-api/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── README.md
└── .gitignore

---
## API Endpoints

### `/`

Returns a status message and lists available endpoints.

---
### `/category-counts`

Returns the number of products in each category.

---
### `/category-prices`

Returns the average product price per category.

---
### `/top-products`

Returns the top 5 products in each category based on:

- highest average rating
- highest review count (tie breaker)

---
## How to Run Locally

1. Download the dataset from Kaggle:

https://www.kaggle.com/datasets/sharmajicoder/amazon-e-commerce

2. Place the dataset in the project folder:

amazon_ecommerce.csv

3. Run the application:

python app.py

4. Open in your browser:

http://127.0.0.1:5000/

---
## Running with Docker

Build the Docker image:

docker build -t product-api .

Run the container:

docker run --rm -p 5000:5000 -v "${PWD}:/app" product-api

---
## Testing the API

You can test the endpoints using a browser or curl.

### Get API status

curl http://127.0.0.1:5000/

### Get product counts per category

curl http://127.0.0.1:5000/category-counts

### Get average prices by category

curl http://127.0.0.1:5000/category-prices

### Get top products per category

curl http://127.0.0.1:5000/top-products

---
## Dataset Note

The dataset is not included in this repository because it exceeds GitHub's file size limit.

Please download the dataset from Kaggle and place it in the project directory before running the API.