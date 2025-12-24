from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html', title="Home Page", name="Anshika")

@app.route('/about')
def about():
    return render_template('about.html', title="About Us")

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        message = request.form.get('message')
        return f"Thank you, {name}! Your message: '{message}' has been received."
    return render_template('contact.html', title="Contact Us")

if __name__ == '__main__':
    app.run(debug=True, port=5001)
