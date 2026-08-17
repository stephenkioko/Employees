from app import db
from flask_login import UserMixin

class Users(UserMixin,db.Model):
    id=db.Column(db.Integer,primary_key=True)
    username=db.Column(db.String(50),nullable=False)
    email = db.Column(db.String(100), nullable= False, unique=True)
    password = db.Column(db.String, nullable=False)

    def __repr__(self):
        return f'<User {self.username}>'

class Employees(UserMixin,db.Model):
    id=db.Column(db.Integer, primary_key=True)
    name=db.Column(db.String(100), nullable=False)
    department=db.Column(db.String(50),nullable=False)
    salary=db.Column(db.Integer,nullable=False)

    def __repr__(self):
        return f"<Employee {self.name}>"