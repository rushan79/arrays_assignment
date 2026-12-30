from flask import Flask,request,jsonify,render_template
app = Flask(__name__)

@app.route('/')
def show_form():
    return render_template('index.html')

@app.route("/process form",methods = ['POST'])
def check_pass():
    name = request.form.get('username')
    passw = request.form.get('password')
    print (f"{name} - {passw}")
    return f"username and password recieved"

if __name__ == '__main__':
    app.run(host = "0.0.0.0",port=8000)
