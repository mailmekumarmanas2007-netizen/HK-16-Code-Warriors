from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity

# All imports that rely on the application or database must use the
# package namespace (`agrointel`) so that the same instances of `db`,
# `bcrypt`, etc. are used everywhere.  We import inside view functions to
# avoid initialization order issues.
auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    # import inside function to ensure app/DB initialization has occurred
    # import the application extensions and models using the package name
    from agrointel import db, bcrypt
    from agrointel.models import User

    data = request.get_json()
    if not data:
        return jsonify({'message': 'No input data provided'}), 400

    name = data.get('name')
    phone = data.get('phone')
    password = data.get('password')
    role = data.get('role', 'farmer')
    location = data.get('location')
    soil_type = data.get('soil_type')

    if not name or not phone or not password:
        return jsonify({'message': 'Name, phone, and password are required'}), 400

    if not phone.startswith('+91') or len(phone) != 13 or not phone[3:].isdigit():
        return jsonify({'message': 'Phone number must be in the format +91XXXXXXXXXX'}), 400

    if location and 'india' not in location.lower():
        return jsonify({'message': 'Service is only available for locations in India'}), 400

    # perform query within request context (should already exist)
    if User.query.filter_by(phone=phone).first():
        return jsonify({'message': 'User with that phone number already exists'}), 400

    hashed_pw = bcrypt.generate_password_hash(password).decode('utf-8')
    
    new_user = User(
        name=name,
        phone=phone,
        password_hash=hashed_pw,
        role=role,
        location=location,
        soil_type=soil_type
    )
    db.session.add(new_user)
    db.session.commit()

    access_token = create_access_token(identity=str(new_user.id))
    return jsonify({
        'message': 'User registered successfully',
        'access_token': access_token,
        'user': {
            'id': new_user.id,
            'name': new_user.name,
            'role': new_user.role
        }
    }), 201

@auth_bp.route('/login', methods=['POST'])
def login():
    from agrointel import bcrypt
    from agrointel.models import User

    data = request.get_json()
    if not data:
        return jsonify({'message': 'No input data provided'}), 400

    phone = data.get('phone')
    password = data.get('password')

    user = User.query.filter_by(phone=phone).first()

    if user and bcrypt.check_password_hash(user.password_hash, password):
        access_token = create_access_token(identity=str(user.id))
        return jsonify({
            'message': 'Login successful',
            'access_token': access_token,
            'user': {
                'id': user.id,
                'name': user.name,
                'role': user.role
            }
        }), 200

    return jsonify({'message': 'Invalid phone number or password'}), 401

@auth_bp.route('/protected', methods=['GET'])
@jwt_required()
def protected():
    from agrointel.models import User
    current_user_id = get_jwt_identity()
    user = User.query.get(current_user_id)
    return jsonify({
        'message': 'This is a protected route.',
        'user_id': user.id,
        'phone': user.phone
    }), 200

@auth_bp.route('/logout', methods=['POST'])
@jwt_required()
def logout():
    # In a fully stateless JWT setup without a blocklist, logout is handled client-side
    # by deleting the token. If we used a blocklist, we would add the token to the blocklist here.
    return jsonify({'message': 'Logged out successfully (remove token from client)'}), 200
