from operator import index

from flask import Flask,render_template,request
import qrcode

app = Flask(__name__)
@app.route("/")
def home():
    return render_template("index.html")

if __name__ == '__main__':
    app.run(debug = True)
img = qrcode.make("https://www.linkedin.com/in/mlo6227/")
type(img)

img.save("QRcode.png")