from admin import Admin

admin = Admin('David', 'Kaung', 23, 'Yangon', 'david')
admin.describe_user()

admin.privileges.privileges = ['can add post', 'can delete post', 'can ban user']
admin.privileges.show_privileges()