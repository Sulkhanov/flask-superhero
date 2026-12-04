from flask import Blueprint, render_template, abort

superheroes_bp = Blueprint('superheroes', __name__, url_prefix='/superheroes')

HEROES = {
    'superman': {
        'slug': 'superman',
        'name': 'Superman',
        'real_name': 'Clark Kent',
        'icon': 'bi-lightning-charge-fill',
        'icon_color': '#1565C0',
        'description': (
            'The Man of Steel, Kal-El, was born on the planet Krypton and sent to Earth '
            'as an infant by his parents before their world was destroyed. Raised by the '
            'Kent family in Smallville, Kansas, he grew up to become the world\'s greatest '
            'superhero, champion of truth, justice and the American way.'
        ),
        'powers': [
            'Super strength and speed',
            'Flight',
            'Heat vision and freeze breath',
            'X-ray and telescopic vision',
            'Invulnerability',
            'Super hearing',
        ],
    },
    'batman': {
        'slug': 'batman',
        'name': 'Batman',
        'real_name': 'Bruce Wayne',
        'icon': 'bi-moon-stars-fill',
        'icon_color': '#37474F',
        'description': (
            'The Dark Knight of Gotham City. After witnessing his parents\' murder as a child, '
            'billionaire Bruce Wayne dedicated his life to fighting crime. With no superhuman '
            'abilities, he relies on his genius intellect, martial arts mastery, cutting-edge '
            'technology and an iron will to protect the innocent.'
        ),
        'powers': [
            'World-class martial artist',
            'Peak human strength and agility',
            'Master detective and strategist',
            'Advanced technology and gadgetry',
            'Vast wealth and resources',
            'Expert in stealth and intimidation',
        ],
    },
    'wonder-woman': {
        'slug': 'wonder-woman',
        'name': 'Wonder Woman',
        'real_name': 'Diana Prince',
        'icon': 'bi-shield-fill-star',
        'icon_color': '#B71C1C',
        'description': (
            'Princess Diana of Themyscira is an Amazonian warrior and ambassador of peace. '
            'Daughter of Queen Hippolyta and Zeus, she left her paradise island to serve '
            'as a bridge between humanity and the gods. Armed with the Lasso of Truth and '
            'indestructible bracelets, she fights for justice across the world.'
        ),
        'powers': [
            'Godlike strength and durability',
            'Superhuman speed and agility',
            'Flight',
            'Lasso of Truth',
            'Indestructible bracelets and shield',
            'Skilled warrior and tactician',
        ],
    },
    'spider-man': {
        'slug': 'spider-man',
        'name': 'Spider-Man',
        'real_name': 'Peter Parker',
        'icon': 'bi-bullseye',
        'icon_color': '#C62828',
        'description': (
            'Your friendly neighbourhood Spider-Man! Peter Parker was an ordinary high-school '
            'student until a radioactive spider bite granted him extraordinary powers. Guided '
            'by the words of his Uncle Ben — "With great power comes great responsibility" — '
            'he balances college life, photography and protecting New York City.'
        ),
        'powers': [
            'Wall-crawling and enhanced agility',
            'Spider-sense (danger perception)',
            'Proportional strength of a spider',
            'Web-slinging (self-made web-shooters)',
            'Genius-level intellect',
            'Rapid healing factor',
        ],
    },
    'iron-man': {
        'slug': 'iron-man',
        'name': 'Iron Man',
        'real_name': 'Tony Stark',
        'icon': 'bi-gear-wide-connected',
        'icon_color': '#B71C1C',
        'description': (
            'Genius. Billionaire. Playboy. Philanthropist. Tony Stark built a powered suit '
            'of armour to escape captivity and went on to become Iron Man, one of the founding '
            'members of the Avengers. Fuelled by a miniature arc reactor in his chest, '
            'his ever-evolving armour makes him one of the most formidable heroes on Earth.'
        ),
        'powers': [
            'Powered Iron Man armour (Mark I–LXXXV+)',
            'Flight via repulsor jets',
            'Repulsor blasts and energy weapons',
            'Superhuman strength in armour',
            'AI-assisted tactical analysis (JARVIS/FRIDAY)',
            'Genius-level engineering and innovation',
        ],
    },
}


@superheroes_bp.route('/')
def hero_list():
    return render_template('superheroes.html', heroes=HEROES.values())


@superheroes_bp.route('/<slug>')
def hero_detail(slug):
    hero = HEROES.get(slug)
    if hero is None:
        abort(404)
    return render_template('hero_detail.html', hero=hero)
