from flask import Flask
app= Flask(__name__)
@app.route("/")
def home():
    return "Hello Dependency Track"
if __name__== "__main__":
    app.run(deug=True)
