# URL Shortener

A modern, feature-rich URL shortener built with Django. Create short, shareable links and track click analytics with a beautiful, responsive web interface.

![Django](https://img.shields.io/badge/Django-4.1.2-green)
![Python](https://img.shields.io/badge/Python-3.8+-blue)
![SQLite](https://img.shields.io/badge/Database-SQLite-lightgrey)

## ✨ Features

- **URL Shortening**: Convert long URLs into short, memorable links
- **Click Tracking**: Monitor how many times each link is clicked
- **Analytics Dashboard**: View detailed statistics for each shortened URL
- **Admin Panel**: Full Django admin interface for managing URLs
- **Responsive Design**: Beautiful, mobile-friendly interface
- **REST API**: JSON API for programmatic URL shortening
- **Duplicate Prevention**: Automatically reuses existing short codes for duplicate URLs
- **Real-time Updates**: Instant feedback and copy-to-clipboard functionality

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository** (if applicable) or navigate to the project directory:
   ```bash
   cd url_shortener
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv .venv
   # On Windows:
   .venv\Scripts\activate
   # On macOS/Linux:
   source .venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run database migrations**:
   ```bash
   python manage.py migrate
   ```

5. **Create a superuser** (for admin access):
   ```bash
   python manage.py createsuperuser
   ```
   Or use the pre-configured admin account:
   - Username: `admin`
   - Password: `admin123`

6. **Start the development server**:
   ```bash
   python manage.py runserver
   ```

7. **Open your browser** and visit: http://127.0.0.1:8000/

## 📖 Usage

### Web Interface

1. **Home Page**: Enter a long URL and click "Shorten URL"
2. **Copy Link**: Click the "Copy" button to copy the shortened URL
3. **View Statistics**: Click "View Statistics" to see click analytics
4. **Browse All URLs**: Visit "/all/" to see all shortened URLs

### Admin Panel

Access the Django admin at: http://127.0.0.1:8000/admin/

- View all URLs with their statistics
- Manually add/edit/delete URLs
- Search and filter URLs
- Export data

### API Usage

#### Shorten a URL (POST)
```bash
curl -X POST http://127.0.0.1:8000/shorten/ \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "url=https://example.com/very/long/url"
```

**Response:**
```json
{
  "success": true,
  "short_url": "http://127.0.0.1:8000/abc123",
  "short_code": "abc123",
  "original_url": "https://example.com/very/long/url"
}
```

#### Access Shortened URL (GET)
```bash
curl http://127.0.0.1:8000/abc123
```
Redirects to the original URL and increments click count.

## 🏗️ Project Structure

```
url_shortener/
├── db.sqlite3                    # SQLite database
├── manage.py                     # Django management script
├── requirements.txt              # Python dependencies
├── shortener/                    # Main Django app
│   ├── __init__.py
│   ├── admin.py                  # Admin configuration
│   ├── apps.py
│   ├── models.py                 # URL model
│   ├── tests.py
│   ├── urls.py                   # App URL patterns
│   └── views.py                  # View functions
├── templates/
│   └── shortener/                # HTML templates
│       ├── home.html
│       ├── stats.html
│       └── all_urls.html
└── url_shortener/                # Project settings
    ├── __init__.py
    ├── asgi.py
    ├── settings.py
    ├── urls.py
    └── wsgi.py
```

## 🔧 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Home page with URL shortening form |
| POST | `/shorten/` | API endpoint to shorten URLs |
| GET | `/<short_code>/` | Redirect to original URL |
| GET | `/stats/<short_code>/` | View statistics for a URL |
| GET | `/all/` | List all shortened URLs |
| GET | `/admin/` | Django admin interface |

## 🛠️ Development

### Running Tests
```bash
python manage.py test
```

### Code Formatting
```bash
# Install black (if not in requirements)
pip install black
black .
```

### Database Management
```bash
# Create new migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Reset database
python manage.py flush
```

## 🎨 Customization

### Changing Short Code Length
Edit `shortener/models.py`:
```python
code = ''.join(random.choices(characters, k=6))  # Change 6 to desired length
```

### Styling
Modify the CSS in the HTML templates in `templates/shortener/` or create static files.

### Adding Features
- User authentication
- Custom domains
- Link expiration
- QR code generation
- Advanced analytics

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes and commit: `git commit -am 'Add feature'`
4. Push to the branch: `git push origin feature-name`
5. Submit a pull request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🙋 Support

If you encounter any issues or have questions:

1. Check the Django documentation: https://docs.djangoproject.com/
2. Review the code comments in the source files
3. Open an issue in the repository

## 📊 Sample Data

To populate the database with sample URLs:
```python
python manage.py shell
```

```python
from shortener.models import URL
URL.objects.create(original_url='https://github.com')
URL.objects.create(original_url='https://stackoverflow.com')
URL.objects.create(original_url='https://django-project.com')
```

---

**Happy shortening! 🔗✨**