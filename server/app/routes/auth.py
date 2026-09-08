from flask import Blueprint, request, jsonify

auth_bp = Blueprint('auth', __name__, url_prefix='/authentication')

@auth_bp.post('/login') # Token, check if user exists + password is correct
def login():
    data = request.get_json()
    

@auth_bp.post('/signup') # create a new user, check if user already exists, hash password
def signup():
    pass