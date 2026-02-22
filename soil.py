from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from agrointel.ml.rotation_model import recommend_crop_rotation

soil_bp = Blueprint('soil', __name__)

@soil_bp.route('/recommend-crop', methods=['POST'])
@jwt_required()
def recommend_crop():
    data = request.get_json()
    n = data.get('nitrogen', 40)
    p = data.get('phosphorus', 20)
    k = data.get('potassium', 40)
    om = data.get('organic_matter', 2.0)
    ph = data.get('pH', 6.5)
    last_crops = data.get('last_crops', [])
    
    result = recommend_crop_rotation(n, p, k, om, ph, last_crops)
    return jsonify(result), 200
