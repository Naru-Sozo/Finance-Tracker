from flask import Blueprint, request, jsonify

from controllers.users_controller import UsersController

users_bp = Blueprint('users', __name__, url_prefix='/users')

# CREATE
@users_bp.post("")
def add_user():
    data = request.get_json()
    return UsersController.create_user(data)

# READ
@users_bp.get("")
def get_user():
    return UsersController.get_user()

# UPDATE
@users_bp.put("")
def update_user():
    data = request.get_json()
    return UsersController.update_user(data)

# DELETE
@users_bp.delete("")
def delete_user():
    return UsersController.delete_user()

@users_bp.get("/health")
def check_user_api():
    return jsonify({"message": "Users route is functional"}), 200