# Flask App with Blueprint Structure

A modern Flask application scaffold with modular blueprint architecture.

## Features

- 🏗️ **Blueprint Structure** - Modular organization with separate blueprints for main routes and API
- 🏭 **Application Factory** - Flexible app creation pattern for different configurations
- ⚙️ **Environment Configuration** - Separate configs for development, production, and testing
- 🎨 **Jinja2 Templates** - Template inheritance with base layout
- 🚀 **RESTful API** - Pre-configured API blueprint with sample endpoints
- 📁 **Static Files** - CSS and JavaScript organization
- 🔒 **Environment Variables** - Secure configuration with python-dotenv

## Project Structure

```
flask-app/
├── app/
│   ├── __init__.py           # Application factory
│   ├── main/                 # Main blueprint (web pages)
│   │   ├── __init__.py
│   │   └── routes.py
│   ├── api/                  # API blueprint (REST endpoints)
│   │   ├── __init__.py
│   │   └── routes.py
│   ├── static/              # Static files
│   │   ├── css/
│   │   │   └── style.css
│   │   └── js/
│   │       └── main.js
│   └── templates/           # Jinja2 templates
│       ├── base.html
│       ├── index.html
│       ├── about.html
│       └── 404.html
├── config.py                # Configuration classes
├── run.py                   # Application entry point
├── requirements.txt         # Python dependencies
├── .env.example            # Example environment variables
├── .gitignore
└── README.md
```

## Getting Started

### 1. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set Up Environment Variables

```bash
cp .env.example .env
# Edit .env with your configuration
```

### 4. Run the Application

```bash
python run.py
```

Or using Flask CLI:

```bash
export FLASK_APP=run.py  # On Windows: set FLASK_APP=run.py
export FLASK_ENV=development  # On Windows: set FLASK_ENV=development
flask run
```

Open [http://localhost:5000](http://localhost:5000) to view it in your browser.

## Blueprints

### Main Blueprint (`/`)
- **GET /** - Home page
- **GET /about** - About page

### API Blueprint (`/api`)
- **GET /api/health** - Health check endpoint
- **GET /api/data** - Get sample data
- **POST /api/data** - Create new data

## Configuration

The app supports multiple configurations:
- **Development** - Debug mode enabled
- **Production** - Optimized for deployment
- **Testing** - For running tests

Set the environment in `.env`:
```
FLASK_ENV=development  # or production, testing
```

## Adding New Blueprints

1. Create a new directory in `app/`
2. Add `__init__.py` and `routes.py`
3. Register the blueprint in `app/__init__.py`

Example:
```python
from app.your_blueprint import your_bp
app.register_blueprint(your_bp, url_prefix='/your-prefix')
```

## Development Tips

- Templates automatically reload in development mode
- Static files are served from `app/static/`
- Use `url_for()` for generating URLs
- Add custom error handlers in blueprint routes

## Production Deployment

1. Set `FLASK_ENV=production` in `.env`
2. Generate a secure `SECRET_KEY`
3. Use a production WSGI server (gunicorn, uwsgi)
4. Configure a reverse proxy (nginx, Apache)

Example with gunicorn:
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 run:app
```
