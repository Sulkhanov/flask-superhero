from flask import Flask, render_template
from superheroes import superheroes_bp, HEROES

app = Flask(__name__)
app.register_blueprint(superheroes_bp)


@app.route('/')
def index():
    return render_template('index.html', heroes_data=HEROES)


@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404


if __name__ == '__main__':
    app.run(debug=True)
