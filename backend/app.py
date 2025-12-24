from flask import Flask, jsonify, request
# Need to install flask-cors if using it, but requirements only had flask and mysql-connector. Wait, user said "Enable CORS". I should better add flask-cors to requirements or handle it manually. I'll stick to manual or simple headers if strictly minimal, but flask-cors is standard. I'll add it to requirements later if needed, or just add manual headers for simplicity as per "no UI libraries" but libraries for backend are fine? User said "Flask only, no Django" for backend. "Enable CORS" usually implies flask-cors. I will add it to imports and update requirements in next step if I can, or just do manual headers to be safe and dependency-free.
# Actually, manual headers are easy.
from flask import render_template
import db

app = Flask(__name__)
# Basic CORS handling decorator or after_request
@app.after_request
def after_request(response):
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization')
    response.headers.add('Access-Control-Allow-Methods', 'GET,PUT,POST,DELETE,OPTIONS')
    return response

# --- API Endpoints ---

@app.route('/api/coffees', methods=['GET'])
def get_coffees():
    conn = db.get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500

    cursor = conn.cursor()
    cursor.execute("SELECT * FROM coffees")
    rows = cursor.fetchall()
    columns = [col[0] for col in cursor.description]

    cursor.close()
    conn.close()

    coffees = [dict(zip(columns, row)) for row in rows]
    return jsonify(coffees)


@app.route('/api/coffees/<int:coffee_id>', methods=['GET'])
def get_coffee(coffee_id):
    conn = db.get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500

    cursor = conn.cursor()
    cursor.execute("SELECT * FROM coffees WHERE id = %s", (coffee_id,))
    row = cursor.fetchone()
    columns = [col[0] for col in cursor.description]

    cursor.close()
    conn.close()

    if row:
        return jsonify(dict(zip(columns, row)))
    return jsonify({'error': 'Coffee not found'}), 404


@app.route('/api/top-coffees', methods=['GET'])
def get_top_coffees():
    conn = db.get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500

    cursor = conn.cursor()
    cursor.execute("SELECT * FROM coffees WHERE rating >= 4 ORDER BY rating DESC")
    rows = cursor.fetchall()
    columns = [col[0] for col in cursor.description]

    cursor.close()
    conn.close()

    coffees = [dict(zip(columns, row)) for row in rows]
    return jsonify(coffees)


@app.route('/api/coffees', methods=['POST'])
def add_coffee():
    """Add a new coffee."""
    data = request.json
    required_fields = ['name', 'description', 'flavor', 'ingredients', 'recipe', 'rating']
    
    if not all(field in data for field in required_fields):
        return jsonify({'error': 'Missing required fields'}), 400
        
    conn = db.get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500

    cursor = conn.cursor()
    sql = "INSERT INTO coffees (name, description, flavor, ingredients, recipe, rating) VALUES (%s, %s, %s, %s, %s, %s)"
    val = (data['name'], data['description'], data['flavor'], data['ingredients'], data['recipe'], data['rating'])
    
    try:
        cursor.execute(sql, val)
        conn.commit()
        new_id = cursor.lastrowid
        cursor.close()
        conn.close()
        return jsonify({'message': 'Coffee added successfully', 'id': new_id}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/coffees/<int:coffee_id>', methods=['PUT'])
def update_coffee(coffee_id):
    """Update an existing coffee."""
    data = request.json
    conn = db.get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500

    cursor = conn.cursor()
    
    # Construct update query dynamically based on provided fields? 
    # Or expect all fields? For simplicity in admin panel, we might send all.
    # Let's assume we update specific fields provided.
    
    update_fields = []
    values = []
    
    for key in ['name', 'description', 'flavor', 'ingredients', 'recipe', 'rating']:
        if key in data:
            update_fields.append(f"{key} = %s")
            values.append(data[key])
            
    if not update_fields:
        return jsonify({'message': 'No fields to update'}), 200
        
    values.append(coffee_id)
    sql = f"UPDATE coffees SET {', '.join(update_fields)} WHERE id = %s"
    
    try:
        cursor.execute(sql, tuple(values))
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({'message': 'Coffee updated successfully'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/coffees/<int:coffee_id>', methods=['DELETE'])
def delete_coffee(coffee_id):
    """Delete a coffee."""
    conn = db.get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500

    cursor = conn.cursor()
    sql = "DELETE FROM coffees WHERE id = %s"
    
    try:
        cursor.execute(sql, (coffee_id,))
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({'message': 'Coffee deleted successfully'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/feedback', methods=['POST'])
def submit_feedback():
    """Submit feedback."""
    data = request.json
    if not data or not all(k in data for k in ('name', 'email', 'message')):
        return jsonify({'error': 'Missing fields'}), 400
        
    conn = db.get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500

    cursor = conn.cursor()
    sql = "INSERT INTO feedback (name, email, message) VALUES (%s, %s, %s)"
    val = (data['name'], data['email'], data['message'])
    
    try:
        cursor.execute(sql, val)
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({'message': 'Feedback received!'}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500



@app.route("/")
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/menu")
def menu():
    return render_template("menu.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/coffee-details")
def coffee_details_page():
    return render_template("coffee-details.html")

@app.route("/best-picks")
def best_picks():
    return render_template("best-picks.html")

@app.route("/admin")
def admin():
    return render_template("admin.html")

