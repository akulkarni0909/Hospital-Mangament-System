from flask import Flask, render_template,request,session
from flask_mysqldb import MySQL
from flask import redirect,url_for,flash
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import create_engine, update
from flask_login import UserMixin
from werkzeug.security  import generate_password_hash, check_password_hash
from flask_login import login_user, logout_user, login_manager,  LoginManager
from flask_login import login_required, current_user 
#from flask_mail import 
import json
import smtplib 

#with open('config.json','r') as c:
   # params = json.load(c)["params"]


local_server= True

app = Flask(__name__)
app.secret_key = 'ashish'

login_manager=LoginManager(app)
login_manager.login_view='login'

 
#app.config['MAIL_SERVER'] = 'smtp.gmail.com'
##app.config['MAIL_PORT'] = 465
##app.config['MAIL_USE_TLS'] = False
##app.config['MAIL_USE_SSL'] = True 
##app.config['MAIL_USERNAME'] = 'akulkarni619@gmail.com'
##app.config['MAIL_PASSWORD'] = 'ppjq zyzj vrbg pqgq'
#mail = Mail(app)
#mail = Mail(app)

#app.config.update(
   # MAIL_SERVER = 'smtp.gmail.com',
    #MAIL_PORT = '465',
   # MAIL_USER_SSL = True,
    #MAIL_USER_TLS = False,
    #MAIL_USERNAME = params['gmail-user'],
    #MAIL_PASSWORD = params['gmail-password']
#)
#mail = Mail(app)



@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


app.config['SQLALCHEMY_DATABASE_URI']='mysql://root:@localhost:3306/hms'


db=SQLAlchemy(app)

app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''
app.config['MYSQL_DB'] = 'hms'

mysql = MySQL(app)

class Test(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(100))

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50))
    email = db.Column(db.String(50), unique=True)
    password = db.Column(db.String(1000))

class Patients(db.Model):
    pid=db.Column(db.Integer,primary_key=True)
    email=db.Column(db.String(50))
    name=db.Column(db.String(50))
    gender=db.Column(db.String(50))
    slot=db.Column(db.String(50))
    disease=db.Column(db.String(50))
    time=db.Column(db.String(50),nullable=False)
    date=db.Column(db.String(50),nullable=False)
    dept=db.Column(db.String(50))
    number=db.Column(db.String(50))

class Doctor(db.Model):
    did = db.Column(db.Integer,primary_key = True)
    email = db.Column(db.String(50))
    doctorname = db.Column(db.String(50))
    dept = db.Column(db.String(50))


@app.route('/')
def index():
    return render_template('index.html')
   
@app.route('/doctors', methods =['POST', 'GET'])
def doctors():
    if request.method == "POST":    
        email = request.form.get('email')
        doctorname = request.form.get('doctorname')
        dept = request.form.get('dept')
        cur = mysql.connection.cursor()
        cur.execute("INSERT INTO doctor(email,doctorname,dept)VALUES(%s,%s,%s)",(email,doctorname,dept))
        mysql.connection.commit()
        #query = Doctor(email = email, doctorname = doctorname, dept = dept)
        #db.session.add(query)
        #db.session.commit()
        flash("Information is Stored","primary")
    
    return render_template('doctors.html')

@app.route('/patients', methods = ['POST','GET'])
@login_required 
def patients():
      
    #doct= Doctor.query.filter_by().all()
    #doct = db.session.query(Doctor).all()
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM doctor WHERE dept = '%s'" )
    doct = cur.fetchall()
    #cur = mysql.connection.cursor()
    #ah = cur.execute("SELECT * FROM doctor WHERE dept = dept")
    
    if request.method=="POST":
        email=request.form.get('email')
        name=request.form.get('name')
        gender=request.form.get('gender')
        slot=request.form.get('slot')
        disease=request.form.get('disease')
        time=request.form.get('time')
        date=request.form.get('date')
        dept=request.form.get('dept')
        number=request.form.get('number')

        cur = mysql.connection.cursor()
        cur.execute("INSERT INTO patients(email, name, gender, slot, disease, time, date, dept, number)VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s)", (email, name, gender, slot, disease, time, date, dept, number))
        mysql.connection.commit()

       
        #query = Patients(email = email, name = name, gender = gender, slot = slot, disease = disease, time = time, date = date, dept = dept, number = number)
        #db.session.add(query)
        #db.session.commit()
        #msg = Message('HOSPITAL MANAGMENT SYSTEM', sender = 'akulkarni619@gmail.com'  , recipients =['akulkarni619@gmail.com'])
        #msg.body ="Your Booking is Confermed THANKS FOR CHOOSING US"
        #mail.send(msg)
        flash("Slot is Booking Confermed:","success")
       
    else:
        flash("Booking Confermed","success")
        

    return render_template('patients.html', doct = doct)

@app.route('/booking')
@login_required
def booking():
    em = current_user.email
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM patients WHERE email = %s", (em,))
    query = cur.fetchall()
    cur.close() 
   # mysql.connection.commit()
    #query= Patients.query.filter(Patients.email == em)
    return render_template('booking.html',query=query) 

@app.route("/edit/<int:pid>", methods = ['POST','GET'])
@login_required
def edit(pid ):

    posts = Patients.query.filter_by(pid= pid).first()
    #cur = mysql.connection.cursor()
    #cur.execute("SELECT * FROM patients WHERE pid = %s", {pid} )
    #posts = cur.fetchone()
    
    
    if request.method=="POST":
        
        

        #if Patients:
        #    db.session.delete(posts)
        #    db.session.commit
            
       
        
        posts.email=request.form.get('email')
        posts.name=request.form.get('name')
        posts.gender=request.form.get('gender')
        posts.slot=request.form.get('slot')
        posts.disease=request.form.get('disease')
        posts.time=request.form.get('time')
        posts.date=request.form.get('date')
        posts.dept=request.form.get('dept')
        posts.number=request.form.get('number')
        #*cur = mysql.connection.cursor()
        """stmt = (
            update(Patients)
            .where(Patients.pid == pid)
            .values( name=_name ,gender = _gender, slot = _slot, disease = _disease, time = _time, date = _date, dept = _dept, number = _number)
        )
        cur.execute(stmt)"""
        #session.execute(stmt)
        #session.commit()
        #*cur.execute("UPDATE patients SET email = %s,name = %s,gender = %s,slot = %s,disease = %s,time = %s,date = %s,dept = %s,number = %s WHERE pid = %s  ",(_email, _name, _gender, _slot, _disease, _time, _date, _dept, _number,pid))
        #mysql.connection.execute(stmt)
        #*mysql.connection.commit()
            #query = Patients(email = email, name = name, gender = gender, slot = slot, disease = disease, time = time, date = date, dept = dept, number = number)
            #db.session.add(query)
            #db.session.commit()
        db.session.commit()
        
        flash("Slot is Updates","success")
        return redirect('/booking')
    return render_template('edit.html', posts = posts)

@app.route("/delete/<string:pid>", methods = ['POST','GET'])
@login_required
def delete(pid):
    cur = mysql.connection.cursor()
    #cur.execute("DELETE FROM `patients` WHERE `patients`.`pid`={pid}")

    cur.execute("DELETE FROM patients WHERE pid= %s", {pid})
    mysql.connection.commit()
    flash("Slot Deleted Successful","danger")
    return redirect('/booking')


    #posts=Patients.query.filter_by(pid=pid).first()
    #if posts:
@app.route('/singup', methods=['POST', 'GET'])
def singup():
    if request.method == "POST":
        username = request.form.get('username')
        email = request.form.get('email')
        password =request.form.get('password')
        user = User.query.filter_by(email=email).first()
        if user:
            flash("Email Already Exist","warning")
            return render_template('/singup.html')

       
        encpassword = generate_password_hash(password)
        #new_user=db.session.execute(f"INSERT INTO `User` (`username`,`email`,`password`) VALUES ('{username}','{email}','{encpassword}')")
        newuser = User(username = username, email = email, password = encpassword)
        db.session.add(newuser)
        db.session.commit ()
        flash("Singup Succes please Login","success")

        return render_template('login.html')
    return render_template('singup.html')

@app.route('/login', methods =['POST','GET'])
def login():
    if request.method == "POST":
        email = request.form.get('email')
        password = request.form.get('password')
        user = User.query.filter_by(email = email).first()
        if user and check_password_hash(user.password, password):
            login_user(user)
            flash("login Succes","primary")
            return redirect(url_for('index'))
        else:
            print("invalied credentails","danger")
            return render_template('login.html')
            
            
   
    return render_template('login.html')

@app.route('/logout')
@login_required
def logut():
    logout_user()
    return redirect(url_for('login'))

@app.route('/test')
def test():
    return 'this is for testing purpose'

@app.route('/home')
def Home():
    return 'this is my home page'

if __name__ == "__main__":
    app.run(host = "0.0.0.0",debug=True)
