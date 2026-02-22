from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required
from agrointel.ml.price_forecast import forecast_prices

market_bp = Blueprint('market', __name__)

@market_bp.route('/forecast-price/<crop_id>', methods=['GET'])
@jwt_required()
def forecast_price(crop_id):
    # In reality, fetch crop name from crop_id in DB
    crop_name = crop_id # Using ID as name for simplicity in mock
    result = forecast_prices(crop_name)
    return jsonify(result), 200
