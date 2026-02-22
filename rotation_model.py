from agrointel.ml.soil_model import evaluate_soil_health

def recommend_crop_rotation(nitrogen, phosphorus, potassium, organic_matter, ph, last_crops):
    """
    Recommend next crop to plant based on current soil and last crops.
    """
    soil_score = evaluate_soil_health(nitrogen, phosphorus, potassium, organic_matter, ph)
    
    # Simple rule based mock
    if nitrogen < 30 or "Corn" in last_crops:
        recommendation = "Legumes (Beans/Peas)"
        reason = "Fixes nitrogen in the soil."
        improvement = "+15 Nitrogen"
    elif ph < 6.0:
        recommendation = "Potato"
        reason = "Tolerates slightly acidic soil."
        improvement = "Minimal"
    else:
        recommendation = "Tomato"
        reason = "Soil conditions are optimal."
        improvement = "High Yield expected"
        
    return {
        "recommended_crop": recommendation,
        "reasoning": reason,
        "soil_health_score_current": soil_score,
        "projected_improvement": improvement,
        "long_term_profitability_estimate": "High" if soil_score > 70 else "Medium"
    }
