# Mini Help Desk API

## 1. Project Description

The Mini Help Desk API is a Python-based application developed using Django and Django REST Framework. It allows authenticated users to create, retrieve, update and delete support tickets through REST API endpoints.

The application includes user authentication, ticket ownership management and two user roles: Administrator and Regular User.

Administrators can view and manage all support tickets, while regular users can only access and manage their own tickets. Regular users cannot modify protected administrative fields such as ticket status and closure information.

## 2. Technologies Used

- Python
- Django
- Django REST Framework
- SQLite

## 3. Installation

### Step 1: Clone the repository

```bash
git clone https://github.com/Phillipking101/Mini_Help_Desk.git
```

### Step 2: Navigate to the project directory

```bash
cd Mini_Help_Desk
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate
```

### Step 5: Install project dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Configure environment variables

The application uses environment variables for its secret key and development settings.

Windows PowerShell:

```powershell
$env:DJANGO_SECRET_KEY = (python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())")

$env:DJANGO_DEBUG = "True"

$env:DJANGO_ALLOWED_HOSTS = "localhost,127.0.0.1"
```

For deployment, configure these variables using your hosting provider's environment settings. Do not expose your secret key publicly.

### Step 7: Apply database migrations

```bash
python manage.py migrate
```

### Step 8: Create an administrator account

```bash
python manage.py createsuperuser
```

### Step 9: Run the application

```bash
python manage.py runserver
```

The application will be available at:

`http://127.0.0.1:8000/`

## 4. Configuration

- SQLite is used as the relational database.
- Django REST Framework provides REST API functionality.
- Token and session authentication are configured.
- Protected API endpoints require authentication.
- Ticket ownership is linked to Django user accounts using a ForeignKey relationship.
- Regular users can only access their own tickets.
- Administrators can access and manage all tickets.
- Environment variables are used to configure the secret key, debug mode and allowed hosts.

## 5. API Usage

### Authentication

To obtain an authentication token, send a POST request to:

`http://127.0.0.1:8000/api/token/`

Provide your username and password:

```json
{
    "username": "your_username",
    "password": "your_password"
}
```

Include the returned token in the Authorization header when accessing protected endpoints:

```text
Authorization: Token YOUR_AUTHENTICATION_TOKEN
```

### API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/token/` | Obtain authentication token |
| GET | `/api/tasks/` | Retrieve support tickets |
| POST | `/api/tasks/` | Create a support ticket |
| GET | `/api/tasks/<id>/` | Retrieve a specific ticket |
| PUT | `/api/tasks/<id>/` | Fully update a support ticket |
| PATCH | `/api/tasks/<id>/` | Partially update a support ticket |
| DELETE | `/api/tasks/<id>/` | Delete a support ticket |

### User Roles and Permissions

**Administrator**
- Can view all support tickets.
- Can create support tickets.
- Can update and delete support tickets.
- Can change ticket status and closure information.

**Regular User**
- Can create support tickets.
- Can view their own support tickets.
- Can update and delete their own support tickets.
- Cannot access tickets belonging to other users.
- Cannot modify protected administrative fields.

## 6. Automated Testing

The project includes automated API tests using Django REST Framework's `APITestCase`.

The tests cover:

- Authentication requirements.
- Ticket creation.
- Ticket ownership restrictions.
- Unauthorized ticket updates and deletions.
- Partial ticket updates using PATCH.
- Administrator permissions.
- Restrictions on regular users changing ticket status.
- Ticket visibility for regular users and administrators.

To run the automated tests:

```bash
python manage.py test myapp
```

## 7. Django Administration

Access the administration panel at:

`http://127.0.0.1:8000/admin/`

Log in using your administrator account.

## 8. Developer Information

**Name:** Phillip Mbale

**Email:** phillipmbale51@gmail.com

**Phone:** +265996508921

**GitHub:** https://github.com/Phillipking101/Mini_Help_Desk
