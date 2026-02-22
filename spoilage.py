from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from agrointel.ml.spoilage_model import predict_spoilage_risk, optimize_storage_logs

spoilage_bp = Blueprint('spoilage', __name__)

@spoilage_bp.route('/predict-spoilage', methods=['POST'])
@jwt_required()
def predict_spoilage():
    data = request.get_json()
    crop = data.get('crop', 'Tomato')
    temp = data.get('storage_temp', 25)
    humidity = data.get('humidity', 70)
    days = data.get('days_stored', 0)
    
    result = predict_spoilage_risk(crop, temp, humidity, days)
    return jsonify(result), 200

@spoilage_bp.route('/optimize-storage', methods=['POST'])
@jwt_required()
def optimize_storage():
    data = request.get_json()
    crop = data.get('crop', 'Tomato')
    days = data.get('days_stored', 0)
    
    result = optimize_storage_logs(crop, days)
    return jsonify(result), 200
