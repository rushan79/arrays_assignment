from flask import Flask,render_template,request
app = Flask(__name__)

@app.route('/')
def show_page():
      return render_template('index.html')


@app.route("/math",methods = ['POST'])
def calci():
    ops = request.form['operation']
    first_num = int(request.form['num1'])
    sec_num = int(request.form['num2'])

    if (ops == 'add'):
        r =  first_num + sec_num
        return f"Addition of {first_num} and {sec_num} is {r}"
    if (ops == 'subtract'):
        r =  first_num - sec_num
        return f"Subtraction of {first_num} and {sec_num} is {r}"
    if (ops == 'multiply'):
            r =  first_num * sec_num
            return f"Multiplication of {first_num} and {sec_num} is {r}"
    if (ops == 'divide'):
            r =  first_num % sec_num
            return f"Division of {first_num} and {sec_num} is {r}"

if __name__ == '__main__':
    app.run(host = "0.0.0.0",port=8000)