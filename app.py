from flask import Flask, render_template

# Tell Flask exactly where to look
app = Flask(__name__, template_folder="templates", static_folder="static")

@app.route("/")
def index():
    return render_template("index.html")

# Vercel needs the variable name "app" (not "__main__")
# Don't wrap this in if __name__ == "__main__" for Vercel
