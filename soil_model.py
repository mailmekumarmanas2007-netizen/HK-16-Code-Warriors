def evaluate_soil_health(nitrogen, phosphorus, potassium, organic_matter, ph):
    """
    Evaluate basic soil health based on nutrients.
    """
    score = 100
    if ph < 6.0 or ph > 7.5:
        score -= 20
    if organic_matter < 2.0:
        score -= 15
    if nitrogen < 40:
        score -= 15
    if phosphorus < 20:
        score -= 10
    if potassium < 40:
        score -= 10
        
    return max(score, 0)
