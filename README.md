# Record Tracker System

A full-stack Record Tracker application built using React.js, FastAPI, and PostgreSQL.

The application allows users to create, view, update, and manage records through a responsive web interface while storing data securely in a PostgreSQL database.

---

## Technologies Used

### Frontend
- React.js
- Axios
- CSS

### Backend
- FastAPI
- SQLAlchemy
- Pydantic

### Database
- PostgreSQL

### Tools
- Git & GitHub
- REST APIs

---

## Features

- Create Records
- View Records
- Update Records
- Delete Records
- RESTful API Integration
- PostgreSQL Database Storage
- Responsive User Interface

---

## Project Structure

```text
FAST-API-DEMO/
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
├── database.py
├── database_models.py
├── models.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Backend Setup

### Create Virtual Environment

```bash
python -m venv myenv
```

### Activate Environment

Windows:

```bash
myenv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file:

```env
DATABASE_URL=postgresql://username:password@localhost:5432/record_tracker
```

### Run Backend

```bash
uvicorn main:app --reload
```

Backend URL:

```text
http://localhost:8000
```

API Documentation:

```text
http://localhost:8000/docs
```

---

## Frontend Setup

Navigate to frontend:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Run React:

```bash
npm start
```

Frontend URL:

```text
http://localhost:3000
```

---

## Database Setup

Create PostgreSQL database:

```sql
CREATE DATABASE record_tracker;
```

Update your `.env` configuration with your PostgreSQL credentials.

---

## API Endpoints

### Get Records

```http
GET /records
```

### Create Record

```http
POST /records
```

### Update Record

```http
PUT /records/{id}
```

### Delete Record

```http
DELETE /records/{id}
```

---

## Future Improvements

- User Authentication
- Role-Based Access Control
- Search and Filtering
- Export Records to Excel/PDF
- Docker Deployment

---

## Author

Rael Wamaya Achieng'