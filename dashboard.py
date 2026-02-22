from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from agrointel.models import User, HarvestBatch, MarketPrice, SoilHealth

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/dashboard-data', methods=['GET'])
@jwt_required()
def get_dashboard_data():
    current_user_id = get_jwt_identity()
    user = User.query.get(current_user_id)
    
    if not user:
        return jsonify({'message': 'User not found'}), 404
        
    # In a real app we would query the database for the user's soil health, batches, etc.
    # For now, we will return some mock data to structure the UI.
    
    mock_data = {
        'user': {
            'name': user.name,
            'location': user.location,
            'role': user.role,
            'profile_pic': user.profile_pic,
            'soil_type': user.soil_type
        },
        'soil_health': {
            'score': 78,
            'nitrogen': 45,
            'phosphorus': 30,
            'potassium': 50,
            'organic_matter': 3.2,
            'pH': 6.5
        },
        'active_batches': [
            {
                'crop_name': 'Tomato',
                'harvest_date': '2023-10-01',
                'storage_temp': 28,
                'humidity': 85,
                'days_in_storage': 5,
                'spoilage_risk_score': 0.65 # High
            },
            {
                'crop_name': 'Potato',
                'harvest_date': '2023-10-02',
                'storage_temp': 15,
                'humidity': 60,
                'days_in_storage': 4,
                'spoilage_risk_score': 0.12 # Low
            }
        ],
        'price_forecast': {
            'labels': ['Day 1', 'Day 2', 'Day 3', 'Day 4', 'Day 5', 'Day 6', 'Day 7'],
            'tomato_prices': [30, 32, 29, 35, 38, 36, 40],
            'potato_prices': [15, 15, 16, 15, 14, 15, 16]
        },
        'recommendations': {
            'sell': 'Alert: High spoilage risk for Tomato batch. Consider selling immediately.',
            'next_crop': 'Based on soil profile, consider planting Legumes next season to restore Nitrogen.'
        },
        'financial_risk_score': 45 # Moderate risk
    }

    return jsonify(mock_data), 200
