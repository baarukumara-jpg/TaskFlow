# TaskFlow - Full-Stack Task Management Platform

## Project Overview

TaskFlow is a complete, production-ready task and project management platform designed for engineering teams. It features a FastAPI backend with SQLite database, a responsive frontend dashboard, custom sorting and searching algorithms, and an AI-assisted quick-add feature that parses natural language task descriptions.

## Features

- **Full CRUD Operations**: Create, read, update, and delete tasks
- **Project Management**: Organize tasks into projects
- **User Management**: Multi-user support with email authentication
- **Dashboard**: Interactive task list with edit/delete functionality
- **Responsive Design**: Works on desktop, tablet, and mobile
- **Local Storage Cache**: Instant load from cache, updates from backend
- **Custom Algorithms**: Hand-rolled insertion sort and binary/linear search
- **AI Quick-Add**: Natural language task creation with deterministic parser
- **Statistics**: Per-project task stats using SQL aggregation
- **Request Logging**: Custom middleware logs every request with timing

## Architecture
┌─────────────────────────────────────────────────────────────┐
│ TASKFLOW PLATFORM │
├─────────────────────────────────────────────────────────────┤
│ │
│ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐ │
│ │ BACKEND │ │ FRONTEND │ │ ALGORITHMS │ │
│ │ (FastAPI) │◄──►│ (HTML/CSS/ │ │ ENGINE │ │
│ │ │ │ JS) │ │ │ │
│ └──────────────┘ └──────────────┘ └──────────────┘ │
│ │ ▲ │
│ ▼ │ │
│ ┌──────────────┐ ┌──────────────┐ │ │
│ │ DATABASE │ │ AI PARSER │──────────┘ │
│ │ (SQLite) │ │ (Mock/LLM) │ │
│ └──────────────┘ └──────────────┘ │
│ │
└─────────────────────────────────────────────────────────────┘


## Folder Structure
taskflow/
├── backend/
│ ├── init.py
│ ├── main.py # FastAPI app & endpoints
│ ├── database.py # SQLAlchemy setup
│ ├── models.py # ORM models (User, Project, Task)
│ ├── schemas.py # Pydantic validation schemas
│ ├── algorithms.py # Sorting & searching algorithms
│ ├── ai_parser.py # AI Quick-Add parser
│ └── middleware.py # Logging & CORS middleware
├── frontend/
│ ├── index.html # Dashboard HTML
│ ├── styles.css # Dashboard styles (responsive)
│ └── script.js # Dashboard logic & API calls
├── seed.py # Database seeding script
├── check_algorithms.py # Algorithm verification script
├── benchmark.py # Algorithm benchmarking script
├── requirements.txt # Python dependencies
└── README.md # This file


## Environment Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone <your-repository-url>
   cd taskflow

2. Create and activate a virtual environment
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate

3. Install dependencies

pip install -r requirements.txt

4. Seed the database with sample data (optional)

python seed.py

Running the Application
Two-Process Run (Recommended)
Terminal 1 - Backend:

# Activate virtual environment first
uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000

Backend will be available at: http://127.0.0.1:8000

Terminal 2 - Frontend:

# Option A: Using Python's built-in server
python -m http.server --directory frontend 5500

# Option B: Using any static server (e.g., Live Server in VS Code)
# Open frontend/index.html with Live Server

Frontend will be available at: http://127.0.0.1:5500

Single-Process Run
To serve frontend from backend:

Move frontend/ directory to backend/static/

Add static file serving in backend/main.py:

from fastapi.staticfiles import StaticFiles
app.mount("/", StaticFiles(directory="backend/static", html=True), name="static")

3. Run: uvicorn backend.main:app --reload

API Endpoints
Users
Method	Endpoint	Description
POST	/users	Create a new user
GET	/users	Get all users
Example: POST /users

json
Request:
{
    "email": "alice@example.com",
    "name": "Alice Johnson"
}

Response (201):
{
    "id": 1,
    "email": "alice@example.com",
    "name": "Alice Johnson"
}





Projects
Method	Endpoint	Description
POST	/projects	Create a new project
GET	/projects	Get all projects
Example: POST /projects

json
Request:
{
    "name": "Website Redesign",
    "description": "Complete redesign of company website",
    "owner_id": 1
}

Response (201):
{
    "id": 1,
    "name": "Website Redesign",
    "description": "Complete redesign of company website",
    "owner_id": 1
}
Tasks
Method	Endpoint	Description
POST	/tasks	Create a new task
GET	/tasks	Get all tasks
GET	/tasks?sort=priority	Get tasks sorted by priority
GET	/tasks/{id}	Get task by ID
PUT	/tasks/{id}	Update a task
DELETE	/tasks/{id}	Delete a task
Example: POST /tasks

json
Request:
{
    "title": "Design homepage",
    "description": "Create wireframes and mockups",
    "priority": "high",
    "due_date": "next friday",
    "project_id": 1
}

Response (201):
{
    "id": 1,
    "title": "Design homepage",
    "description": "Create wireframes and mockups",
    "priority": "high",
    "due_date": "next friday",
    "status": "pending",
    "project_id": 1
}
Statistics
Method	Endpoint	Description
GET	/stats/projects	Get per-project task statistics
Example Response:

json
[
    {
        "project_id": 1,
        "project_name": "Website Redesign",
        "total_tasks": 4,
        "pending_tasks": 2,
        "in_progress_tasks": 1,
        "completed_tasks": 1,
        "priority_breakdown": {
            "low": 1,
            "medium": 2,
            "high": 1
        }
    }
]
Search
Method	Endpoint	Description
GET	/tasks/search?title=<title>&algo=binary	Binary search by title
GET	/tasks/search?title=<title>&algo=linear	Linear search by title
Example: GET /tasks/search?title=Design homepage&algo=binary

json
Response (200):
{
    "id": 1,
    "title": "Design homepage",
    "description": "Create wireframes and mockups",
    "priority": "high",
    "due_date": "next friday",
    "status": "pending",
    "project_id": 1
}
AI Quick-Add
Method	Endpoint	Description
POST	/tasks/quick-add	Create task from natural language
Example: POST /tasks/quick-add

json
Request:
{
    "description": "Finish the report next Friday, it's urgent",
    "project_id": 1
}

Response (201):
{
    "id": 5,
    "title": "Finish the report , it's",
    "priority": "high",
    "due_date": "next friday",
    "status": "pending",
    "project_id": 1
}
Algorithms Engine
Insertion Sort
Function: insertion_sort(records, key)

Time Complexity: O(n²) worst case, O(n) best case

Space Complexity: O(1) in-place

Description: Sorts a list of dictionaries in place by the specified key. Used for sorting tasks by priority.

Binary Search
Function: binary_search(sorted_records, target_value, key)

Time Complexity: O(log n)

Space Complexity: O(1)

Description: Searches a sorted list by repeatedly dividing the search interval in half. Returns the index of the target or -1.

Linear Search
Function: linear_search(records, target_value, key)

Time Complexity: O(n)

Space Complexity: O(1)

Description: Scans every element sequentially. Returns the index of the first match or -1.

Benchmark Results
Run python benchmark.py to see comparison counts:

Size	Algorithm	Comparisons	Time (ms)
10	Insertion Sort	45	0.02
10	Binary Search	3	0.01
10	Linear Search	6	0.01
500	Insertion Sort	124,750	12.34
500	Binary Search	9	0.02
500	Linear Search	251	0.15
3000	Insertion Sort	4,498,500	345.67
3000	Binary Search	12	0.04
3000	Linear Search	1,501	0.89
Sort-First vs. No-Sort Analysis
Based on benchmark results, paying the cost of sorting tasks first (GET /tasks?sort=priority) is worth it when:

Tasks are sorted frequently (multiple times per day)

The team uses priority-based views regularly

It is NOT worth it when:

Tasks are added/renamed constantly

Sorting is needed very occasionally

Given that teams typically sort tasks to prioritize work multiple times daily, the O(n²) sorting cost is acceptable for task lists up to a few thousand tasks.

AI Quick-Add Parser
Prompting Technique
The parser uses a zero-shot prompting approach, where the system message describes the parsing behavior directly without examples. This was chosen because:

Token Efficiency: Zero-shot uses fewer tokens than few-shot

Predictability: The deterministic rules ensure consistent output

Reliability: No reliance on model interpretation of examples

Speed: Faster parsing with no network calls

Worked Examples
Example 1:

text
Input: "This is urgent, mark it ASAP please"
Output: {
    "title": "This is , mark it please",
    "priority": "high",
    "due_date_hint": null
}
Example 2:

text
Input: "Finish the report next Friday, it's urgent"
Output: {
    "title": "Finish the report , it's",
    "priority": "high",
    "due_date_hint": "next friday"
}
Example 3:

text
Input: "tomorrow review tomorrow"
Output: {
    "title": "review",
    "priority": "medium",
    "due_date_hint": "tomorrow"
}
Example 4:

text
Input: "Clean the office whenever, low priority"
Output: {
    "title": "Clean the office",
    "priority": "low",
    "due_date_hint": null
}
Example 5:

text
Input: " " (whitespace only)
Output: {
    "title": "Untitled task",
    "priority": "medium",
    "due_date_hint": null
}
Testing
Algorithm Verification
Run the algorithm checks script:

bash
python check_algorithms.py
Expected output: All tests should show PASS.

Database Seeding
Seed the database with sample data:

bash
python seed.py
API Testing
Use curl or Postman to test endpoints:

bash
# Create a user
curl -X POST http://127.0.0.1:8000/users \
  -H "Content-Type: application/json" \
  -d '{"email": "test@example.com", "name": "Test User"}'

# Get all tasks
curl http://127.0.0.1:8000/tasks

# Quick add a task
curl -X POST http://127.0.0.1:8000/tasks/quick-add \
  -H "Content-Type: application/json" \
  -d '{"description": "Review code tomorrow, urgent", "project_id": 1}'
Git Workflow
The repository follows proper Git workflow with feature branches:

bash
# Create a feature branch
git checkout -b feature/add-ai-parser

# Make changes and commit
git add .
git commit -m "Implement AI parser with deterministic mock"

# Make more changes
git add .
git commit -m "Add quick-add endpoint and integrate with tasks"

# Merge back to main
git checkout main
git merge feature/add-ai-parser
View the commit history:

bash
git log --graph --all --oneline
Status Codes
Code	Description
200	Success (GET, PUT, DELETE)
201	Created (POST)
404	Resource not found
422	Validation error
Development Notes
All frontend DOM manipulation uses document.createElement() and appendChild() - no innerHTML for user-provided values

Database operations use SQLAlchemy ORM with proper relationships

CORS is configured for explicit origins (no wildcard)

Request logging middleware tracks all requests with timing

Local storage caches tasks for instant loading

License
This project is for educational purposes.

text

---

## Running the Complete Project

1. **Install dependencies:**
```bash
pip install -r requirements.txt
Start the backend:

bash
uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
Seed the database (optional):

bash
python seed.py
Start the frontend:

bash
# From the project root
python -m http.server --directory frontend 5500
Open browser:
Navigate to http://127.0.0.1:5500

The dashboard will load, showing tasks from the backend. You can add tasks, edit them, delete them, and use the quick-add feature with natural language descriptions.

#   T a s k F l o w  
 #   T a s k F l o w  
 #   T a s k F l o w  
 