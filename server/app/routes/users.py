from flask import Blueprint

users_bp = Blueprint('users', __name__, url_prefix='/users')

# CREATE
@users_bp.post("")
def add_user():
    pass

# READ
@users_bp.get("")
def get_user():
    pass

# UPDATE
@users_bp.post("")
def update_user():
    pass

# DELETE
@users_bp.delete("")
def delete_user():
    pass