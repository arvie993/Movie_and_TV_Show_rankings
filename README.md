# 🎬 Movie & TV Show Rankings

A beautiful Flask web application to track and rank your favorite movies and TV shows. Features a sleek blue-themed UI with artistic doodle icons and flip-card animations.

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.x-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## ✨ Features

- **Movie Management**: Add, edit, delete, and rate your favorite movies
- **TV Show Management**: Track and rank TV series separately
- **TMDB Integration**: Search and import movie/TV show data from The Movie Database API
- **Auto-Ranking**: Movies and shows are automatically ranked based on your ratings
- **Beautiful UI**: 
  - Flip-card animations on hover
  - Artistic doodle-style icons
  - Blue gradient theme
  - Responsive design for all screen sizes
- **SQLite Database**: Persistent storage for your rankings

## 📸 Screenshots

The app features:
- A clean navigation bar with Movies and TV Shows sections
- Artistic header with animated doodle icons (projector, popcorn, clapperboard for movies; TV, documentary, couch for TV shows)
- Card-based layout showing poster, rating, and review
- Flip animation revealing full details on hover

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or higher
- A TMDB API key (free at [themoviedb.org](https://www.themoviedb.org/settings/api))

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/arvie993/Movie_and_TV_Show_rankings.git
   cd Movie_and_TV_Show_rankings
   ```

2. **Create a virtual environment** (outside OneDrive/cloud sync folders)
   ```bash
   python -m venv C:\dev\venvs\movies-venv
   # Windows
   C:\dev\venvs\movies-venv\Scripts\activate
   # macOS/Linux
   source /path/to/venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   
   Create a `.env` file in the project root:
   ```env
   SECRET_KEY=your-secret-key-here
   TMDB_API_KEY=your-tmdb-api-key-here
   ```

5. **Run the application**
   ```bash
   python main.py
   ```

6. **Open your browser** and navigate to `http://127.0.0.1:5000`

## 📁 Project Structure

```
Day64-starting-files-top-movies/
├── main.py                 # Flask application entry point
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables (not in repo)
├── instance/
│   └── movies.db          # SQLite database
├── static/
│   └── css/
│       └── styles.css     # Custom styling
└── templates/
    ├── base.html          # Base template with navbar
    ├── index.html         # Movies listing page
    ├── tv_index.html      # TV shows listing page
    ├── add.html           # Add movie form
    ├── tv_add.html        # Add TV show form
    ├── edit.html          # Edit movie form
    ├── tv_edit.html       # Edit TV show form
    ├── select.html        # Movie search results
    └── tv_select.html     # TV show search results
```

## 🛠️ Tech Stack

- **Backend**: Flask 3.x, Flask-SQLAlchemy, Flask-WTF
- **Frontend**: Bootstrap 5, Custom CSS with animations
- **Database**: SQLite
- **API**: The Movie Database (TMDB) API
- **Icons**: Icons8 Doodle Icons

## 📝 Usage

### Adding a Movie/TV Show

1. Click "Add Movie" or "Add TV Show" button
2. Enter the title and search
3. Select from the search results
4. Add your personal rating and review

### Editing

1. Hover over a card to see the back
2. Click "Update" to modify your rating/review
3. Click "Delete" to remove from your list

### Ranking

Rankings are automatically assigned based on your ratings (highest rating = #1).

## ⚠️ Important Note for Windows/OneDrive Users

**Do not create your Python virtual environment inside OneDrive-synced folders.** Certificate files (`.pem`) in packages like `certifi` may trigger security policy violations.

Instead, create your venv in a local folder:
```bash
python -m venv C:\dev\venvs\movies-venv
```

## 🤝 Contributing

Contributions are welcome! Feel free to:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🙏 Acknowledgments

- [The Movie Database (TMDB)](https://www.themoviedb.org/) for the API
- [Icons8](https://icons8.com/) for the doodle-style icons
- [100 Days of Code - Python](https://www.udemy.com/course/100-days-of-code/) course for the project inspiration
