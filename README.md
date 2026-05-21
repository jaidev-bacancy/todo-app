# Todo App

A minimal full-stack Todo application built using:

- FastAPI
- Pydantic
- Vanilla HTML/CSS/JavaScript

## Features

- Create tasks
- Read all tasks
- Read individual tasks
- Update task status
- Delete tasks
- UUID-based task management
- Timestamp tracking

---

## Project Structure

```text
todo_app/
│
├── app/
│   ├── main.py
│   ├── models.py
│   ├── routes.py
│   └── schemas.py
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── venv/
│
├── requirements.txt
├── README.md
└── .gitignore
````

---

## Installation

Clone the repository:

```bash
git clone <your-repo-url>
cd todo_app
```

Create virtual environment:

```bash
python -m venv venv
```

Activate virtual environment:

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Run the Application

```bash
uvicorn app.main:app --reload
```

Open browser:

```text
http://127.0.0.1:8000
```

---

## API Endpoints

| Method | Endpoint         | Description     |
| ------ | ---------------- | --------------- |
| GET    | /tasks           | Get all tasks   |
| GET    | /tasks/{task_id} | Get single task |
| POST   | /tasks           | Create task     |
| PATCH  | /tasks/{task_id} | Update task     |
| DELETE | /tasks/{task_id} | Delete task     |

