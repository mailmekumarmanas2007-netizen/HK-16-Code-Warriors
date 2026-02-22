import random

def predict_spoilage_risk(crop_name, storage_temp, humidity, days_stored):
    """
    Predict probability of spoilage within next X days.
    Output probability (0-1), Risk Level, and Confidence Score.
    This is a mock version for UI development. Look to replace with RandomForest trained model.
    """
    # Simple heuristic-based mock
    base_risk = 0.2
    if crop_name.lower() == 'tomato':
        base_risk += (days_stored * 0.05)
        if storage_temp > 20: base_risk += 0.2
        if humidity > 80: base_risk += 0.1
    elif crop_name.lower() == 'potato':
        base_risk += (days_stored * 0.02)
        if storage_temp > 15: base_risk += 0.1
        if humidity > 90: base_risk += 0.1
        
    risk_prob = min(max(base_risk + random.uniform(-0.05, 0.05), 0), 1)
    
    if risk_prob < 0.33:
        risk_level = "Low"
    elif risk_prob < 0.66:
        risk_level = "Medium"
    else:
        risk_level = "High"
        
    confidence = random.uniform(0.85, 0.98)
    
    return {
        "risk_probability": round(risk_prob, 2),
        "risk_level": risk_level,
        "confidence_score": round(confidence, 2)
    }

def optimize_storage_logs(crop_name, current_days):
    """
    Return optimal storage duration and recommended sell date.
    """
    max_days = 30 if crop_name.lower() == 'potato' else 14
    optimal_duration = max(max_days - current_days, 0)
    
    return {
        "optimal_storage_duration_days": optimal_duration,
        "recommended_sell_in_days": optimal_duration - 2 if optimal_duration > 2 else 0
    }
