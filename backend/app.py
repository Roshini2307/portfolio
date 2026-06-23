"""
Roshini J.B — Portfolio Backend
Flask + SQLite API Server
Run: python backend/app.py
"""

from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
import sqlite3
import os

# ── Paths ──────────────────────────────────────────────
BASE_DIR      = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR  = os.path.join(BASE_DIR, '..', 'frontend')
DB_PATH       = os.path.join(BASE_DIR, '..', 'database', 'portfolio.db')

os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

app = Flask(__name__, static_folder=FRONTEND_DIR, static_url_path='')
CORS(app)

# ── DB helpers ─────────────────────────────────────────
def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    cur  = conn.cursor()

    cur.executescript("""
        CREATE TABLE IF NOT EXISTS projects (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            title       TEXT NOT NULL,
            description TEXT NOT NULL,
            technologies TEXT NOT NULL,
            github_url  TEXT DEFAULT '',
            live_url    TEXT DEFAULT '',
            category    TEXT DEFAULT 'Web'
        );

        CREATE TABLE IF NOT EXISTS skills (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            name     TEXT NOT NULL,
            category TEXT NOT NULL,
            level    INTEGER DEFAULT 80
        );

        CREATE TABLE IF NOT EXISTS internships (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            company     TEXT NOT NULL,
            role        TEXT NOT NULL,
            duration    TEXT NOT NULL,
            description TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS messages (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            name       TEXT NOT NULL,
            email      TEXT NOT NULL,
            message    TEXT NOT NULL,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        );
    """)

    # Seed only if empty
    if cur.execute("SELECT COUNT(*) FROM projects").fetchone()[0] == 0:
        seed_data(cur)

    conn.commit()
    conn.close()

def seed_data(cur):
    # ── Projects ────────────────────────────────────────
    projects = [
        (
            'AgriNexus Platform',
            'A full-stack platform connecting farmers and buyers with role-based dashboards, OTP authentication, crop management, crop failure reporting, compensation support, multilingual features, and real-time market price guidance.',
            'HTML, CSS, JavaScript, Python',
            'https://github.com/Roshini2307',
            '',
            'Full-Stack'
        ),
        (
            'Green Audit Report & Dashboard',
            'Developed a sustainability report and live dashboard for Rajalakshmi Institute of Technology as part of the 1M1B Foundation initiative. Collaborated with a team of eight on data handling, report creation, and dashboard development.',
            'Data Analytics, Tableau, Dashboard',
            'https://github.com/Roshini2307',
            '',
            'Data'
        ),
    ]
    cur.executemany(
        "INSERT INTO projects (title, description, technologies, github_url, live_url, category) VALUES (?,?,?,?,?,?)",
        projects
    )

    # ── Skills ──────────────────────────────────────────
    skills = [
        ('Python',      'Programming',     85),
        ('Java',        'Programming',     80),
        ('C',           'Programming',     75),
        ('HTML',        'Web Technologies',90),
        ('CSS',         'Web Technologies',85),
        ('JavaScript',  'Web Technologies',80),
        ('SQL',         'Database',        78),
        ('Tableau',     'Tools',           75),
        ('KNIME',       'Tools',           70),
        ('GitHub',      'Tools',           85),
    ]
    cur.executemany(
        "INSERT INTO skills (name, category, level) VALUES (?,?,?)",
        skills
    )

    # ── Internships ─────────────────────────────────────
    internships = [
        (
            '1M1B Foundation',
            'Green Intern',
            '3 Months',
            'Contributed to the Green Audit initiative. Worked on data handling, report creation, and dashboard development for sustainability initiatives.'
        ),
        (
            'Microsoft Azure (via Edunet & AICTE)',
            'Azure AI Intern',
            '4 Weeks',
            'Completed training in AI on Microsoft Azure. Worked on AI concepts and cloud-based technologies. Internship conducted by Microsoft, Edunet Foundation, and AICTE.'
        ),
        (
            'Alfido Tech',
            'Java Developer Intern',
            '1 Month',
            'Gained hands-on experience in Java development. Improved problem-solving and application development skills by working on real-world programming concepts and projects.'
        ),
        (
            'Tamizhan Skills',
            'Web Development Intern',
            'RISE Internship Program',
            'Successfully completed the RISE Internship Program. Gained practical knowledge in web development, working on frontend and web application concepts.'
        ),
    ]
    cur.executemany(
        "INSERT INTO internships (company, role, duration, description) VALUES (?,?,?,?)",
        internships
    )

    print("✅  Database seeded successfully.")


# ── API Routes ─────────────────────────────────────────
@app.route('/api/projects')
def get_projects():
    conn = get_db()
    rows = conn.execute("SELECT * FROM projects ORDER BY id ASC").fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])

@app.route('/api/skills')
def get_skills():
    conn = get_db()
    rows = conn.execute("SELECT * FROM skills ORDER BY category ASC, id ASC").fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])

@app.route('/api/internships')
def get_internships():
    conn = get_db()
    rows = conn.execute("SELECT * FROM internships ORDER BY id ASC").fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])

@app.route('/api/contact', methods=['POST'])
def post_contact():
    data = request.get_json(force=True)
    name    = (data.get('name')    or '').strip()
    email   = (data.get('email')   or '').strip()
    message = (data.get('message') or '').strip()

    if not (name and email and message):
        return jsonify({'error': 'All fields are required.'}), 400

    conn = get_db()
    cur  = conn.cursor()
    cur.execute(
        "INSERT INTO messages (name, email, message) VALUES (?,?,?)",
        (name, email, message)
    )
    conn.commit()
    msg_id = cur.lastrowid
    conn.close()
    return jsonify({'success': True, 'id': msg_id})


# ── Serve Frontend ─────────────────────────────────────
@app.route('/')
def index():
    return send_from_directory(FRONTEND_DIR, 'index.html')

@app.route('/<path:path>')
def static_files(path):
    return send_from_directory(FRONTEND_DIR, path)


# ── Entry point ────────────────────────────────────────
if __name__ == '__main__':
    init_db()
    print("🚀  Portfolio server running → http://localhost:5000")
    app.run(host='127.0.0.1', port=5000, debug=True)
