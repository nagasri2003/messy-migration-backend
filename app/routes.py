from flask import Blueprint, request, jsonify
from app.schemas import UserCreateSchema
from marshmallow import ValidationError
from app.services import create_user, authenticate
from app.models import db, User

bp = Blueprint('users', __name__)

@bp.route('/users', methods=['POST'])
def post_users():
    try:
        data = UserCreateSchema().load(request.json)
    except ValidationError as e:
        return jsonify({'errors': e.messages}), 400
    user = create_user(data)
    return jsonify({'id': user.id, 'name': user.name, 'email': user.email}), 201

@bp.route('/login', methods=['POST'])
def login():
    creds = request.json
    user = authenticate(creds.get('email'), creds.get('password'))
    if not user:
        return jsonify({'error': 'Invalid credentials'}), 401
    return jsonify({'id': user.id, 'email': user.email}), 200

@bp.route('/users', methods=['GET'])
def list_users():
    users = User.query.all()
    return jsonify([{'id': u.id, 'name': u.name, 'email': u.email} for u in users])

@bp.route('/user/<int:user_id>', methods=['GET', 'PUT', 'DELETE'])
def user_detail(user_id):
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'Not found'}), 404
    if request.method == 'GET':
        return jsonify({'id': user.id, 'name': user.name, 'email': user.email})
    if request.method == 'PUT':
        data = request.json
        user.name = data.get('name', user.name)
        user.email = data.get('email', user.email)
        db.session.commit()
        return jsonify({'message': 'Updated'})
    if request.method == 'DELETE':
        db.session.delete(user); db.session.commit()
        return jsonify({'message': 'Deleted'})
