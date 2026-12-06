from flask import jsonify
from flask_jwt_extended import create_access_token

from extensions import db
from utils.auth import get_current_user_id, hash_password, verify_password
from models.users import Users
from schemas.users_schema import user_schema

class UsersController:
    current_user = get_current_user_id()

    # Create a new user - Confirm schema-> Hash pass-> Create user-> Add to db
    def create_user(cls, data):
        payload = user_schema.load(data)
        if payload:
            payload['password'] = hash_password(payload['password'])
            new_user = Users(**payload)
            db.session.add(new_user)
            db.session.commit()
            return jsonify(new_user), 200
        return jsonify({"message": "Inavlid data in request"}), 400

    # Get one user by ID
    def get_user(cls):
        return Users.query.filter_by(id=cls.current_user).first(), 200
    
    # Get all users
    def all_users(cls):
        return Users.query.all(), 200

    # update user
    def update_user(cls, data):
        payload = user_schema.load(data)
        if payload:
            user = Users.query.filter_by(email=payload['email']).first()
            user.name = payload['name']
            user.email = payload['email']
            user.password_hash = hash_password(payload['password'])
            db.session.commit()
            return user
        return jsonify({"message": "Invalid data in request"}), 400     

    # delete current-user
    def delete_user(cls):
        user = Users.query.filter_by(id=cls.current_user).first()
        if user:
            db.session.delete(user)
            db.session.commit()
            return jsonify({"message": "User deleted successfully"})
        return jsonify({"message": "User not found"}), 404

    # delete user (Admin)
    # def admin_delete_user(cls, user_id):
    #     user = Users.query.filter_by(id=user_id).first()
    #     if user:
    #         db.session.delete(user)
    #         db.session.commit()
    #         return jsonify({"message": "User deleted successfully"})
        
    # check login details
    def verify_user(cls, data):
        payload = user_schema.load(data)
        if payload:
            user = Users.query.filter_by(email=payload['email']).first()
            if verify_password(user.password, payload['password_hash']):
                token = create_access_token(identity=str(user.id), additional_claims={
                                'email': user.email,
                                'id': user.id,
                                'name': user.name
                            })
                return jsonify({f"message": "Login successful. Welcome back {user.name}", 'token': token})
        return jsonify({"message": "Invalid password or email"})