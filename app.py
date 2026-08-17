from flask import Flask, redirect, url_for

app = Flask(__name__)

# 1. Static Route
@app.route('/')
def home():
    return "<h1>Home Page</h1>"

# 2. Dynamic Route with String Converter (Default)
@app.route('/user/<username>')
def show_user_profile(username):
    return f"<h3>User Profile: {username}</h3>"

# 3. Dynamic Route with Type Converters (int, float)
@app.route('/post/<int:post_id>')
def show_post(post_id):
    return f"<h3>Showing Post ID: {post_id}</h3>"

@app.route('/price/<float:amount>')
def show_price(amount):
    return f"<h3>Calculated Price: ${amount:.2f}</h3>"

# 4. Dynamic Redirection based on Logic
@app.route('/results/<int:score>')
def results(score):
    if score >= 50:
        # Passes dynamic variable 'score' to the pass_page route
        return redirect(url_for('pass_page', marks=score))
    else:
        return redirect(url_for('fail_page', marks=score))

@app.route('/passed/<int:marks>')
def pass_page(marks):
    return f"<h2>Congratulations! You passed with {marks} marks.</h2>"

@app.route('/failed/<int:marks>')
def fail_page(marks):
    return f"<h2>Sorry, you failed with {marks} marks. Try again!</h2>"

# 5. Demonstrating url_for() with Dynamic Arguments & Query Strings
@app.route('/demo-urls')
def demo_urls():
    # Target endpoint name is the function name, not the route string
    profile_url = url_for('show_user_profile', username='amit')      
    post_url = url_for('show_post', post_id=42)                     
    
    # Extra arguments not in the route become Query Parameters (?key=value)
    search_url = url_for('home', search='flask', page=2)            
    
    # Absolute URL generation
    external_url = url_for('home', _external=True)                   

    return f"""
    <h3>Generated URLs:</h3>
    <ul>
        <li>Profile URL: <code>{profile_url}</code></li>
        <li>Post URL: <code>{post_url}</code></li>
        <li>Query Param URL: <code>{search_url}</code></li>
        <li>Absolute URL: <code>{external_url}</code></li>
    </ul>
    """

if __name__ == '__main__':
    app.run(debug=True)