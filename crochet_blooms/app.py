from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'crochet_blooms_secret_key_123'

# Bouquets data
bouquets = [
    {"id": 1, "name": "Maroon Rose Bouquet", "price": 1200, "img": "bouquet1.jpg"},
    {"id": 2, "name": "Eid Gift Bouquet", "price": 1500, "img": "bouquet2.jpg"},
    {"id": 3, "name": "Crochet Maroon Roses", "price": 1800, "img": "bouquet3.jpg"},
    {"id": 4, "name": "I ❤️ U Crochet Bouquet", "price": 1600, "img": "bouquet4.jpg"}
]

# Users database - abhi memory mein hai. Server restart hoga to ud jayega
USERS = {"admin": "1234"}

@app.route('/')
def home():
    if 'username' not in session:
        return redirect(url_for('login'))
    cart_count = len(session.get('cart', []))
    return render_template('index.html', bouquets=bouquets, cart_count=cart_count)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username in USERS and USERS[username] == password:
            session['username'] = username
            session['cart'] = []
            return redirect(url_for('home'))
        else:
            return render_template('login.html', error="Incorrect username or password")
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        confirm_password = request.form['confirm_password']
        
        if username in USERS:
            return render_template('register.html', error="Username is already exist")
        if password!= confirm_password:
            return render_template('register.html', error="Passwords does not match")
        if len(password) < 4:
            return render_template('register.html', error="Password contain must be 4 characters")
            
        USERS[username] = password # Naya user save kar diya
        session['username'] = username
        session['cart'] = []
        return redirect(url_for('home'))
        
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

@app.route('/add_to_cart/<int:bouquet_id>')
def add_to_cart(bouquet_id):
    if 'username' not in session:
        return redirect(url_for('login'))
    cart = session.get('cart', [])
    cart.append(bouquet_id)
    session['cart'] = cart
    return redirect(url_for('home'))

@app.route('/cart')
def view_cart():
    if 'username' not in session:
        return redirect(url_for('login'))
    cart_items = []
    total = 0
    for item_id in session.get('cart', []):
        for b in bouquets:
            if b['id'] == item_id:
                cart_items.append(b)
                total += b['price']
                break
    return render_template('cart.html', cart_items=cart_items, total=total)

@app.route('/remove_from_cart/<int:index>')
def remove_from_cart(index):
    if 'username' not in session:
        return redirect(url_for('login'))
    cart = session.get('cart', [])
    if 0 <= index < len(cart):
        cart.pop(index)
        session['cart'] = cart
    return redirect(url_for('view_cart'))
@app.route('/about')
def about():
    # Agar user logged in hai to navbar mein cart count dikhane ke liye
    cart_count = len(session.get('cart', [])) if 'username' in session else 0
    return render_template('about.html', cart_count=cart_count)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    cart_count = len(session.get('cart', [])) if 'username' in session else 0
    success_message = None
    if request.method == 'POST':
        # Yahan aap form ka data receive kar sakte hain
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')
        # Abhi ke liye hum sirf ek success message show karwa dete hain
        success_message = "Thank you for reaching out. Our concierge studio will contact you shortly."
    return render_template('contact.html', cart_count=cart_count, success_message=success_message)
if __name__ == '__main__':
    app.run(debug=True)