import unittest
from app import get_message

class TestApp(unittest.TestCase):
    def test_get_message(self):
        self.assertEqual(get_message(), "Hello from DVP Week 12 CI/CD Pipeline!")

if __name__ == "__main__":
    unittest.main()
