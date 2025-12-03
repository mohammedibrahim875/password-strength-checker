from flask import Flask, render_template, request

app = Flask(__name__)

def check_strength(password):
    import math
    import string

    length = len(password)
    digits = any(char.isdigit() for char in password)
    lowers = any(char.islower() for char in password)
    uppers = any(char.isupper() for char in password)
    specials = any(char in string.punctuation for char in password)

    score = sum([digits, lowers, uppers, specials])
    entropy = round(length * math.log2(94)) if length > 0 else 0

    if score <= 2:
        strength = "Weak"
    elif score == 3:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, entropy

@app.route('/', methods=['GET', 'POST'])
def index():
    entropy = None
    password = ""
    strength = ""
    if request.method == 'POST':
        password = request.form['password']
        strength, entropy = check_strength(password)
    return render_template('index.html', strength=strength, entropy=entropy, password=password)

if __name__ == '__main__':
    app.run(debug=True)
