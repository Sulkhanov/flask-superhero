# Superhero Universe — Flask Assignment

A superhero showcase web application built with **Flask**, **Bootstrap 5** and **Bootstrap Icons**.

## Features

- Five superhero profiles with descriptions and powers
- Flask Blueprint for clean route organisation
- Jinja2 templating with a shared base layout
- Responsive Bootstrap 5 grid
- Custom dark-themed CSS
- Proper 404 handling for unknown heroes

## Project Structure

```
flask-superhero/
├── app.py               # Flask application entry point
├── superheroes.py       # Blueprint + hero data
├── templates/
│   ├── base.html        # Shared layout (navbar, footer)
│   ├── index.html       # Home / Hello World page
│   ├── superheroes.html # Hero list page
│   ├── hero_detail.html # Individual hero page
│   └── 404.html         # Custom 404 page
├── static/
│   └── css/
│       └── style.css    # Custom styles
├── requirements.txt
└── .gitignore
```

## Installation

```bash
# 1. Clone the repository
git clone <repository-url>
cd flask-superhero

# 2. Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate      # macOS / Linux
# venv\Scripts\activate       # Windows

# 3. Install dependencies
pip install -r requirements.txt
```

## Running the Application

```bash
flask run
# or
python app.py
```

The application will be available at **http://127.0.0.1:5000**

## Available URLs

| URL | Description |
|-----|-------------|
| `/` | Home / Hello World page |
| `/superheroes/` | All five superheroes |
| `/superheroes/superman` | Superman detail |
| `/superheroes/batman` | Batman detail |
| `/superheroes/wonder-woman` | Wonder Woman detail |
| `/superheroes/spider-man` | Spider-Man detail |
| `/superheroes/iron-man` | Iron Man detail |

## Technologies Used

- **Flask 3.1.0** — Python web framework
- **Bootstrap 5.3.3** — CSS framework (CDN)
- **Bootstrap Icons 1.11.3** — Icon library (CDN)
- **Jinja2** — Templating engine (bundled with Flask)
