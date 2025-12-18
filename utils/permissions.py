ADMINS = [123456789]  # ضع ID الأدمن هنا

def is_admin(user_id):
    return user_id in ADMINS
