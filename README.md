# 🚀 CodeFluent — Modern Interactive Learning Platform

CodeFluent is a sleek, web-based platform designed for modern tech education. It features personalized course catalogs, interactive developer workspaces, shopping cart workflows, and account settings—all powered by a Flask backend and styled with Tailwind CSS.

---

## ✨ Features

- 🎨 **Modern UI Aesthetic:** Light theme with soft sky-blue and rose-pink accents using Tailwind CSS.
- 🔐 **User Authentication:** Dynamic login, registration, and session management.
- 📚 **Personalized Catalog:** Course recommendations adapted to user role and age.
- 🛒 **Shopping Cart & Checkout:** Add multiple courses to cart and unlock them instantly via mock payment flows.
- 💻 **Interactive Workspaces:** Dedicated terminal-inspired workspace dashboards for enrolled courses.
- 👤 **Account Settings:** User profile management to update contact details and career status.
- 🐳 **Dockerized Setup:** Ready to build, containerize, and deploy using Docker and Docker Hub.

---

## 🛠️ Tech Stack

- **Backend:** Python 3, Flask
- **Frontend:** HTML5, Tailwind CSS (via CDN), Jinja2 Templating
- **Session Handling:** Flask Encrypted Client-Side Sessions
- **DevOps:** Docker, Docker Hub, Git/GitHub

---

## 📁 Project Structure

```text
codefluent-web-app/
│
├── app.py                   # Main Flask application logic & routing
├── Dockerfile               # Container build instructions          
├── .gitignore               # Excluded files for Git tracking
├── requirements.txt         # Python dependencies list
├── README.md                # Project documentation
└── templates/               # Jinja2 HTML templates
    ├── base.html            # Layout template, navigation bar, and alerts
    ├── index.html           # Landing page with Login/Register forms
    ├── catalog.html         # Interactive course listing
    ├── cart.html            # Shopping cart & checkout summary
    ├── profile.html         # Dashboard & user profile settings
    └── workspace.html       # Course terminal & interactive exercises