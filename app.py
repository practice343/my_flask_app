from flask import Flask

# Create an instance of the Flask class
app = Flask(__name__)

# Define a route for the home page ("/")
@app.route('/')
def hello_world():
    # Return a simple string
    return '<h1>Hello, World!</h1>'

# This block ensures the application only runs when the script is executed directly
if __name__ == '__main__':
    # Run the app in debug mode, which automatically reloads the server on code changes
    app.run(debug=True)