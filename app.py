from flask import Flask,render_template,request,redirect,session
from flask_mysqldb import MySQL
from datetime import date
app=Flask(__name__)
app.secret_key="mysecretkey123"
app.config['MYSQL_HOST']='localhost'
app.config['MYSQL_USER']='root'
app.config['MYSQL_PASSWORD']=''
app.config['MYSQL_DB']='attendance_db3'
mysql=MySQL(app)
@app.route('/')
def home():
    return render_template("index.html")


# ragister page
@app.route('/register_user',methods=['GET','POST'])
def register():
    if  request.method=='POST':
        Name=request.form['Name']
        Mobnumber=request.form['Mobnumber']
        DateBirth=request.form['DateBirth']
        Qualification=request.form['Qualification']
        Username=request.form['Username']
        UserId=request.form['UserId']
        password=request.form['password']
        cur=mysql.connection.cursor()
        cur.execute("INSERT INTO faculty(Name,Mobnumber,DateBirth,Qualification,Username,UserId,password)VALUES(%s,%s,%s,%s,%s,%s,%s)",
                    (Name,Mobnumber,DateBirth,Qualification,Username,UserId,password))
        mysql.connection.commit()
        cur.close()
        return "registration successfully <br> <a href='/'> go to login</a>"
    return render_template("register.html")
        

 #login page
 
@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    Password = request.form['Password']

    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM faculty WHERE username=%s AND Password=%s",
                (username,Password))
    result = cur.fetchone()
    cur.close()

    if result:
        session['result']=result[1]
        return redirect('/dashboard')
    else:
        return "invalid Login"
    
    
    # DASHBOARD CREATE
    # from datetime import date
@app.route('/dashboard')
def dashboard():
        if 'result' in session:
            cur=mysql.connection.cursor()
            cur.execute("SELECT * FROM students")
            students=cur.fetchall()
            today =date.today()
            cur.close()
            return render_template("dashboard.html",students=students,date=today)
        return redirect('/')
    
    
# ADD STUDENT ATTENDANCE MANAGEMENT


@app.route('/add_student',methods=['POST'])
def add_student():
 name=request.form['name']
 roll=request.form['roll']
 course=request.form['course']
 semester=request.form['semester']
 branch=request.form['branch']
 cur=mysql.connection.cursor()
 cur.execute("INSERT INTO students(name,roll,course,semester,branch)VALUES(%s,%s,%s,%s,%s)",
             (name,roll,course,semester,branch))
 mysql.connection.commit()
 cur.close()
 return redirect('/dashboard')


# ATTENDANCE  STUDENT
@app.route('/mark_Attendance',methods=['POST'])
def mark():
     student_id=int(request.form['student_id'])
     date=request.form['date']
     status=request.form['status']
 
     cur=mysql.connection.cursor()
     cur.execute("INSERT INTO attendance(student_id,date,status)VALUES(%s,%s,%s)",
             (student_id,date,status))
     mysql.connection.commit()
     cur.close()
     return redirect('/dashboard')


# ATTENDANCE RECORDED



@app.route('/record')
def record():
    cur=mysql.connection.cursor()
    cur.execute(""" SELECT  students.id,students.name,students.roll,students.course,students.semester,students.branch,attendance.date,attendance.status 
                FROM students JOIN attendance ON students.id=attendance.student_id
                ORDER BY attendance.date DESC
                """)
    data=cur.fetchall()
    cur.close()
    return render_template("record.html",data=data)


# # logout buttton
# @app.route('/Logout')
# def Logout():
#         session.pop('user',None)
#         return redirect('/')


if __name__=="__main__":
    app.run(debug=True)