# Architecture Documentation

## Overview

This application follows a classic **Model-View-Controller (MVC)** pattern implemented with Flask. It provides a web interface for users to manage their personal movie and TV show rankings.

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         Client (Browser)                         │
└─────────────────────────────────────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│                      Flask Application                           │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────────┐  │
│  │    Routes    │  │    Forms     │  │   Static Assets      │  │
│  │   (main.py)  │  │  (WTForms)   │  │  (CSS, Images)       │  │
│  └──────────────┘  └──────────────┘  └──────────────────────┘  │
│         │                  │                                     │
│         ▼                  ▼                                     │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │              Jinja2 Templates (Views)                     │   │
│  │  base.html, index.html, tv_index.html, add.html, etc.    │   │
│  └──────────────────────────────────────────────────────────┘   │
│         │                                                        │
│         ▼                                                        │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │           SQLAlchemy ORM (Models)                         │   │
│  │              Movie, TVShow                                │   │
│  └──────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
                                │
                ┌───────────────┴───────────────┐
                ▼                               ▼
┌──────────────────────────┐    ┌──────────────────────────┐
│     SQLite Database      │    │       TMDB API           │
│    (instance/movies.db)  │    │  (External Service)      │
└──────────────────────────┘    └──────────────────────────┘
```

## Component Details

### 1. Models (Data Layer)

Located in `main.py`, using SQLAlchemy ORM:

```python
class Movie(db.Model):
    id: Mapped[int]           # Primary key
    title: Mapped[str]        # Movie title (unique)
    year: Mapped[int]         # Release year
    description: Mapped[str]  # Plot description
    rating: Mapped[float]     # User rating (0-10)
    ranking: Mapped[int]      # Auto-calculated rank
    review: Mapped[str]       # User's review text
    img_url: Mapped[str]      # Poster image URL

class TVShow(db.Model):
    # Same structure as Movie
```

### 2. Views (Presentation Layer)

Templates use Jinja2 inheritance:

```
base.html (Parent)
├── Navbar with Movies/TV Shows links
├── Bootstrap 5 CSS
├── Custom styles
└── Content block

    ├── index.html (Movies listing)
    ├── tv_index.html (TV Shows listing)
    ├── add.html / tv_add.html (Search forms)
    ├── select.html / tv_select.html (Search results)
    └── edit.html / tv_edit.html (Rating/review forms)
```

### 3. Controllers (Routes)

| Route | Method | Description |
|-------|--------|-------------|
| `/` | GET | Display all movies ranked by rating |
| `/tv` | GET | Display all TV shows ranked by rating |
| `/add` | GET, POST | Search for movies via TMDB |
| `/add-tv` | GET, POST | Search for TV shows via TMDB |
| `/find` | GET | Process TMDB movie selection |
| `/find-tv` | GET | Process TMDB TV show selection |
| `/edit/<id>` | GET, POST | Edit movie rating/review |
| `/edit-tv/<id>` | GET, POST | Edit TV show rating/review |
| `/delete/<id>` | GET | Delete a movie |
| `/delete-tv/<id>` | GET | Delete a TV show |

### 4. Forms (Flask-WTF)

```python
class RateMovieForm(FlaskForm):
    rating = FloatField("Your Rating Out of 10")
    review = StringField("Your Review")
    submit = SubmitField("Done")

class AddMovieForm(FlaskForm):
    title = StringField("Movie Title")
    submit = SubmitField("Add Movie")
```

## Data Flow

### Adding a New Movie

```
1. User visits /add
   └─> Renders add.html with AddMovieForm

2. User submits movie title
   └─> POST /add
       └─> Calls TMDB Search API
           └─> Returns list of matching movies

3. Redirects to /select with search results
   └─> User clicks on desired movie

4. GET /find?id=<tmdb_id>
   └─> Calls TMDB Movie Details API
       └─> Creates new Movie record in database
           └─> Redirects to /edit/<new_id>

5. User enters rating and review
   └─> POST /edit/<id>
       └─> Updates Movie record
           └─> Redirects to / (home)
```

### Ranking Algorithm

```python
# Movies are sorted by rating descending
all_movies = Movie.query.order_by(Movie.rating.desc()).all()

# Rankings are assigned based on position
for i, movie in enumerate(all_movies):
    movie.ranking = i + 1  # 1-indexed ranking
```

## External Dependencies

### TMDB API Integration

- **Search Movies**: `GET https://api.themoviedb.org/3/search/movie`
- **Movie Details**: `GET https://api.themoviedb.org/3/movie/{id}`
- **Search TV**: `GET https://api.themoviedb.org/3/search/tv`
- **TV Details**: `GET https://api.themoviedb.org/3/tv/{id}`
- **Image Base URL**: `https://image.tmdb.org/t/p/w500`

### Rate Limiting

TMDB API has rate limits. The application makes synchronous requests, so typical usage patterns should not exceed limits.

## Database Schema

```sql
CREATE TABLE movie (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title VARCHAR(250) UNIQUE NOT NULL,
    year INTEGER NOT NULL,
    description VARCHAR(500) NOT NULL,
    rating FLOAT,
    ranking INTEGER,
    review VARCHAR(250),
    img_url VARCHAR(250) NOT NULL
);

CREATE TABLE tv_show (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title VARCHAR(250) UNIQUE NOT NULL,
    year INTEGER NOT NULL,
    description VARCHAR(500) NOT NULL,
    rating FLOAT,
    ranking INTEGER,
    review VARCHAR(250),
    img_url VARCHAR(250) NOT NULL
);
```

## Styling Architecture

### CSS Organization

```css
/* styles.css structure */
1. Reset & Base Styles
2. Typography
3. Layout Components (.content, .container)
4. Card Components (.card, .front, .back)
5. Button Styles (.button, .delete-button)
6. Navigation (.navbar, .nav-link)
7. Section Headers (.section-header, .header-art)
8. Animations (@keyframes bobble)
9. Responsive Breakpoints (@media)
```

### Animation System

- **Card Flip**: CSS 3D transforms with `perspective` and `rotateY`
- **Icon Bobble**: Keyframe animation for floating effect
- **Hover States**: Smooth transitions on interactive elements

## Security Considerations

1. **Secret Key**: Stored in environment variables, not hardcoded
2. **CSRF Protection**: Enabled via Flask-WTF
3. **Input Validation**: WTForms validators on all form inputs
4. **SQL Injection**: Prevented by SQLAlchemy ORM parameterized queries

## Performance Optimizations

1. **Database**: SQLite is sufficient for single-user personal use
2. **Caching**: Browser caching for static assets
3. **Images**: External CDN (TMDB) for poster images

## Future Improvements

1. **User Authentication**: Multi-user support with login
2. **API Caching**: Cache TMDB responses to reduce API calls
3. **Pagination**: Handle large collections efficiently
4. **Export/Import**: Backup and restore functionality
5. **Recommendations**: Suggest movies based on ratings
6. **Watchlist**: Track movies/shows to watch later
