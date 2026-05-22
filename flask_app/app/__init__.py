from flask import Flask
from .config import Config
from .extensions import db, migrate
from flask_app.app.seed import seed_data


def create_app(): #config_class=Config
    '''Function to use as a factory and house all the blueprints'''
    app = Flask(__name__)
    app.config.from_object(Config)

    # database set up
    db.init_app(app)
    migrate.init_app(app, db)

    # Initialize Flask extensions here
    print(db)
    print(app)
    print(app.extensions)

    # Register blueprints here
    from flask_app.app.main import bp as main_bp
    app.register_blueprint(main_bp)

    from flask_app.app.forum import f as forum
    app.register_blueprint(forum)

    with app.app_context():
        seed_data()

    # Home page route (non-blueprint is OK)
    @app.route('/')
    def index():
        return "Home page (replace with template later)"
    
    # create db tables
    with app.app_context():
            db.create_all()

    return app

# establish admin login information
def seed_admin(app, db):
    with app.app_context():
        from .models import User

        existing = User.query.filter_by(username="admin").first()

        if not existing:
            admin = User(username="admin", password="password")
            db.session.add(admin)
            db.session.commit()
            print("Default admin user created.")
            
