from flask import render_template, request, redirect, session, flash
from models.models import *
from models.models import bcrypt   
from functools import wraps

def register_routes(app, mysql):
    app.secret_key = "your_secret_key"

    # simple login-required decorator
    def login_required(f):
        @wraps(f)
        def decorated(*args, **kwargs):
            if 'id' not in session:
                flash('Please log in to access that page.', 'error')
                return redirect('/login')
            return f(*args, **kwargs)
        return decorated

    @app.route('/')
    def index():
        users = get_all_users(mysql)
        return render_template('index.html', users=users, edit_user=None)

    @app.route('/sign_up')
    def sign_up():
        return render_template('sign_up.html')
    
    @app.route('/home')
    @login_required
    def home():
        return render_template('home.html')

    @app.route('/user_table')
    @login_required
    def user_table():
        users = get_all_users(mysql)
        return render_template('user_table.html', users=users, edit_user=None)
    
    @app.route('/logout')
    def logout():
        session.clear()
        return redirect('/')

    @app.route('/register', methods=['POST'])
    def register():
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        confirm = request.form.get('confirm', '')

        if not username or not email or not password:
            flash('All fields are required', 'error')
            return redirect('/sign_up')

        if password != confirm:
            flash('Passwords do not match', 'error')
            return redirect('/sign_up')

        if get_user_by_email(mysql, email):
            flash('Email is already registered', 'error')
            return redirect('/sign_up')

        # register_user() in models will hash the password using bcrypt
        register_user(mysql, username, email, password)
        flash('Registration successful. You can now log in.', 'success')
        return redirect('/login')
    
    @app.route('/login', methods=['GET', 'POST'])
    def login():
        if request.method == 'POST':
            email = request.form['email']
            password = request.form['password']
            
            user = get_user_by_email(mysql, email)
            if user:
                stored_password = user[3]  # id, username, email, password
                if bcrypt.check_password_hash(stored_password, password):
                    session['id'] = user[0]
                    session['username'] = user[1]
                    session['email'] = user[2]
                    return redirect('/home')
                else:
                    flash("Email or password does not match!", "error")
            else:
                flash("Email or password does not match!", "error")
        
        return render_template('log_in.html')
    

    @app.route('/add', methods=['POST'])
    @login_required
    def add_user_route():
        create_user(mysql, request.form['username'], request.form['email'], request.form['password'])
        return redirect('/user_table')

    @app.route('/delete/<int:id>')
    @login_required
    def delete_user_route(id):
        delete_user(mysql, id)
        return redirect('/user_table')

    @app.route('/edit/<int:id>')
    @login_required
    def edit_user_route(id):
        edit_user = get_user_by_id(mysql, id)
        users = get_all_users(mysql)
        return render_template('user_table.html', users=users, edit_user=edit_user)

    @app.route('/update/<int:id>', methods=['POST'])
    @login_required
    def update_user_route(id):
        update_user(mysql, id, request.form['username'], request.form['email'])
        return redirect('/user_table')
