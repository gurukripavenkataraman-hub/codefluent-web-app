from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
# Secure secret key for session management
app.secret_key = 'codefluent_light_mode_secret_key_fixed'

# Course Catalog Database
COURSES = {
    "1": {
        "name": "Full-Stack Web Development",
        "price": "2,499",
        "level": "Beginner to Pro",
        "duration": "8 Weeks",
        "img": "https://images.unsplash.com/photo-1555066931-4365d14bab8c?w=600&auto=format&fit=crop&q=60",
        "modules": ["HTML5 & Modern CSS Grid", "JavaScript Async/Await", "Python Flask Backends", "Database Design"]
    },
    "2": {
        "name": "Data Science & Python Mastery",
        "price": "1,999",
        "level": "Intermediate",
        "duration": "6 Weeks",
        "img": "https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=600&auto=format&fit=crop&q=60",
        "modules": ["NumPy & Pandas Analytics", "Data Visualization with Seaborn", "Statistical Modeling", "Machine Learning Intro"]
    },
    "3": {
        "name": "DevOps & Cloud Engineering",
        "price": "3,299",
        "level": "Advanced",
        "duration": "10 Weeks",
        "img": "https://images.unsplash.com/photo-1618401471353-b98afee0b2eb?w=600&auto=format&fit=crop&q=60",
        "modules": ["Docker Containerization", "Kubernetes Orchestration", "CI/CD Pipelines", "AWS Infrastructure"]
    }
}

# Ensure session defaults exist before any request to prevent KeyError or infinite redirects
@app.before_request
def ensure_session_defaults():
    if 'username' in session:
        if 'cart' not in session or not isinstance(session['cart'], list):
            session['cart'] = []
        if 'my_courses' not in session or not isinstance(session['my_courses'], list):
            session['my_courses'] = []
        if 'status' not in session:
            session['status'] = 'student'
        if 'userage' not in session:
            session['userage'] = 22
        if 'phone' not in session:
            session['phone'] = '+1 (555) 019-2834'
        if 'email' not in session:
            session['email'] = f"{session['username'].lower()}@example.com"

# --- ROUTES ---

@app.route('/')
def index():
    if 'username' in session:
        return redirect(url_for('catalog'))
    return render_template('index.html')

@app.route('/login', methods=['POST'])
def login():
    email = request.form.get('email', '').strip()
    password = request.form.get('password', '').strip()
    
    if email and password:
        session.clear()  # Clear old broken session state
        session['username'] = email.split('@')[0].capitalize()
        session['email'] = email
        session['userage'] = 22
        session['phone'] = '+1 (555) 019-2834'
        session['status'] = 'student'
        session['cart'] = []
        session['my_courses'] = ["1"]  # Pre-unlock 1 course so workspace can be tested immediately
        flash('Successfully signed in!', 'success')
        return redirect(url_for('catalog'))
    
    flash('Please enter a valid email and password.', 'error')
    return redirect(url_for('index'))

@app.route('/register', methods=['POST'])
def register():
    name = request.form.get('name', '').strip()
    email = request.form.get('email', '').strip()
    age = request.form.get('age', '22').strip()
    phone = request.form.get('phone', '').strip()
    status = request.form.get('status', 'student').strip()
    
    if name and email:
        session.clear()  # Reset session state for new user
        session['username'] = name
        session['email'] = email
        session['userage'] = age
        session['phone'] = phone
        session['status'] = status
        session['cart'] = []
        session['my_courses'] = []
        
        flash('Account created successfully! Welcome to CodeFluent.', 'success')
        return redirect(url_for('catalog'))
    
    flash('Please fill in all required fields.', 'error')
    return redirect(url_for('index'))

@app.route('/catalog')
def catalog():
    if 'username' not in session:
        return redirect(url_for('index'))
    return render_template('catalog.html', courses=COURSES)

@app.route('/add_to_cart/<course_id>', methods=['POST'])
def add_to_cart(course_id):
    if 'username' not in session:
        return redirect(url_for('index'))
    
    cart = list(session.get('cart', []))
    if course_id in COURSES and course_id not in cart:
        cart.append(course_id)
        session['cart'] = cart
        flash('Course added to your cart!', 'success')
    return redirect(url_for('catalog'))

@app.route('/cart')
def cart():
    if 'username' not in session:
        return redirect(url_for('index'))
    
    cart_ids = session.get('cart', [])
    cart_items = {cid: COURSES[cid] for cid in cart_ids if cid in COURSES}
    
    total = 0
    for item in cart_items.values():
        total += int(item['price'].replace(',', ''))
        
    return render_template('cart.html', cart_items=cart_items, total=f"{total:,}")

@app.route('/checkout', methods=['POST'])
def checkout():
    if 'username' not in session:
        return redirect(url_for('index'))
    
    cart = session.get('cart', [])
    my_courses = list(session.get('my_courses', []))
    
    for cid in cart:
        if cid not in my_courses:
            my_courses.append(cid)
            
    session['my_courses'] = my_courses
    session['cart'] = []
    
    flash('Payment successful! Courses have been unlocked in your profile.', 'success')
    return redirect(url_for('profile'))

@app.route('/profile')
def profile():
    if 'username' not in session:
        return redirect(url_for('index'))
    
    owned_ids = session.get('my_courses', [])
    owned_items = {cid: COURSES[cid] for cid in owned_ids if cid in COURSES}
    
    return render_template('profile.html', owned_items=owned_items)

@app.route('/update_profile', methods=['POST'])
def update_profile():
    if 'username' not in session:
        return redirect(url_for('index'))
    
    session['username'] = request.form.get('name', session.get('username'))
    session['email'] = request.form.get('email', session.get('email'))
    session['phone'] = request.form.get('phone', session.get('phone'))
    session['status'] = request.form.get('status', session.get('status'))
    
    flash('Profile preferences updated successfully!', 'success')
    return redirect(url_for('profile'))

@app.route('/course/<course_id>')
def workspace(course_id):
    if 'username' not in session:
        return redirect(url_for('index'))
    
    my_courses = session.get('my_courses', [])
    if course_id not in my_courses:
        flash('You must unlock this course first.', 'error')
        return redirect(url_for('catalog'))
        
    course = COURSES.get(course_id)
    if not course:
        flash('Course not found.', 'error')
        return redirect(url_for('catalog'))

    return render_template('workspace.html', course=course)

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out.', 'success')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)