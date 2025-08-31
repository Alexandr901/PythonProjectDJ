from flask import Flask

app = Flask(__name__)

@app.route('/')
def index():
    with open('templates/index.html', 'r', encoding='utf-8') as file:
        content = file.read()
    return content, 200, {'Content-Type': 'text/html; charset=utf-8'}

@app.route('/catalog')
def catalog():
    with open('templates/catalog.html', 'r', encoding='utf-8') as file:
        content = file.read()
    return content, 200, {'Content-Type': 'text/html; charset=utf-8'}

@app.route('/category')
def category():
    with open('templates/category.html', 'r', encoding='utf-8') as file:
        content = file.read()
    return content, 200, {'Content-Type': 'text/html; charset=utf-8'}

@app.route('/contacts')
def contacts():
    with open('templates/contacts.html', 'r', encoding='utf-8') as file:
        content = file.read()
    return content, 200, {'Content-Type': 'text/html; charset=utf-8'}

# Обработчик для всех остальных маршрутов
@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def catch_all(path):
    with open('templates/contacts.html', 'r', encoding='utf-8') as file:
        content = file.read()
    return content, 200, {'Content-Type': 'text/html; charset=utf-8'}

if __name__ == '__main__':
    app.run(debug=True)
