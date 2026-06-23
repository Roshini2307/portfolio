# Roshini J.B — Personal Portfolio

A full-stack personal portfolio website built with:
- **Frontend**: HTML, CSS, JavaScript
- **Backend**: Python + Flask
- **Database**: SQLite (built-in, zero config)
- **Deploy-ready**: Vercel/Netlify (frontend), Render (backend)

---

## 📁 Project Structure

```
portfolio/
├── backend/
│   └── app.py           # Flask API server + DB init + seed
├── frontend/
│   ├── index.html       # Main HTML page
│   ├── css/
│   │   └── style.css    # All styles
│   └── js/
│       └── main.js      # API calls + interactions
├── database/
│   └── portfolio.db     # Auto-created on first run
├── requirements.txt
└── README.md
```

---

## 🚀 Getting Started (Local — VS Code)

### Prerequisites
- Python 3.8+
- pip

### 1. Open the project in VS Code

```
File → Open Folder → select the portfolio/ folder
```

### 2. Install Python dependencies

Open the VS Code terminal (`` Ctrl+` ``) and run:

```bash
pip install -r requirements.txt
```

### 3. Start the server

```bash
python backend/app.py
```

### 4. Open the portfolio

Visit **http://localhost:3000** in your browser.

> The SQLite database (`database/portfolio.db`) is created and seeded automatically on first run.

---

## 🌐 API Endpoints

| Method | Route             | Description              |
|--------|-------------------|--------------------------|
| GET    | /api/projects     | Fetch all projects        |
| GET    | /api/skills       | Fetch all skills          |
| GET    | /api/internships  | Fetch all internships     |
| POST   | /api/contact      | Submit a contact message  |

---

## ✏️ Customizing Content

All content is seeded from `backend/app.py` inside the `seed_data()` function.

To update your data:
1. Edit the `projects`, `skills`, or `internships` lists in `seed_data()`
2. Delete `database/portfolio.db` to reset
3. Restart the server — it re-seeds automatically

---

## ☁️ Deployment

### Backend → Render (Free)
1. Push to GitHub
2. Create a new **Web Service** on [render.com](https://render.com)
3. Build command: `pip install -r requirements.txt`
4. Start command: `python backend/app.py`
5. Add a **Persistent Disk** mounted at `/database` for SQLite

### Frontend → Netlify / Vercel
1. Update `const API` in `frontend/js/main.js` to your Render backend URL
2. Deploy the `frontend/` folder

---

## 📬 Contact

**Roshini J.B** · jbroshini07@gmail.com · [GitHub](https://github.com/Roshini2307)
