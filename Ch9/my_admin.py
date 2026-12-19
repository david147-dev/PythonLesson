from admin1 import Admin

admin = Admin('Mg', 'Kaung', 23, 'Yangon', 'mgk')
admin.describe_user()

admin.privileges.privileges = ['can add post', 'can delete post', 'can ban user']
admin.privileges.show_privileges()