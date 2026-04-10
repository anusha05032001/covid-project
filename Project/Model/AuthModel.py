from tkinter import messagebox
from lib.db import *
class AuthModel:

    def __init__(self):
            self.conn = connect('userdata.db')

    def getUser(self,email,password):
        query  = f"SELECT * FROM record WHERE email='{email}' and password ='{password}' "
        result =  fetchone(self.conn, query)
        print(result)
        return result


    def createUser(self,name,username,password,password1,gender,email,question,answer,phone):
        query = f"INSERT INTO record (name,username,password,password1,gender,email,question,answer,phone) VALUES ('{name}','{username}','{password}','{password1}','{gender}','{email}','{question}','{answer}','{phone}')"
        try:
            insert(self.conn,query)
            return 1
        except:
            print("Some database error")
            return 0

    def create(self,email,question,answer,re_pass):
        query=f"UPDATE record SET password='{re_pass}' WHERE email='{email}' and answer='{answer}' "
        #result=update(self.conn,query)
        #print(result)
        #return result
        try:
            update(self.conn,query)
            return 1
        except:
            print("Some database error...")
            return 0

if __name__ == '__main__':
    am  = AuthModel()
    am.getUser('anusha','anu')