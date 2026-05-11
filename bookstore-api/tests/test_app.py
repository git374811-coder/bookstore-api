
import os
import unittest
from bookstore_api.app import app

class TestBookRoute(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()

    def test_get_book_route(self):
        response = self.app.get('/books')
        self.assertEqual(response.status_code, 200)

    def test_get_non_existent_book(self):
        response = self.app.get('/books/12345')
        self.assertEqual(response.status_code, 404)

if __name__ == '__main__':
    unittest.main()
