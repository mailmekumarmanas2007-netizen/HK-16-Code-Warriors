from flask import Blueprint, render_template

views_bp = Blueprint('views', __name__)

@views_bp.route('/')
def index():
    return render_template('index.html')

@views_bp.route('/login')
def login():
    return render_template('login.html')

@views_bp.route('/register')
def register():
    return render_template('register.html')

@views_bp.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@views_bp.route('/spoilage-dashboard')
def spoilage_dashboard():
    return render_template('spoilage_dashboard.html')

@views_bp.route('/price-forecast-dashboard')
def price_dashboard():
    return render_template('price_dashboard.html')

@views_bp.route('/soil-health-dashboard')
def soil_dashboard():
    return render_template('soil_dashboard.html')

@views_bp.route('/settings')
def settings():
    return render_template('settings.html')
