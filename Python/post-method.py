from flask import Flask, request  
app = Flask(__name__)  

@app.route('/user', methods=['POST'])
def create_user():
    data = request.json  
    return {"message": f"User {data['name']} created!"}

if __name__ == '__main__':
    app.run(debug=True)  