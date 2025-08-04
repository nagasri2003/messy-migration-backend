import bcrypt
from app.models import db, User

def create_user(data):
    pw_hash = bcrypt.hashpw(data['password'].encode(), bcrypt.gensalt())
    user = User(name=data['name'], email=data['email'], password_hash=pw_hash.decode())
    db.session.add(user); db.session.commit()
    return user

def authenticate(email, password):
    user = User.query.filter_by(email=email).first()
    if user and bcrypt.checkpw(password.encode(), user.password_hash.encode()):
        return user
    return None
