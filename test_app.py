import unittest
from app import app

class TestAPI(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_get_items(self):
        response = self.app.get('/items')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, [])

    def test_post_item(self):
        response = self.app.post('/items', json={"name": "Item 1", "price": 100})
        self.assertEqual(response.status_code, 201)
        self.assertIn("Item created", response.json["message"])

    def test_put_item(self):
        self.app.post('/items', json={"name": "Item 1", "price": 100})
        response = self.app.put('/items/0', json={"name": "Updated Item", "price": 150})
        self.assertEqual(response.status_code, 200)
        self.assertIn("Item updated", response.json["message"])

    def test_delete_item(self):
        self.app.post('/items', json={"name": "Item 1", "price": 100})
        response = self.app.delete('/items/0')
        self.assertEqual(response.status_code, 200)
        self.assertIn("Item deleted", response.json["message"])
    def test_invalid_post(self):
        # Mengirim data yang tidak valid ke endpoint POST
        response = self.app.post('/items', json={"invalid_key": "value"})
        self.assertEqual(response.status_code, 400)
        self.assertIn("Invalid input", response.json["message"])

if __name__ == '__main__':
    unittest.main()