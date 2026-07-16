# TaskFlow Pro – Smart To-Do List Management System

TaskFlow Pro is a modern, highly responsive, and premium task management web application built using **Python Streamlit**. It features secure user authentication, a Notion/ClickUp style interactive dashboard, full task lifecycle management (CRUD), task archiving (recycle bin), productivity trends tracking, and custom CSS styling with full light and dark mode compatibility.

---

## Features

- **🔐 Secure Authentication System**: User registration and login utilizing SHA-256 password salting and hashing with input validations.
- **📊 Notion-Style Dashboard**: Clean visual metric counters showing pending, completed, and archived counts alongside task management tables.
- **✨ Custom Multi-Page Routing**: Secure dynamic sidebar layout hiding protected pages when logged out, and auth pages when logged in.
- **✏️ Interactive Task Manager**: Inline editing, task search, status toggles, soft deletes, and custom filter views (Overdue, Today, High Priority, and more).
- **📈 Productivity Analytics**: Live interactive Plotly charts plotting weekly productivity trends and monthly task completion rates.
- **🌓 Dynamic Design System**: Full Custom CSS stylesheet integration with custom cards, soft shadows, custom buttons, and a global Light/Dark mode toggle.
- **📦 Reliable Data Persistence**: Local thread-safe JSON database storage with atomic write protection.

---

## Folder Structure

```
TaskFlowPro/
│
├── app.py                     # Application entrypoint & page router
├── requirements.txt           # Package dependencies
├── render.yaml                # Render service deployment blueprint
├── README.md                  # Detailed user documentation
├── .gitignore                 # Version control exclusions
├── .env                       # Environment configuration variables
│
├── database/
│   ├── users.json             # Stores registered user accounts
│   ├── tasks.json             # Stores user active tasks
│   └── history.json           # Stores soft-deleted tasks
│
├── pages/
│   ├── Dashboard.py           # Notion-style task workspace view
│   ├── History.py             # Recycle bin showing archived items
│   ├── Login.py               # Credentials login form
│   ├── Register.py            # Account registration form
│   └── Profile.py             # Credentials and productivity charts
│
├── utils/
│   ├── auth.py                # Password hashing and authentication checks
│   ├── database.py            # Thread-safe JSON database read/write helpers
│   ├── task_manager.py        # Active task CRUD actions
│   ├── history_manager.py     # Task restore and purging logic
│   └── styles.py              # Injected CSS stylesheet & metric cards
│
└── assets/
    ├── logo.png               # Custom generated vector app logo
    └── background.png         # Custom generated wave bg asset
```

---

## Installation & Setup

To run TaskFlow Pro locally, follow these steps:

### Prerequisites
- Python 3.12 or newer installed on your computer.

### Step 1: Clone or Copy the Workspace
Navigate into the project workspace directory:
```bash
cd "smarttodolist 2"
```

### Step 2: Set Up Virtual Environment (Recommended)
Create and activate a virtual environment:
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3: Install Package Dependencies
Install the required dependencies using pip:
```bash
pip install -r requirements.txt
```

### Step 4: Run the Application
Start the Streamlit local server:
```bash
streamlit run app.py
```
The application will automatically launch in your default web browser at `http://localhost:8501`.

---

## Render Deployment Instructions

This application is ready for production and can be deployed directly on **Render** without modifications using the built-in `render.yaml` configuration.

### Render Blueprint Steps
1. Push this project folder to your GitHub or GitLab repository.
2. Log into your account on [Render](https://render.com/).
3. In the Render Dashboard, click **New +** and select **Blueprint**.
4. Connect your GitHub repository containing this project.
5. Render will automatically parse the `render.yaml` file and configure:
   - **Service Type**: Web Service
   - **Environment**: Python
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`
6. Click **Approve** to build and launch your instance.

---

## Verification & Testing
To verify the application operations:
1. Try registering a user with mismatched passwords or an existing username to verify inline validation alerts.
2. Complete a few tasks and soft-delete one to test state persistence.
3. Check the Profile page to verify progress bar updates and analytics graphs.
4. Toggle "Visual Mode" in the sidebar to test custom dark mode styling adjustments.

---

## License

This project is licensed under the MIT License - see the LICENSE file for details.
