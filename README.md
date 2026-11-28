# Live Query Filter System

A responsive web application that allows users to search and filter products dynamically.

## Features
- Live product search with debounce
- Multiple category filters
- Pagination
- Responsive product cards
- Loading indicator
- Flask REST API

## Technologies Used
- Python
- Flask
- Flask-CORS
- HTML
- CSS
- JavaScript

## API Endpoint

GET `/api/products`

### Query Parameters
- `search`: Search products by name
- `category`: Filter by category
- `page`: Select page number
- `limit`: Number of products per page

## Installation

Install dependencies:

`pip install -r requirements.txt`

Run the application:

`python app.py`

Open in your browser:

`http://127.0.0.1:5000/dashboard`
