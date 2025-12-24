from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:@localhost/BloggingHub'
#app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://root:password@localhost/BloggingHub'
db = SQLAlchemy(app)


class Contact(db.Model):
    __tablename__ = 'contact-data'
    sno = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    phonenum = db.Column(db.String(80), nullable=False)
    message = db.Column(db.String(120), nullable=False)


@app.route("/")
def home():
    return render_template('index.html')

@app.route("/about")
def about():
    return render_template('about.html')

@app.route("/contact", methods = ['GET', 'POST'])
def contact():
    if (request.method=='POST'):
        name = request.form.get('name')
        email = request.form.get('email')
        phonenum = request.form.get('phone')
        message = request.form.get('msg')
        entry = Contact(name=name,email=email, phonenum=phonenum, message=message)
        db.session.add(entry)
        db.session.commit()
    return render_template('contact.html')

app.run(debug=True)