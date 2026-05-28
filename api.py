import pymysql
pymysql.install_as_MySQLdb()

from flask import Flask, make_response, jsonify, request
from flask_mysqldb import MySQL

app = Flask(__name__)

app.config["MYSQL_HOST"] = "localhost"
app.config["MYSQL_USER"] = "root"
app.config["MYSQL_PASSWORD"] = ""
app.config["MYSQL_DB"] = "sari_sari_store"

app.config["MYSQL_CURSORCLASS"] = "DictCursor"

mysql = MySQL(app)


@app.route("/")
def home():
    return "<h1>Sari-Sari Store API</h1>"


# GET ALL PRODUCTS
@app.route("/products", methods=["GET"])
def get_products():

    cur = mysql.connection.cursor()

    cur.execute("SELECT * FROM products")

    data = cur.fetchall()

    cur.close()

    return make_response(jsonify(data), 200)


# GET PRODUCT BY ID
@app.route("/products/<int:id>", methods=["GET"])
def get_product(id):

    cur = mysql.connection.cursor()

    cur.execute(
        "SELECT * FROM products WHERE id = %s",
        (id,)
    )

    data = cur.fetchall()

    cur.close()

    if not data:
        return make_response(
            jsonify({"error": "Product not found"}),
            404
        )

    return make_response(jsonify(data), 200)


# ADD PRODUCT
@app.route("/products", methods=["POST"])
def add_product():

    info = request.get_json()

    if not info:
        return make_response(
            jsonify({"error": "No input data"}),
            400
        )

    product_name = info.get("product_name")
    price = info.get("price")
    stock = info.get("stock")

    if not product_name or price is None or stock is None:
        return make_response(
            jsonify({"error": "Missing fields"}),
            400
        )

    cur = mysql.connection.cursor()

    cur.execute(
        """
        INSERT INTO products
        (product_name, price, stock)
        VALUES (%s, %s, %s)
        """,
        (product_name, price, stock)
    )

    mysql.connection.commit()

    cur.close()

    return make_response(
        jsonify({
            "message": "Product added successfully"
        }),
        201
    )


# UPDATE PRODUCT
@app.route("/products/<int:id>", methods=["PUT"])
def update_product(id):

    info = request.get_json()

    cur = mysql.connection.cursor()

    cur.execute(
        """
        UPDATE products
        SET product_name = %s,
            price = %s,
            stock = %s
        WHERE id = %s
        """,
        (
            info["product_name"],
            info["price"],
            info["stock"],
            id
        )
    )

    mysql.connection.commit()

    rows_affected = cur.rowcount

    cur.close()

    if rows_affected == 0:
        return make_response(
            jsonify({"error": "Product not found"}),
            404
        )

    return make_response(
        jsonify({
            "message": "Product updated successfully"
        }),
        200
    )


# DELETE PRODUCT
@app.route("/products/<int:id>", methods=["DELETE"])
def delete_product(id):

    cur = mysql.connection.cursor()

    cur.execute(
        "DELETE FROM products WHERE id = %s",
        (id,)
    )

    mysql.connection.commit()

    rows_affected = cur.rowcount

    cur.close()

    if rows_affected == 0:
        return make_response(
            jsonify({"error": "Product not found"}),
            404
        )

    return make_response(
        jsonify({
            "message": "Product deleted successfully"
        }),
        200
    )


if __name__ == "__main__":
    app.run(debug=True)
    



