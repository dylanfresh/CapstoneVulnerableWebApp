from flask import Blueprint

f = Blueprint(
    'forum',
    __name__,
    url_prefix='/forum'
)

from flask_app.app.forum import routes