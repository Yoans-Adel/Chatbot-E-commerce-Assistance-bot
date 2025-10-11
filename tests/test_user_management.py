import unittest
from user_management import UserManager

class TestUserManager(unittest.TestCase):
    def test_add_user_and_role(self):
        um = UserManager()
        um.add_user('admin', 'admin')
        self.assertEqual(um.get_user_role('admin'), 'admin')
        self.assertTrue(um.check_permission('admin', 'edit_config'))

if __name__ == '__main__':
    unittest.main()
