
# @app.route('/record')
# def record():
#     cur=mysql.connection.cursor()
#     cur.execute(""" SELECT students.name,students.roll,attendance.date,attendance.status 
#                 FROM attendance JOIN students ON students.name=attendance.student_id
#                 ORDER BY attendance.date DESC""")
#     data=cur.fetchall()
#     cur.close()
#     return render_template("record.html",data=data)
    