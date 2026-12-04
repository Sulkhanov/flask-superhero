from flask import Blueprint, render_template, abort

superheroes_bp = Blueprint('superheroes', __name__, url_prefix='/superheroes')

HEROES = {
    'iron-man': {
        'slug': 'iron-man',
        'name': 'Iron Man',
        'real_name': 'Tony Stark',
        'icon': 'bi-gear-wide-connected',
        'icon_color': '#E8171F',
        'color': '#E8171F',
        'image': 'images/iron-man.png',
        'image_alt': 'Iron Man armour cosplay',
        'tagline': 'Genius. Billionaire. Avenger.',
        'description': (
            'Anthony Edward "Tony" Stark is a genius engineer, billionaire industrialist '
            'and philanthropist. After being captured by terrorists and forced to build a '
            'weapon, Stark instead constructed a powered suit of armour to escape. He '
            'refined the design into the Iron Man suit and went on to become one of the '
            'founding members of the Avengers, powered by a miniature arc reactor in his chest.'
        ),
        'powers': [
            'Powered Iron Man armour (Mark I–LXXXV+)',
            'Supersonic flight via repulsor jets',
            'Repulsor blasts and energy weapons',
            'Superhuman strength within the armour',
            'AI tactical assistant (J.A.R.V.I.S. / F.R.I.D.A.Y.)',
            'Genius-level engineering and inventive intellect',
        ],
    },
    'captain-america': {
        'slug': 'captain-america',
        'name': 'Captain America',
        'real_name': 'Steve Rogers',
        'icon': 'bi-shield-fill-check',
        'icon_color': '#1A5276',
        'color': '#2E86C1',
        'image': 'images/captain-america.jpg',
        'image_alt': 'Captain America cosplay at a Marvel event',
        'tagline': 'The First Avenger. The Living Legend.',
        'description': (
            'Steve Rogers was a frail young man from Brooklyn who volunteered for the '
            'experimental Super Soldier programme during World War II. The serum '
            'transformed him into Captain America — a peak-human supersoldier and the '
            'embodiment of courage. After being frozen in ice for decades, he was revived '
            'in the modern era and became the moral compass of the Avengers.'
        ),
        'powers': [
            'Super Soldier Serum: peak-human strength, speed and endurance',
            'Accelerated healing factor',
            'Near-perfect tactical intelligence',
            'Master in hand-to-hand combat and martial arts',
            'Vibranium indestructible shield',
            'Inspirational leadership and unbreakable will',
        ],
    },
    'thor': {
        'slug': 'thor',
        'name': 'Thor',
        'real_name': 'Thor Odinson',
        'icon': 'bi-lightning-charge-fill',
        'icon_color': '#D4AC0D',
        'color': '#D4AC0D',
        'image': 'images/thor.jpg',
        'image_alt': 'Thor cosplay at a Marvel event',
        'tagline': 'God of Thunder. Prince of Asgard.',
        'description': (
            'Thor Odinson is the Asgardian God of Thunder and crown prince of Asgard. '
            'Son of Odin, he wields the enchanted hammer Mjölnir, which grants him '
            'mastery over lightning and storm. After being banished to Earth for his '
            'arrogance, Thor learned humility and went on to become one of the most '
            'powerful members of the Avengers.'
        ),
        'powers': [
            'Godlike superhuman strength and durability',
            'Command over lightning, thunder and storms',
            'Mjölnir: enchanted war hammer (flight, energy projection)',
            'Asgardian longevity and enhanced healing',
            'Flight at supersonic speeds',
            'Near-invulnerability to physical harm',
        ],
    },
    'hulk': {
        'slug': 'hulk',
        'name': 'Hulk',
        'real_name': 'Bruce Banner',
        'icon': 'bi-emoji-angry-fill',
        'icon_color': '#1E8449',
        'color': '#27AE60',
        'image': 'images/hulk.jpg',
        'image_alt': 'Incredible Hulk cosplay at New York Comic Con 2011',
        'tagline': 'The Strongest One There Is.',
        'description': (
            'Dr Robert Bruce Banner is a brilliant gamma-radiation physicist who was '
            'accidentally exposed to a massive dose of gamma rays during an experimental '
            'bomb test. The radiation permanently altered his biology: whenever Banner '
            'experiences intense anger or stress, he transforms into the Incredible Hulk '
            '— a virtually indestructible green-skinned giant whose power grows with his rage.'
        ),
        'powers': [
            'Virtually unlimited strength proportional to rage',
            'Extreme durability and near-invulnerability',
            'Rapid cellular regeneration',
            'Incredible leaping ability (miles in a single bound)',
            'Resistance to mind control and energy attacks',
            'Genius-level intellect as Bruce Banner',
        ],
    },
    'black-widow': {
        'slug': 'black-widow',
        'name': 'Black Widow',
        'real_name': 'Natasha Romanoff',
        'icon': 'bi-bullseye',
        'icon_color': '#C41E3A',
        'color': '#E8171F',
        'image': 'images/black-widow.jpg',
        'image_alt': 'Black Widow / Natasha Romanoff cosplay at Florida Supercon 2013',
        'tagline': 'The World\'s Greatest Spy.',
        'description': (
            'Natasha Romanoff, codenamed Black Widow, is a former KGB operative who '
            'trained in the covert Red Room programme from childhood. After defecting '
            'with the help of Clint Barton, she joined S.H.I.E.L.D. and later the '
            'Avengers. Despite having no superhuman abilities, her mastery of espionage, '
            'combat and technology make her one of the most dangerous operatives on the planet.'
        ),
        'powers': [
            'Master espionage agent and infiltrator',
            'Elite martial artist (Red Room training)',
            'Biotechnology enhancements for peak-human performance',
            'Wristwatch-mounted Widow\'s Bite electroshock weapons',
            'Expert markswoman and weapons specialist',
            'Multilingual, master of disguise and manipulation',
        ],
    },
    'hawkeye': {
        'slug': 'hawkeye',
        'name': 'Hawkeye',
        'real_name': 'Clint Barton',
        'icon': 'bi-crosshair',
        'icon_color': '#8E44AD',
        'color': '#9B59B6',
        'image': 'images/hawkeye.jpg',
        'image_alt': 'Classic Hawkeye cosplay at MegaCon 2009',
        'tagline': 'The World\'s Greatest Marksman.',
        'description': (
            'Clinton Francis Barton grew up in a travelling circus and trained under a '
            'master archer. After witnessing Iron Man in action, he was inspired to use '
            'his extraordinary marksmanship to fight crime. Despite possessing no '
            'superhuman abilities, Hawkeye\'s unmatched skill with the bow and his '
            'tactical brilliance have made him an indispensable member of the Avengers.'
        ),
        'powers': [
            'World\'s greatest archer — virtually never misses',
            'Vast arsenal of trick arrows (explosive, grappling, EMP)',
            'Expert acrobat and hand-to-hand combatant',
            'Master tactician and field leader',
            'Proficiency with all ranged weapons',
            'Peak human physical conditioning',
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
