# GitHub Profile Analyzer

A web application built with **FastAPI** that analyzes a GitHub user's public profile and repositories using the GitHub REST API. Users can enter a GitHub username and instantly view repository statistics through a clean web interface.

---

## Features

- Analyze any public GitHub profile
- View total public repositories
- View total stars across repositories
- Find the most starred repository
- Detect the most-used programming language
- Responsive web interface
- FastAPI backend with asynchronous API requests

---

## Tech Stack

- Python
- FastAPI
- HTTPX
- Jinja2
- HTML
- CSS
- JavaScript
- GitHub REST API

---

## Project Structure

```
github-profile-analyzer/
│
└── app/
    ├── main.py
    ├── github_service.py
    ├── models.py
    ├── requirements.txt
    ├── static/
    │   ├── style.css
    │   └── script.js
    └── templates/
        └── index.html
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/github-profile-analyzer.git
```

Move into the project folder:

```bash
cd github-profile-analyzer/app
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment:

### Windows

```bash
venv\Scripts\activate
```

### macOS/Linux

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Run the Application

```bash
uvicorn main:app --reload
```

Open your browser:

```
http://127.0.0.1:8000
```

Swagger Documentation:

```
http://127.0.0.1:8000/docs
```

---

## API Endpoint

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/user/{username}/analysis` | Analyze a GitHub user's repositories |

Example:

```
/user/octocat/analysis
```

---

## Screenshots

Add screenshots of your application here after deployment.

---

## Future Improvements

- Display GitHub profile avatar
- Show followers and following count
- Display recent repositories
- Repository search functionality
- Dark mode
- Better error handling

---

## Author

**Punith**

LinkedIn: *(Add your LinkedIn profile)*

GitHub: https://github.com/YOUR_USERNAME

---

## License

This project is licensed under the MIT License.
