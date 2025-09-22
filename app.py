from flask import Flask, render_template, request, jsonify, redirect, url_for, abort
# 创建 Flask 应用
app = Flask(__name__)

@app.route("/", methods=["GET"])
def index():
    return '''
    <h1><a href="/login">进入登录页面</a></h1>
    '''

@app.route("/login", methods=["GET"])
def login_form():
    return render_template("login.html")

@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username")
    password = request.form.get("password")

    # 在这里可以添加验证逻辑
    if username == "yubin" and password == "200447":
        response_data = {
            "status": "success",
            "message": f'登录成功！欢迎 {username}'
        }
        return jsonify(response_data)
    else:
        abort(404)

if __name__ == '__main__':
    app.run(debug=True)


