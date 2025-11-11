import unittest
from login import login

class TestLogin(unittest.TestCase):
    def test_correct_credentials(self):
        self.assertEqual(login("user", "pass"), "Login successful")

    def test_wrong_password(self):
        self.assertEqual(login("user", "wrong"), "Login failed")

    def test_wrong_username(self):
        self.assertEqual(login("wrong", "pass"), "Login failed")

if __name__ == "__main__":
    unittest.main()
