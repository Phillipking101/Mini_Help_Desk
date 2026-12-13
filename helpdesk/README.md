# Mini Help Desk API

## 1. Project Description

The Mini Help Desk API is a Python-based application developed using Django and Django REST Framework. It allows users to create, retrieve, update and delete support tickets through REST API endpoints.

The application includes user authentication and two user roles: Administrator and Regular User.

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
cd helpdesk
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment

Windows:

```powershell
.\venv\Scripts\Activate
```

### Step 5: Install project dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Apply database migrations

```bash
python manage.py migrate
```

### Step 7: Create an administrator account

```bash
python manage.py createsuperuser
```

### Step 8: Run the application

```bash
python manage.py runserver
```

## 4. Configuration

- The application uses SQLite as its relational database.
- Django REST Framework is configured for token-based authentication.
- Users must authenticate before accessing protected API endpoints.
- Administrator accounts are created using Django's superuser command.
- Database migrations must be applied before running the application.

## 5. Usage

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
| PUT | `/api/tasks/<id>/` | Update a support ticket |
| DELETE | `/api/tasks/<id>/` | Delete a support ticket |

### User Roles

- **Administrator:** Can view and manage all support tickets.
- **Regular User:** Can view and manage their own support tickets.

### Django Administration

Access the administration panel at:

`http://127.0.0.1:8000/admin/`

Log in using your administrator account.

## 6. Developer Information

**Name:** Phillip Mbale

**Email:** phillipmbale51@gmail.com

**Phone:** +265996508921

**GitHub:** https://github.com/Phillipking101/Mini_Help_Desk.git