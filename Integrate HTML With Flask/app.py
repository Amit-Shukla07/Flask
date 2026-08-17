from flask import Flask, redirect, url_for

app = Flask(__name__)

@app.route('/')
def welcome():
    return "Welcome to my Flask Application!"

# Dynamic route with integer converter
@app.route('/success/<int:score>')
def success(score):
    return f"<html><body><h1>The Result: Passed with {score} marks!</h1></body></html>"

# Dynamic route with integer converter
@app.route('/fail/<int:score>')
def fail(score):
    return f"<html><body><h1>The Result: Failed with {score} marks.</h1></body></html>"

# Central controller that dynamically constructs the target endpoint
@app.route('/results/<int:marks>')
def results(marks):
    # Determine the target endpoint (function name)
    endpoint = 'fail' if marks < 50 else 'success'
    
    # Dynamically build the URL and redirect
    return redirect(url_for(endpoint, score=marks))

if __name__ == '__main__':
    app.run(debug=True)