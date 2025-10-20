from flask import Flask
from flask_mysqldb import MySQL
from controllers.controllers import register_routes
from models.models import bcrypt

app = Flask(__name__)
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''
app.config['MYSQL_DB'] = 'fastfood_db'

mysql = MySQL(app)
bcrypt.init_app(app)

register_routes(app, mysql)

if __name__ == '__main__':
    app.run(debug=True)