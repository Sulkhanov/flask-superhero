# Avengers — Flask Assignment

A Marvel Avengers fan website built with **Flask**, **Bootstrap 5** and **Bootstrap Icons**.
Features six Avenger character profiles with real images, a Flask Blueprint, Jinja2 templates
and a fully responsive dark-themed design.

## Features

- Six Avenger profiles (Iron Man, Captain America, Thor, Hulk, Black Widow, Hawkeye)
- Real character images sourced from Wikimedia Commons (CC BY 2.0 / Public Domain)
- Flask Blueprint for route organisation (`/superheroes/*`)
- Jinja2 templating with a shared base layout
- Responsive Bootstrap 5 card grid
- Avengers-themed dark design with red and gold accents
- Custom 404 page

## Project Structure

```
flask-superhero/
├── app.py               # Flask application entry point + 404 handler
├── superheroes.py       # Blueprint definition + all 6 Avenger data dicts
├── templates/
│   ├── base.html        # Shared layout (navbar, footer)
│   ├── index.html       # Home / Hello World page
│   ├── superheroes.html # Avenger card grid
│   ├── hero_detail.html # Individual Avenger detail page
│   └── 404.html         # Custom 404 page
├── static/
│   ├── css/
│   │   └── style.css    # Avengers-themed custom styles
│   └── images/          # Local Avenger character images
├── screenshots/         # Project screenshots
├── requirements.txt
└── .gitignore
```

## Installation

```bash
# 1. Clone the repository
git clone https://github.com/Sulkhanov/flask-superhero.git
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
python app.py
# or
flask run
```

The application runs at **http://127.0.0.1:5000**

## Available URLs

| URL | Description |
|-----|-------------|
| `/` | Home page (Hello World) |
| `/superheroes/` | All six Avengers |
| `/superheroes/iron-man` | Iron Man (Tony Stark) |
| `/superheroes/captain-america` | Captain America (Steve Rogers) |
| `/superheroes/thor` | Thor (Thor Odinson) |
| `/superheroes/hulk` | Hulk (Bruce Banner) |
| `/superheroes/black-widow` | Black Widow (Natasha Romanoff) |
| `/superheroes/hawkeye` | Hawkeye (Clint Barton) |

## Image Attributions

All images are sourced from [Wikimedia Commons](https://commons.wikimedia.org) and are used
in accordance with their respective licences.

| Character | File | Licence | Credit |
|-----------|------|---------|--------|
| Iron Man | [Iron_Man_transparent_background.png](https://commons.wikimedia.org/wiki/File:Iron_Man_transparent_background.png) | CC BY 2.0 | David Blaikie, Hampshire, UK |
| Captain America | [Chris_Evans_as_Steve_Rogers…](https://commons.wikimedia.org/wiki/File:Chris_Evans_as_Steve_Rogers_aka_Captain_America_(34407349161).jpg) | CC BY 2.0 | big-ashb via Flickr |
| Thor | [Thor_cosplay_(54108478924).jpg](https://commons.wikimedia.org/wiki/File:Thor_cosplay_(54108478924).jpg) | Public Domain | Oregon City High School via Flickr |
| Hulk | [NYCC_2011_-_Hulk_(6245071387).jpg](https://commons.wikimedia.org/wiki/File:NYCC_2011_-_Hulk_(6245071387).jpg) | CC BY 2.0 | Marnie Joyce via Flickr |
| Black Widow | [Cosplay_of_Natasha_Romanoff…](https://commons.wikimedia.org/wiki/File:Cosplay_of_Natasha_Romanoff_at_Florida_Supercon_2013_(9362485670).jpg) | CC BY 2.0 | Super Festivals / David Arran Photography |
| Hawkeye | [Cosplay_of_Classic_Hawkeye…](https://commons.wikimedia.org/wiki/File:Cosplay_of_Classic_Hawkeye_at_MegaCon_2009.jpg) | CC BY 2.0 | Dan Catchpole via Flickr |

## Technologies Used

- **Flask 3.1.0** — Python web framework
- **Bootstrap 5.3.3** — CSS framework (CDN)
- **Bootstrap Icons 1.11.3** — Icon library (CDN)
- **Jinja2** — Templating engine (bundled with Flask)
- **Pillow** — Image resizing during setup (dev only)
