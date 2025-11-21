from flask import Flask, render_template

app = Flask(__name__)
@app.route("/")
def advertisingagreement():
    return render_template("banksampah1.html")
    
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
