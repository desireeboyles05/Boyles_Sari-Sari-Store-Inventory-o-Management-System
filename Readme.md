Sari-Sari Store REST API

Project Overview

This project is a Flask REST API connected to a MySQL database for managing products in a sari-sari store. The API supports CRUD operations such as creating, reading, updating, and deleting products.

---

Features

- Get all products
- Get product by ID
- Add new product
- Update existing product
- Delete product
- Unit testing using unittest
- MySQL database integration

---

Technologies Used

- Python
- Flask
- Flask-MySQLdb
- MySQL
- XAMPP
- PyMySQL
- unittest

---

Installation Procedure

1. Clone the Repository

git clone https://github.com/yourusername/sari-sari-api.git

2. Open the Project Folder

cd sari-sari-api

3. Install Dependencies

pip install flask
pip install flask-mysqldb
pip install pymysql

---

Database Setup

1. Open XAMPP

Start:

- Apache
- MySQL

2. Open phpMyAdmin

Go to:
http://localhost/phpmyadmin

3. Create Database

Create a database named:

sari_sari_store

4. Create Products Table

Run this SQL code:

CREATE TABLE products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    product_name VARCHAR(255),
    price DECIMAL(10,2),
    stock INT
);

---

Running the API

Run the Flask application:

python api.py

If successful, it will run on:

http://127.0.0.1:5000

---

API Endpoints

Home Route

GET /

Get All Products

GET /products

Get Product by ID

GET /products/<id>

Add Product

POST /products

Sample JSON:

{
    "product_name": "Coffee",
    "price": 10,
    "stock": 20
}

Update Product

PUT /products/<id>

Delete Product

DELETE /products/<id>

---

Running Unit Tests

Run the test file:

python test_api.py

The tests include:

- Home route testing
- Get products testing
- Get single product testing
- Add product testing
- Update product testing
- Delete product testing

---

Dependencies

- Flask
- flask-mysqldb
- pymysql
- unittest

---

Enhancements

- Added complete CRUD functionality
- Added MySQL database integration
- Added API validation and error handling
- Added unit testing for API endpoints
- Improved JSON response handling

---

Author

Developed for educational purposes using Flask REST API and MySQL database integration.
