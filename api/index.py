# Import the Flask class from the flask package
from flask import Flask, jsonify

# Create an instance of the Flask class. Vercel will look for this 'app' variable.
app = Flask(__name__)

# Define a route for our API. 
# This function will run when someone visits the root URL of our API.
@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def catch_all(path):
    """
    This is a catch-all route that returns a simple JSON response.
    It confirms that our API is alive and deployed correctly.
    """
    # Return a JSON response with a status message and version.
    return jsonify({
        "status": "FunctionChain API is active",
        "version": "0.0.1"
    })

# The following block is for local testing and is not used by Vercel.
if __name__ == '__main__':
    app.run(debug=True)