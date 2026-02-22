from agrointel import db
from datetime import datetime

class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), default='farmer') # 'farmer' or 'admin'
    location = db.Column(db.String(100), nullable=True)
    soil_type = db.Column(db.String(50), nullable=True)
    profile_pic = db.Column(db.String(255), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    harvest_batches = db.relationship('HarvestBatch', backref='farmer', lazy=True)
    soil_health = db.relationship('SoilHealth', backref='farmer', lazy=True, uselist=False)

class Crop(db.Model):
    __tablename__ = 'crops'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    ideal_temp = db.Column(db.Float, nullable=True)
    ideal_humidity = db.Column(db.Float, nullable=True)
    
    # Relationships
    batches = db.relationship('HarvestBatch', backref='crop', lazy=True)
    prices = db.relationship('MarketPrice', backref='crop', lazy=True)

class HarvestBatch(db.Model):
    __tablename__ = 'harvest_batches'
    id = db.Column(db.Integer, primary_key=True)
    farmer_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    crop_id = db.Column(db.Integer, db.ForeignKey('crops.id'), nullable=False)
    harvest_date = db.Column(db.DateTime, default=datetime.utcnow)
    storage_temp = db.Column(db.Float, nullable=False)
    humidity = db.Column(db.Float, nullable=False)
    days_in_storage = db.Column(db.Integer, default=0)
    sold_date = db.Column(db.DateTime, nullable=True)
    spoilage_label = db.Column(db.Boolean, default=False) # True if spoiled

class MarketPrice(db.Model):
    __tablename__ = 'market_prices'
    id = db.Column(db.Integer, primary_key=True)
    crop_id = db.Column(db.Integer, db.ForeignKey('crops.id'), nullable=False)
    date = db.Column(db.Date, nullable=False)
    price = db.Column(db.Float, nullable=False)

class SoilHealth(db.Model):
    __tablename__ = 'soil_health'
    id = db.Column(db.Integer, primary_key=True)
    farmer_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, unique=True)
    nitrogen = db.Column(db.Float, nullable=False)
    phosphorus = db.Column(db.Float, nullable=False)
    potassium = db.Column(db.Float, nullable=False)
    organic_matter = db.Column(db.Float, nullable=False)
    pH = db.Column(db.Float, nullable=False)
    last_updated = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
