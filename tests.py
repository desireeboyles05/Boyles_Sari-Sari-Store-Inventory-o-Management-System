import unittest
from api import app, mysql


class StoreTests(unittest.TestCase):

    def setUp(self):
        app.config["TESTING"] = True
        self.app = app.test_client()

        cur = mysql.connection.cursor()

        cur.execute("""
            INSERT INTO products
            (product_name, price, stock)
            VALUES
            ('Test Product', 10, 20)
        """)

        mysql.connection.commit()

        self.product_id = cur.lastrowid

        cur.close()

    def test_home(self):
        response = self.app.get("/")
        self.assertEqual(response.status_code, 200)

    def test_get_products(self):
        response = self.app.get("/products")
        self.assertEqual(response.status_code, 200)

    def test_get_single_product(self):
        response = self.app.get(f"/products/{self.product_id}")
        self.assertEqual(response.status_code, 200)

    def test_add_product(self):
        response = self.app.post(
            "/products",
            json={
                "product_name": "Coffee",
                "price": 10,
                "stock": 20
            }
        )

        self.assertEqual(response.status_code, 201)

    def test_update_product(self):
        response = self.app.put(
            f"/products/{self.product_id}",
            json={
                "product_name": "Updated Coffee",
                "price": 15,
                "stock": 30
            }
        )

        self.assertEqual(response.status_code, 200)

    def test_delete_product(self):
        response = self.app.delete(
            f"/products/{self.product_id}"
        )

        self.assertEqual(response.status_code, 200)


if __name__ == "__main__":
    unittest.main()
