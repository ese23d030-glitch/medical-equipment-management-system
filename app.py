from flask import Flask, render_template, request, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret123'
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:root@localhost:3306/medical_equipment_db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# 模型
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    real_name = db.Column(db.String(100))
    role = db.Column(db.String(20), nullable=False)
    last_login = db.Column(db.DateTime)

class Device(db.Model):
    device_no = db.Column(db.String(50), primary_key=True)
    device_name = db.Column(db.String(100), nullable=False)
    model = db.Column(db.String(100))
    device_category = db.Column(db.String(50))
    dept_name = db.Column(db.String(50))
    purchase_price = db.Column(db.Numeric(12,2))
    purchase_date = db.Column(db.Date)
    maintain_cycle = db.Column(db.Integer)
    status = db.Column(db.String(20))
    create_time = db.Column(db.DateTime, default=datetime.utcnow)

class Maintenance(db.Model):
    record_id = db.Column(db.Integer, primary_key=True)
    device_no = db.Column(db.String(50), db.ForeignKey('device.device_no'))
    maintain_type = db.Column(db.String(50))
    maintain_date = db.Column(db.Date)
    operator = db.Column(db.String(100))
    content = db.Column(db.Text)
    conclusion = db.Column(db.String(100))
    next_maintain_date = db.Column(db.Date)

class Fault(db.Model):
    fault_id = db.Column(db.Integer, primary_key=True)
    fault_no = db.Column(db.String(30), unique=True)
    device_no = db.Column(db.String(50), db.ForeignKey('device.device_no'))
    report_dept = db.Column(db.String(50))
    reporter = db.Column(db.String(50))
    fault_desc = db.Column(db.Text)
    report_time = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20))
    repair_method = db.Column(db.Text)
    finish_time = db.Column(db.DateTime)

# 路由
@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        u = request.form['username']
        p = request.form['password']
        user = User.query.filter_by(username=u).first()
        if user and check_password_hash(user.password_hash, p):
            session['user_id'] = user.id
            return redirect(url_for('index'))
    return render_template('login.html')

@app.route('/')
def index():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template('index.html')

@app.route('/device/list')
def device_list():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    devices = Device.query.all()
    return render_template('device_list.html', devices=devices)

@app.route('/maintenance/list')
def maintenance_list():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    records = Maintenance.query.all()
    return render_template('maintenance_list.html', records=records)

@app.route('/fault/list')
def fault_list():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    faults = Fault.query.all()
    return render_template('fault_list.html', faults=faults)

if __name__ == '__main__':
    app.run(debug=True)
