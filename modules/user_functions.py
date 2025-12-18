# user_functions.py

# دالة لإرجاع معلومات المستخدم
def get_user_info(user_id, db_connection):
    cursor = db_connection.cursor()
    cursor.execute("SELECT username, points FROM users WHERE user_id=?", (user_id,))
    result = cursor.fetchone()
    if result:
        return {"username": result[0], "points": result[1]}
    return None

# دالة لتحديث نقاط المستخدم
def update_user_points(user_id, points, db_connection):
    cursor = db_connection.cursor()
    cursor.execute("UPDATE users SET points=? WHERE user_id=?", (points, user_id))
    db_connection.commit()
    return True

# دالة لإنشاء مستخدم جديد إذا لم يكن موجود
def create_user_if_not_exists(user_id, username, db_connection):
    cursor = db_connection.cursor()
    cursor.execute("SELECT user_id FROM users WHERE user_id=?", (user_id,))
    if cursor.fetchone() is None:
        cursor.execute("INSERT INTO users (user_id, username, points) VALUES (?, ?, ?)", (user_id, username, 0))
        db_connection.commit()
