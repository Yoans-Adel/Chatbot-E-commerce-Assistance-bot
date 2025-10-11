"""
User management module for roles and permissions
"""
class User:
    def __init__(self, username, role='user'):
        self.username = username
        self.role = role

class UserManager:
    def __init__(self):
        self.users = {}
        self.roles = ['admin', 'manager', 'support', 'user']

    def add_user(self, username, role='user'):
        if role not in self.roles:
            raise ValueError('Invalid role')
        self.users[username] = User(username, role)

    def get_user_role(self, username):
        user = self.users.get(username)
        return user.role if user else None

    def check_permission(self, username, permission):
        # Example: only admin can edit config
        if permission == 'edit_config':
            return self.get_user_role(username) == 'admin'
        return True

# Example usage:
# um = UserManager()
# um.add_user('admin', 'admin')
# print(um.check_permission('admin', 'edit_config'))
