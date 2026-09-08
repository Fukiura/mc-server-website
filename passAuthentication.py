from flask import Flask, render_template, url_for, redirect, request, jsonify
import mcRcon
import toggle
import connection

app = Flask(__name__, template_folder="", static_folder="")
usr = "Wilfaria"
pwd = "AlbisWis"
mcIp = '192.168.68.2'
mcPort = 10101

@app.route("/")
def toLogin():
    return redirect(url_for("login_get"))

@app.get("/login")
def login_get():
    return render_template('login.html')

@app.post("/login")
def login_post():
    if (request.form['username'], request.form['password']) == (usr, pwd):
        return render_template('control.html')
    return render_template('login-failed.html')

@app.get("/status")#either 'ON' or 'anything else'
def server_status():
    val = ''
    if connection.isMcServerOn():
        val = 'ON'
    return jsonify({
        "status": val
    })

@app.post("/toggle-on")
def on():
    connection.send_data("turn on server")
    return ''

@app.post("/toggle-off")
def off():
    connection.send_data("turn off server")
    return ''

app.run(host="0.0.0.0", port=8000, threaded=False)
