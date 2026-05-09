# GOIT Python Web HW10

REST API for managing user-owned contacts with authentication, authorization, email verification, rate limiting, CORS, and Cloudinary avatar upload.

The project was created for GOIT Python Web homework 10.

## Description

This project continues the contacts API from homework 8 and adds user authentication and security features.

Users can register, verify their email, log in, receive a JWT access token, and manage only their own contacts.

## Features

- User registration
- Password hashing
- User login
- JWT authorization with `access_token`
- Email verification
- Protected contact routes
- User access only to their own contacts
- Create, read, update, and delete contacts
- Search contacts by first name, last name, or email
- Get contacts with birthdays in the next 7 days
- `/users/me` endpoint
- Rate limiting for `/users/me`
- CORS enabled
- Cloudinary avatar upload
- Swagger documentation

## Environment Variables

Create a `.env` file in the project root.

```env
POSTGRES_DB=hw10
POSTGRES_USER=postgres
POSTGRES_PASSWORD=567234
POSTGRES_HOST=localhost
POSTGRES_PORT=5432

SECRET_KEY=change_this_secret_key_later
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

CLOUDINARY_NAME=your_cloudinary_cloud_name
CLOUDINARY_API_KEY=your_cloudinary_api_key
CLOUDINARY_API_SECRET=your_cloudinary_api_secret
```

## How to Run

### 1. Clone the Repository

```bash
git clone https://github.com/osovetovs/goit-pythonweb-hw-10.git
cd goit-pythonweb-hw-10
```

### 2. Create Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate Virtual Environment

Windows:

```bash
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Start PostgreSQL

```bash
docker compose up -d
```

### 6. Run the API

```bash
uvicorn main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

## Database Configuration

The project uses PostgreSQL through Docker Compose.

```text
Database: hw10
User: postgres
Host: localhost
Port: 5432
```

## Authentication Flow

### Register User

```http
POST /auth/signup
```

Example body:

```json
{
  "username": "John",
  "email": "john@example.com",
  "password": "123456"
}
```

Successful response:

```text
201 Created
```

If a user with the same email already exists:

```text
409 Conflict
```

### Email Verification

After signup, the app prints a verification link in the terminal:

```text
Email verification link: http://127.0.0.1:8000/auth/verify/<token>
```

Open the link to confirm the user email.

### Login

```http
POST /auth/login
```

Swagger uses form data:

```text
username: john@example.com
password: 123456
```

Successful response:

```json
{
  "access_token": "jwt_token_here",
  "token_type": "bearer"
}
```

If the user does not exist or the password is invalid:

```text
401 Unauthorized
```

## User Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/users/me` | Get current authorized user |
| `PATCH` | `/users/avatar` | Upload/update user avatar through Cloudinary |

`/users/me` is rate limited.

## Contact Endpoints

All contact endpoints require JWT authorization.

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/contacts/` | Create a new contact |
| `GET` | `/contacts/` | Get current user's contacts |
| `GET` | `/contacts/{contact_id}` | Get one contact by ID |
| `PUT` | `/contacts/{contact_id}` | Update contact |
| `DELETE` | `/contacts/{contact_id}` | Delete contact |
| `GET` | `/contacts/birthdays` | Get contacts with birthdays in the next 7 days |

## Search Contacts

Contacts can be searched using query parameters:

```text
GET /contacts/?first_name=John
GET /contacts/?last_name=Doe
GET /contacts/?email=john
```

Example:

```text
http://127.0.0.1:8000/contacts/?first_name=John
```

## Example Contact JSON

```json
{
  "first_name": "John",
  "last_name": "Doe",
  "email": "john.doe@example.com",
  "phone": "+1234567890",
  "birthday": "1995-05-12",
  "additional_data": "Test contact"
}
```

## Example Contact Response

```json
{
  "first_name": "John",
  "last_name": "Doe",
  "email": "john.doe@example.com",
  "phone": "+1234567890",
  "birthday": "1995-05-12",
  "additional_data": "Test contact",
  "id": 1,
  "owner_id": 1
}
```

## Avatar Upload

Endpoint:

```http
PATCH /users/avatar
```

Requirements:

- User must be authorized.
- Request must include an uploaded image file.
- The image is uploaded to Cloudinary.
- User `avatar` field is updated with the Cloudinary URL.

## Stop Services

```bash
docker compose down
```

To remove the database volume:

```bash
docker compose down -v
```