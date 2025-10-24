from flask import request, Flask, render_template, url_for, redirect, session, jsonify

app = Flask(__name__)

@app.route('/')
def main():
    return render_template('index.html')

@app.route('/factorial')
def factorial():
    user = int(request.args.get('num'))
    res = 1
    for i in range(1,user+1):
        print(i)
        res *= i

    return jsonify({'num':res})

if __name__ == '__main__':
    app.run(port=8000, debug=True)
