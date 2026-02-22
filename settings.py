from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

settings_bp = Blueprint('settings', __name__)

@settings_bp.route('/settings/update', methods=['PUT', 'POST'])
@jwt_required()
def update_settings():
    from agrointel import db
    from agrointel.models import User
    
    current_user_id = get_jwt_identity()
    user = User.query.get(current_user_id)
    
    if not user:
        return jsonify({'message': 'User not found'}), 404
        
    import os
    import werkzeug.utils
    from flask import current_app

    # Handle FormData or JSON
    if request.is_json:
        data = request.get_json() or {}
        name = data.get('name')
        location = data.get('location')
        soil = data.get('soil_type')
    else:
        name = request.form.get('name')
        location = request.form.get('location')
        soil = request.form.get('soil_type')
        
    if name:
        user.name = name
    if location is not None:
        user.location = location
    if soil:
        user.soil_type = soil

    if 'profile_pic' in request.files:
        pic = request.files['profile_pic']
        if pic.filename != '':
            filename = werkzeug.utils.secure_filename(f"user_{user.id}_{pic.filename}")
            upload_folder = os.path.join(current_app.root_path, 'static', 'uploads')
            os.makedirs(upload_folder, exist_ok=True)
            pic.save(os.path.join(upload_folder, filename))
            user.profile_pic = f"/static/uploads/{filename}"
        
    db.session.commit()
    
    return jsonify({
        'message': 'Profile updated successfully',
        'user': {
            'id': user.id,
            'name': user.name,
            'location': user.location,
            'soil_type': user.soil_type,
            'profile_pic': user.profile_pic
        }
    }), 200
