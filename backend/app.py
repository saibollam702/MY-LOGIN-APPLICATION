from flask import Flask, request, jsonify
from flask_cors import CORS
from models import db, UserAccount, AdminAccount

app = Flask(__name__)
CORS(app)

app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:root@localhost:5432/user_db'
app.config['SQLALCHEMY_BINDS'] = {
    'user_db':  'postgresql://postgres:root@localhost:5432/user_db',
    'admin_db': 'postgresql://postgres:root@localhost:5432/admin_db'
}
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
with app.app_context():
    db.create_all()

@app.route('/api/register', methods=['POST'])
def register():
    data = request.json
    role = data.get('role')
    model = AdminAccount if role == 'admin' else UserAccount
    
    # Check if user already exists
    if model.query.filter((model.email == data.get('email')) | (model.phone == data.get('phone'))).first():
        return jsonify({"status": "error", "message": "User/Admin already exists!"}), 400

    new_user = model(
        name=data.get('name'),
        phone=data.get('phone'),
        email=data.get('email'),
        password=data.get('password') # In production, use hashing!
    )
    db.session.add(new_user)
    db.session.commit()
    return jsonify({"status": "success", "message": f"{role.capitalize()} Registered!"}), 201

@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    role = data.get('role')
    identifier = data.get('email') # Can be email or phone
    password = data.get('password')
    
    model = AdminAccount if role == 'admin' else UserAccount
    # Look for user by email OR phone
    user = model.query.filter(((model.email == identifier) | (model.phone == identifier)) & (model.password == password)).first()

    if user:
        return jsonify({"status": "success", "message": f"Welcome back, {user.name}!"}), 200
    else:
        return jsonify({"status": "error", "message": "Incorrect details. Please try again."}), 401

if __name__ == '__main__':
    app.run(debug=True, port=5000)