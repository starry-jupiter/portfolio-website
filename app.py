from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    # This will be your main "Maddi Dev" landing page
    return render_template("portfolio.html")

# In the future, you can add a /about or /contact page here!

if __name__ == "__main__":
    app.run(debug=True, port=5001) # Using 5001 so it doesn't clash with your other project