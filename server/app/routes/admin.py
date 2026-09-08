from flask import Blueprint

admin_bp = Blueprint('admin', __name__, url_prefix='/users/admin')

# CREATE
@admin_bp.post("")
def add_admin():
    pass

# READ
@admin_bp.get("")
def get_admin():
    pass

# UPDATE
@admin_bp.put("")
def update_admin():
    pass

# DELETE
@admin_bp.delete("")
def delete_admin():
    pass
