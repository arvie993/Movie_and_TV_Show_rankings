from flask import Flask, render_template, redirect, url_for, request
from flask_bootstrap import Bootstrap5
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, Float
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, FloatField
from wtforms.validators import DataRequired
import requests
import os
from dotenv import load_dotenv

load_dotenv()

'''
Red underlines? Install the required packages first: 
Open the Terminal in PyCharm (bottom left). 

On Windows type:
python -m pip install -r requirements.txt

On MacOS type:
pip3 install -r requirements.txt

This will install the packages from requirements.txt for this project.
'''

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', '8BYkEfBA6O6donzWlSihBXox7C0sKR6b')
Bootstrap5(app)

# CREATE DB
class Base(DeclarativeBase):
    pass

db = SQLAlchemy(model_class=Base)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///movies.db"
db.init_app(app)


# CREATE TABLE
class Movie(db.Model):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(250), unique=True, nullable=False)
    year: Mapped[int] = mapped_column(Integer, nullable=False)
    description: Mapped[str] = mapped_column(String(500), nullable=False)
    rating: Mapped[float] = mapped_column(Float, nullable=True)
    ranking: Mapped[int] = mapped_column(Integer, nullable=True)
    review: Mapped[str] = mapped_column(String(250), nullable=True)
    img_url: Mapped[str] = mapped_column(String(250), nullable=False)


class TVShow(db.Model):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(250), unique=True, nullable=False)
    year: Mapped[int] = mapped_column(Integer, nullable=False)
    description: Mapped[str] = mapped_column(String(500), nullable=False)
    rating: Mapped[float] = mapped_column(Float, nullable=True)
    ranking: Mapped[int] = mapped_column(Integer, nullable=True)
    review: Mapped[str] = mapped_column(String(250), nullable=True)
    img_url: Mapped[str] = mapped_column(String(250), nullable=False)


with app.app_context():
    db.create_all()


# TMDB API Configuration
TMDB_API_KEY = os.environ.get("TMDB_API_KEY")
TMDB_SEARCH_URL = "https://api.themoviedb.org/3/search/movie"
TMDB_MOVIE_URL = "https://api.themoviedb.org/3/movie"
TMDB_TV_SEARCH_URL = "https://api.themoviedb.org/3/search/tv"
TMDB_TV_URL = "https://api.themoviedb.org/3/tv"
TMDB_IMAGE_URL = "https://image.tmdb.org/t/p/w500"


# CREATE FORMS
class RateMovieForm(FlaskForm):
    rating = FloatField("Your Rating Out of 10 e.g. 7.5", validators=[DataRequired()])
    review = StringField("Your Review", validators=[DataRequired()])
    submit = SubmitField("Done")


class AddMovieForm(FlaskForm):
    title = StringField("Movie Title", validators=[DataRequired()])
    submit = SubmitField("Add Movie")


class AddTVShowForm(FlaskForm):
    title = StringField("TV Show Title", validators=[DataRequired()])
    submit = SubmitField("Add TV Show")


@app.route("/")
def home():
    # Order by rating descending (highest first), handle None ratings by putting them last
    result = db.session.execute(db.select(Movie).order_by(Movie.rating.desc()))
    all_movies = result.scalars().all()
    
    # Assign rankings based on rating (highest rating = rank 1)
    for i, movie in enumerate(all_movies):
        movie.ranking = i + 1
    db.session.commit()
    
    return render_template("index.html", movies=all_movies)


@app.route("/edit", methods=["GET", "POST"])
def edit():
    form = RateMovieForm()
    movie_id = request.args.get("id")
    movie = db.get_or_404(Movie, movie_id)
    if form.validate_on_submit():
        movie.rating = float(form.rating.data)
        movie.review = form.review.data
        db.session.commit()
        return redirect(url_for("home"))
    return render_template("edit.html", movie=movie, form=form)


@app.route("/delete")
def delete():
    movie_id = request.args.get("id")
    movie = db.get_or_404(Movie, movie_id)
    db.session.delete(movie)
    db.session.commit()
    return redirect(url_for("home"))


@app.route("/add", methods=["GET", "POST"])
def add():
    form = AddMovieForm()
    if form.validate_on_submit():
        movie_title = form.title.data
        response = requests.get(TMDB_SEARCH_URL, params={
            "api_key": TMDB_API_KEY,
            "query": movie_title
        })
        data = response.json()["results"]
        return render_template("select.html", options=data)
    return render_template("add.html", form=form)


@app.route("/find")
def find_movie():
    movie_api_id = request.args.get("id")
    if movie_api_id:
        movie_api_url = f"{TMDB_MOVIE_URL}/{movie_api_id}"
        response = requests.get(movie_api_url, params={"api_key": TMDB_API_KEY})
        data = response.json()
        new_movie = Movie(
            title=data["title"],
            year=data["release_date"].split("-")[0],
            img_url=f"{TMDB_IMAGE_URL}{data['poster_path']}",
            description=data["overview"]
        )
        db.session.add(new_movie)
        db.session.commit()
        return redirect(url_for("edit", id=new_movie.id))


# ========== TV SHOW ROUTES ==========

@app.route("/tv")
def tv_home():
    result = db.session.execute(db.select(TVShow).order_by(TVShow.rating.desc()))
    all_shows = result.scalars().all()
    
    for i, show in enumerate(all_shows):
        show.ranking = i + 1
    db.session.commit()
    
    return render_template("tv_index.html", shows=all_shows)


@app.route("/tv/add", methods=["GET", "POST"])
def add_tv():
    form = AddTVShowForm()
    if form.validate_on_submit():
        show_title = form.title.data
        response = requests.get(TMDB_TV_SEARCH_URL, params={
            "api_key": TMDB_API_KEY,
            "query": show_title
        })
        data = response.json()["results"]
        return render_template("tv_select.html", options=data)
    return render_template("tv_add.html", form=form)


@app.route("/tv/find")
def find_tv():
    show_api_id = request.args.get("id")
    if show_api_id:
        show_api_url = f"{TMDB_TV_URL}/{show_api_id}"
        response = requests.get(show_api_url, params={"api_key": TMDB_API_KEY})
        data = response.json()
        new_show = TVShow(
            title=data["name"],
            year=data["first_air_date"].split("-")[0] if data.get("first_air_date") else 0,
            img_url=f"{TMDB_IMAGE_URL}{data['poster_path']}" if data.get("poster_path") else "",
            description=data["overview"]
        )
        db.session.add(new_show)
        db.session.commit()
        return redirect(url_for("edit_tv", id=new_show.id))


@app.route("/tv/edit", methods=["GET", "POST"])
def edit_tv():
    form = RateMovieForm()
    show_id = request.args.get("id")
    show = db.get_or_404(TVShow, show_id)
    if form.validate_on_submit():
        show.rating = float(form.rating.data)
        show.review = form.review.data
        db.session.commit()
        return redirect(url_for("tv_home"))
    return render_template("tv_edit.html", show=show, form=form)


@app.route("/tv/delete")
def delete_tv():
    show_id = request.args.get("id")
    show = db.get_or_404(TVShow, show_id)
    db.session.delete(show)
    db.session.commit()
    return redirect(url_for("tv_home"))


if __name__ == '__main__':
    app.run(debug=True)
