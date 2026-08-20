import pymysql
def dbFun():
    con=pymysql.connect(host="localhost",user="root",passwd="BhavyaPrasad13@",database="student_records")
    cur=con.cursor()
    return con,cur