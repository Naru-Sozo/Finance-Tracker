from flask import Blueprint, request, jsonify

from controllers.users_controller import UsersController

auth_bp = Blueprint('auth', __name__, url_prefix='/authentication')

@auth_bp.post('/login') # Token, check if user exists + password is correct
def login():
    data = request.get_json()
    return UsersController.verify_user(data)

@auth_bp.post('/signup') # create a new user, check if user already exists, hash password
def signup():
    data = request.get_json()
    user = UsersController.get_user(data.get('id'))
    if user:
        return jsonify({"message": "User already exists"}), 409
    return UsersController.create_user(data)