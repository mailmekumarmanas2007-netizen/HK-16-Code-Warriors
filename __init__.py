from flask import Flask
from .config import Config
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from flask_bcrypt import Bcrypt
from flask_cors import CORS

# Initialize extensions

# These are the same objects that other modules will import. Placing them
# here guarantees a single module namespace regardless of how the package is
# executed (as a script or imported).

db = SQLAlchemy()
jwt = JWTManager()
bcrypt = Bcrypt()


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Enable CORS for the frontend if hosted separately
    CORS(app)

    # register extensions with the application
    db.init_app(app)
    jwt.init_app(app)
    bcrypt.init_app(app)

    # register blueprints
    from .routes.auth import auth_bp
    from .routes.dashboard import dashboard_bp
    from .routes.spoilage import spoilage_bp
    from .routes.market import market_bp
    from .routes.soil import soil_bp
    from .routes.settings import settings_bp
    from .routes.views import views_bp

    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(dashboard_bp, url_prefix='/api')
    app.register_blueprint(spoilage_bp, url_prefix='/api')
    app.register_blueprint(market_bp, url_prefix='/api')
    app.register_blueprint(soil_bp, url_prefix='/api')
    app.register_blueprint(settings_bp, url_prefix='/api')
    app.register_blueprint(views_bp)

    @app.route('/health')
    def health_check():
        return {'status': 'ok', 'message': 'AgroIntel API is running!'}

    with app.app_context():
        from .models import User, Crop, HarvestBatch, MarketPrice, SoilHealth
        db.create_all()

    return app
