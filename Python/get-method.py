from flask import Flask, request

app = Flask(__name__)

@app.route('/user', methods=['GET'])
def get_user():
    name = request.args.get('name', 'Guest')  # Get query parameter
    return f"Hello, {name}!"

if __name__ == '__main__':
    app.run(debug=True)
