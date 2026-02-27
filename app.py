from flask import Flask, render_template, request
from deep_translator import GoogleTranslator

app = Flask(__name__)

# Home page route
@app.route('/')
def index():
    return render_template("index.html")  # Must be in templates/index.html

# Translate route
@app.route('/translate', methods=['POST'])
def translate():
    try:
        text_to_translate = request.form['text']  # from form input named 'text'
        target_lang = request.form.get('target_lang', 'sd')  # default Sindhi

        # Translate using deep_translator
        translated_text = GoogleTranslator(source='auto', target=target_lang).translate(text_to_translate)

        return render_template(
            "translate.html",
            original=text_to_translate,
            translated=translated_text
        )
    except Exception as e:
        return f"Translation error: {e}"

# Note: DO NOT include app.run() for PythonAnywhere
# PythonAnywhere will use the WSGI file to run this app