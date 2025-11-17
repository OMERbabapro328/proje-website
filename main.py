from flask import Flask, render_template
import os
import random

app = Flask(__name__)

@app.route('/')
def index():
    x = os.listdir('static/img/galeri')
    y = random.sample(x, 4)
    print(y)
    return render_template('index.html', f1 = y[0], f2 = y[1], f3 = y[2], f4 = y[3])

if __name__ == '__main__':
    app.run(debug=True)