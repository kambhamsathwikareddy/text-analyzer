from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    result = ""

    if request.method == 'POST':
        text = request.form['text']

        words = len(text.split())
        characters = len(text)
        sentences = text.count('.') + text.count('!') + text.count('?')

        uppercase = text.upper()
        lowercase = text.lower()

        result = f"""
        Words: {words} <br>
        Characters: {characters} <br>
        Sentences: {sentences} <br><br>
        Uppercase: {uppercase} <br><br>
        Lowercase: {lowercase}
        """

    return render_template('index.html', result=result)

if __name__ == "__main__":
    app.run(debug=True)