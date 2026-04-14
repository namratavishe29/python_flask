import mysql.connector
import json
from flask import make_response
import jwt
from datetime import datetime, timedelta

class userModel():
    def __init__(self):
        try:
            self.conn = mysql.connector.connect(
                host='localhost',
                user='root',
                password='',
                database='flask_tutorial'
            )
            self.conn.autocommit = True
            self.cursor = self.conn.cursor(dictionary=True)
            print("Connection successful")

        except:
            print("Connection failed")
        

    def user_getll_model(self):
        self.cursor.execute('select * from users')
        result = self.cursor.fetchall()
        if len(result)>0:
            res = make_response({'payload':result}, 200)
            res.headers['Access-Control-Allow-Origin'] = "*"
            return res
        else:
            return make_response({'message':'no data found'}, 204)
        
    def user_addone_model(self, data):
        self.cursor.execute(f'INSERT INTO users(name, email, phone, password, role_id) VALUES("{data['name']}", "{data['email']}", "{data['phone']}", "{data['password']}", "{data['role_id']}")')
        return make_response({'message':'User created successfuly'}, 201)
    
    def user_update_model(self, data):
        self.cursor.execute(f'UPDATE users SET name="{data['name']}", email="{data['email']}", phone="{data['phone']}", password="{data['password']}" WHERE id={data['id']}' )
        if self.cursor.rowcount>0:
            return make_response({'message':'User updated successfuly'}, 201)
        else:
            return make_response({'message':'Nothing to update'}, 202)
        
    def user_delete_model(self, id):
        self.cursor.execute(f'DELETE from users WHERE id={id}' )
        if self.cursor.rowcount>0:
            return make_response({'message':'User deleted successfuly'}, 200)
        else:
            return make_response({'message':'Nothing to delete'}, 202)
    

    def user_patch_model(self, data, id):
        qry = "UPDATE users SET "
        for key in data:
            qry += f"{key}='{data[key]}',"

        qry = qry[:-1] + f" WHERE id={id}"
        self.cursor.execute(qry)
        if self.cursor.rowcount>0:
            return make_response({'message':'User updated successfuly'}, 201)
        else:
            return make_response({'message':'Nothing to update'}, 202)
        
    def user_login_model(self, data):
        self.cursor.execute(f'SELECT id, name, email, phone, role_id FROM users WHERE email="{data['email']}" and password="{data['password']}"')
        result = self.cursor.fetchall()
        userdata = result[0]
        exp_time = datetime.now() + timedelta(minutes=15)
        epoch_time = int(exp_time.timestamp())

        payload = {
            'payload': userdata,
            'exp': epoch_time
        }
        jwttoken = jwt.encode(payload, 'secret_key', algorithm='HS256')

        return make_response({'token': jwttoken}, 200)
