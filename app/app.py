from flask import Flask, render_template, request, redirect, url_for
from werkzeug.security import generate_password_hash
from flask_jwt_extended import JWTManager, create_access_token
from flask_cors import CORS
from db import engine
from models import users, analysis_history, model_performance

app = Flask(__name__)


CORS(app)

app.config['SECRET_KEY'] = 'secret'
app.config['JWT_SECRET_KEY'] = 'jwt-secret'

jwt = JWTManager(app)



@app.route('/')
def home():
    return render_template('login.html')


CORS(app)

@app.route('/profile')
def profile():
    token = request.args.get('token')
    return f"Profile page. Token: {token}"



@app.route('/api/analyze', methods=['POST'])
def analyze():

    data = request.get_json()
    text = data.get("text", "")

    if "good" in text.lower():
        sentiment = "positive"
    elif "bad" in text.lower():
        sentiment = "negative"
    else:
        sentiment = "neutral"

    return {"sentiment": sentiment}


@app.route('/api/auth/register', methods=['POST'])
def api_register():

    data = request.get_json()

    username = data.get("username")
    email = data.get("email")
    password = data.get("password")

    hashed_pw = generate_password_hash(password)

    with engine.begin() as conn:

        # check if user exists
        existing = conn.execute(
            users.select().where(users.c.email == email)
        ).fetchone()

        if existing:
            return {"message": "User already exists"}, 400

        # insert user into DB
        result = conn.execute(
            users.insert().values(
                username=username,
                email=email,
                password_hash=hashed_pw
            ).returning(users.c.id)
        )

        user_id = result.fetchone()[0]

    return {
        "message": "User created",
        "user_id": user_id
    }

if __name__ == '__main__':
    app.run(debug=True)