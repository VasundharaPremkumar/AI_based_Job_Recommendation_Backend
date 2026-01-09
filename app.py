import os
from flask import Flask, request, jsonify
from flask_mysqldb import MySQL # Standard import for Flask-MySQLdb
from recommendation import best_first_search

app = Flask(__name__)

# --- Configuration ---
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'Vasundhara@17'
app.config['MYSQL_DB'] = 'job_db'

mysql = MySQL(app)

@app.route('/')
def home():
    return jsonify({"status": "success", "message": "Backend running"})

@app.route('/dbtest')
def dbtest():
    try:
        cur = mysql.connection.cursor()
        cur.execute("SELECT DATABASE()")
        db = cur.fetchone()
        cur.close()
        return jsonify({"status": "connected", "database": db[0]})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route('/recommend', methods=['POST'])
def recommend_jobs():
    # 1. Safely parse JSON data
    data = request.get_json(silent=True)
    
    if not data:
        return jsonify({
            "error": "Invalid Request", 
            "message": "Request body must be valid JSON and Content-Type must be application/json"
        }), 400

    # 2. Extract user data with default values to prevent KeyError
    user = {
        'skills': data.get('skills', []),        # Defaults to empty list
        'experience': data.get('experience', 0), # Defaults to 0
        'location': data.get('location', ""),    # Defaults to empty string
        'expected_salary': data.get('salary', 0) # Defaults to 0
    }

    try:
        # 3. Fetch jobs from Database
        cur = mysql.connection.cursor()
        cur.execute("SELECT title, skills, experience, location, salary FROM jobs")
        rows = cur.fetchall()
        cur.close()

        # 4. Format jobs into a list of dictionaries
        jobs = []
        for r in rows:
            jobs.append({
                'title': r[0],
                'skills': r[1],      # Assuming this is stored as a string or comma-separated
                'experience': r[2],
                'location': r[3],
                'salary': r[4]
            })

        # 5. Run the Recommendation Algorithm
        # Ensure your best_first_search is prepared to handle these dict keys
        result = best_first_search(jobs, user)
        
        return jsonify({
            "status": "success",
            "count": len(result),
            "recommendations": result
        })

    except Exception as e:
        return jsonify({"error": "Server Error", "message": str(e)}), 500

if __name__ == '__main__':
    # Using debug=True helps see errors in the console during development
    app.run(debug=True, port=5000)
