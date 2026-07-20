import jwt
from flask import Blueprint, request, jsonify, render_template, redirect, url_for, make_response, current_app
from datetime import datetime, timezone
from database import db
from models import User
from functools import wraps

auth_bp = Blueprint('auth', __name__)

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.cookies.get('access_token')
        
        if not token:
            if request.path.startswith('/api/'):
                return jsonify({"message": "Token is missing!"}), 401
            return redirect(url_for('auth.login_page'))

        try:
            data = jwt.decode(token, current_app.config['JWT_SECRET_KEY'], algorithms=["HS256"])
            current_user = User.query.get(data['user_id'])
            if not current_user:
                raise Exception("User not found")
        except jwt.ExpiredSignatureError:
            return jsonify({"message": "Token has expired!"}), 401
        except jwt.InvalidTokenError:
            return jsonify({"message": "Invalid token!"}), 401
        except Exception:
            return jsonify({"message": "Authentication failed!"}), 401

        return f(current_user, *args, **kwargs)
    return decorated

@auth_bp.route('/login', methods=['GET'])
def login_page():
    return render_template('login.html')

@auth_bp.route('/register', methods=['GET'])
def register_page():
    return render_template('register.html')

@auth_bp.route('/api/register', methods=['POST'])
def register():
    data = request.get_json() or request.form
    username = data.get('username')
    email = data.get('email')
    password = data.get('password')

    if not username or not email or not password:
        return jsonify({"message": "Missing required fields"}), 400

    if User.query.filter((User.username == username) | (User.email == email)).first():
        return jsonify({"message": "Username or Email already exists"}), 400

    new_user = User(username=username, email=email)
    new_user.set_password(password)
    
    db.session.add(new_user)
    db.session.commit()

    return jsonify({"message": "User registered successfully"}), 201

@auth_bp.route('/api/login', methods=['POST'])
def login():
    data = request.get_json() or request.form
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({"message": "Missing username or password"}), 400

    user = User.query.filter_by(username=username).first()

    if not user or not user.check_password(password):
        return jsonify({"message": "Invalid credentials"}), 401

    expiration = datetime.now(timezone.utc) + current_app.config['JWT_ACCESS_TOKEN_EXPIRES']
    token = jwt.encode(
        {"user_id": user.id, "exp": expiration},
        current_app.config['JWT_SECRET_KEY'],
        algorithm="HS256"
    )

    response = make_response(jsonify({"message": "Login successful", "redirect": url_for('user.dashboard_page')}))
    response.set_cookie(
        'access_token',
        token,
        httponly=True,
        secure=False, 
        samesite='Lax',
        expires=expiration
    )
    return response

@auth_bp.route('/api/logout', methods=['POST'])
def logout():
    response = make_response(jsonify({"message": "Logged out successfully", "redirect": url_for('auth.login_page')}))
    response.set_cookie('access_token', '', expires=0)
    return response