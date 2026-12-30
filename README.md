# Felix Juma – Portfolio

A personal portfolio website built with Django, showcasing my background, skills, projects and experience.

**Live site:** https://felixjuma.pythonanywhere.com

## Features

- Home, About, Projects, Experience and Contacts pages
- Contact form that sends messages by email through Gmail SMTP
- Responsive layout with a glass-style design
- Navigation bar that highlights the current page

## Built with

- Python and Django 6.1.3
- HTML, CSS and Bootstrap 5
- Hosted on PythonAnywhere

## Project structure

```text
portfolio/
├── manage.py
├── portfolio/          # settings, URLs, WSGI
└── main/               # the portfolio app
    ├── static/         # CSS and images
    ├── templates/main/ # page templates
    ├── forms.py
    ├── urls.py
    └── views.py
```

## Run it locally

1. Clone the repository:

   ```bash
   git clone https://github.com/jumawakhungufelix/portfolio.git
   cd portfolio
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   venv\Scripts\activate        # Windows
   source venv/bin/activate     # macOS / Linux
   ```

3. Install Django and set up the database:

   ```bash
   pip install django==6.1.3
   python manage.py migrate
   ```

4. Set the email variables (needed for the contact form). In PowerShell:

   ```powershell
   $env:EMAIL_HOST_USER="youraddress@gmail.com"
   $env:EMAIL_HOST_PASSWORD="your-gmail-app-password"
   ```

   On macOS or Linux, use `export NAME="value"`.

5. Start the server and open http://127.0.0.1:8000:

   ```bash
   python manage.py runserver
   ```

## Environment variables

| Variable | Purpose |
|---|---|
| `SECRET_KEY` | Django secret key (required in production) |
| `DEBUG` | Set to `False` in production |
| `EMAIL_HOST_USER` | Gmail address that sends and receives messages |
| `EMAIL_HOST_PASSWORD` | Gmail App Password |

Never commit real values to Git.

## Deploying updates to PythonAnywhere

After pushing your changes, run this in a PythonAnywhere Bash console:

```bash
cd ~/portfolio
workon venv
git pull
python manage.py migrate
python manage.py collectstatic --noinput
```

Then click **Reload** on the **Web** tab.

## Author

**Felix Juma** – [GitHub](https://github.com/jumawakhungufelix)