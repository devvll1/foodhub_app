from flask_bcrypt import Bcrypt

bcrypt = Bcrypt()

def get_all_users(mysql):
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM users")
    users = cur.fetchall()
    cur.close()
    return users

def get_user_by_id(mysql, id):
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM users WHERE id=%s", (id,))
    user = cur.fetchone()
    cur.close()
    return user

def register_user(mysql, username, email, password):
    cur = mysql.connection.cursor()
    hashed_pw = bcrypt.generate_password_hash(password).decode('utf-8')
    cur.execute("INSERT INTO users (username, email, password) VALUES (%s, %s, %s)", (username, email, hashed_pw))
    mysql.connection.commit()
    cur.close()

def get_user_by_email(mysql, email,):
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM users WHERE email=%s", (email,))
    user = cur.fetchone()
    cur.close()
    return user

def create_user(mysql, username, email, password):
    cur = mysql.connection.cursor()
    hashed_pw = bcrypt.generate_password_hash(password).decode('utf-8')
    cur.execute("INSERT INTO users (username, email, password) VALUES (%s, %s, %s)", (username, email, hashed_pw))
    mysql.connection.commit()
    cur.close()

def update_user(mysql, id, username, email):
    cur = mysql.connection.cursor()
    cur.execute("UPDATE users SET username=%s, email=%s WHERE id=%s", (username, email, id))
    mysql.connection.commit()
    cur.close()

def delete_user(mysql, id):
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM users WHERE id=%s", (id,))
    mysql.connection.commit()
    cur.close()
