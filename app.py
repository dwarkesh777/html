from flask import Flask, render_template, request, redirect, url_for, flash, session

# Initialize the app
app = Flask(__name__)
# A secret key is needed to keep the user's session secure
app.config['SECRET_KEY'] = 'your_super_secret_key' 

# This is the route for your homepage
@app.route("/")
def home():
    # This will render the 'index.html' file
    return render_template("index.html")

# This is the route for your login page
@app.route("/login", methods=['GET', 'POST'])
def login():
    # This block runs when the user submits the login form
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        # --- THIS IS WHERE YOU WILL CHECK THE DATABASE ---
        # For now, we will just use a fake user
        if username == 'admin' and password == '1234':
            flash('You were successfully logged in!', 'success')
            session['logged_in'] = True  # Remember the user is logged in
            session['username'] = username
            return redirect(url_for('home')) # Send them back to the homepage
        else:
            flash('Invalid username or password.', 'danger')
            
    # This runs on a 'GET' request (when the user just visits the page)
    return render_template("login.html")

# This is the route for logging out
@app.route("/logout")
def logout():
    session.clear() # Clear the session
    flash('You have been logged out.', 'success')
    return redirect(url_for('login'))


# This starts the server when you run 'python app.py' in your terminal
if __name__ == "__main__":
    app.run(debug=True)
