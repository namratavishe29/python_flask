from app import app
from model.user_model import userModel
from model.auth_model import AuthModel
from flask import request
import jwt

user_obj = userModel()
auth_obj = AuthModel()
@app.route('/user/getall')
@auth_obj.token_auth()
def user_getall_controller():
    return user_obj.user_getll_model()


@app.route('/user/addone', methods=['POST'])
@auth_obj.token_auth('/user/getall')
def user_addone_controller():
    return user_obj.user_addone_model(request.form)


@app.route('/user/update', methods=['PUT'])
def user_update_controller():
    return user_obj.user_update_model(request.form)

@app.route('/user/delete/<id>', methods=['DELETE'])
def user_delete_controller(id):
    return user_obj.user_delete_model(id)

@app.route('/user/patch/<id>', methods=['PATCH'])
def user_patch_controller(id):
    return user_obj.user_patch_model(request.form, id)

@app.route('/user/login', methods=['POST'])
def user_login_controller():
    return user_obj.user_login_model(request.form)