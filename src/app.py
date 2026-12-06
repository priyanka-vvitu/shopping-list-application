from flask import Flask, render_template, request, redirect

app = Flask(__name__)
items = []

@app.route('/')
def home():
    return render_template('index.html', items=items)

@app.route('/add', methods=['POST'])
def add():
    name = request.form.get('name')
    qty = request.form.get('qty')
    if name:
        items.append({'name': name, 'qty': qty, 'bought': False})
    return redirect('/')

@app.route('/delete/<int:id>')
def delete(id):
    if 0 <= id < len(items):
        items.pop(id)
    return redirect('/')

@app.route('/toggle/<int:id>')
def toggle(id):
    if 0 <= id < len(items):
        items[id]['bought'] = not items[id]['bought']
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
