from flask import render_template, request, redirect, url_for, current_app, session
from flask_app.app.main import bp
from flask_app.app.models import User

@bp.route('/')
def index():
    return render_template('index.html')

@bp.route('/forum')
def forum():
    return render_template('forum.html')

# DEMO LOGIN (no real auth)
@bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        action = request.form.get('action', 'login')

        if action == 'toggle':
            current_app.config["VULNERABLE"] = not current_app.config["VULNERABLE"]
            return redirect(url_for("main.login"))

        username = request.form.get('username', '')
        password = request.form.get('password', '')

        if current_app.config["VULNERABLE"]:
            result = f"Vulnerable: {username}"
        else:
            result = f"Secure: {username}"

        return render_template("login.html",
                               mode="VULNERABLE" if current_app.config["VULNERABLE"] else "SECURE",
                               result=result,
                               username=username, )

    return render_template("login.html",
                           mode="VULNERABLE" if current_app.config["VULNERABLE"] else "SECURE",
                           result=None,
                           username='', )

@bp.route('/profile')
def profile():
    user_id = request.args.get('id')

    user = User.query.get(int(user_id))

    if not user:
        return "User not found", 404

    if current_app.config["VULNERABLE"]:

        return render_template("profile.html", mode="VULNERABLE", user=user)

    else:
        if user.id != session.get('user_id'):
            return "403 Forbidden", 403

        return render_template("profile.html", mode="SECURE", user=user)


@bp.route('/admin')
def admin():
    if current_app.config["VULNERABLE"]:
        return render_template("admin.html", mode="VULNERABLE")

    else:
        if session.get('role') != "admin":
            return "403 Forbidden", 403

        return render_template("admin.html", mode="SECURE")
