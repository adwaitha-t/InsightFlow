InsightFlow — Business Intelligence Dashboard
InsightFlow is a lightweight business intelligence dashboard that allows users to upload CSV and Excel datasets, process them with Python, and view key business metrics in a simple React interface.
Features
- Upload CSV (.csv) and Excel (.xlsx) datasets.
- Process uploaded data using Python and Pandas.
- Calculate key performance indicators:
  - Total Sales
  - Total Profit
  - Total Records
  - Average Sales
- Store uploaded dataset metadata in Microsoft SQL Server.
- Expose backend functionality through a FastAPI REST API.
- Display upload success and error messages in the React dashboard.
The current dashboard intentionally focuses on KPI cards and dataset upload. Charts are not included.

Technology Stack
Frontend
- React
- Vite
- CSS
Backend
- Python
- FastAPI
- Pandas
- SQLAlchemy
Database
- Microsoft SQL Server
- pyodbc
Project Structure
InsightFlow/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── upload.py
│   │   ├── analytics.py
│   │   ├── database.py
│   │   └── models.py
│   ├── init_db.py
│   └── venv/                  # Local virtual environment; do not commit
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   └── ...
│   ├── package.json
│   └── ...
│
└── README.md
Prerequisites
Install the following before running the project:
- Python 3.11 or a compatible Python 3 version
- Node.js and npm
- Microsoft SQL Server
- Microsoft ODBC Driver 18 for SQL Server (or the driver configured in backend/app/database.py)
- Git
Setup and Run
1. Clone the repository
git clone https://github.com/YOUR-USERNAME/InsightFlow.git
cd InsightFlow
2. Configure the database
Create a SQL Server database named:
CREATE DATABASE InsightFlow;
The current backend database configuration uses a local SQL Server instance with Windows Authentication. If your SQL Server instance or authentication method is different, update the connection settings in:
backend/app/database.py
Do not commit passwords, API keys, or other credentials.
3. Set up the backend
Open a terminal in the project folder:
cd backend
python -m venv venv
Activate the virtual environment.

Windows PowerShell:
.\venv\Scripts\Activate.ps1
Install the backend dependencies:
pip install fastapi uvicorn pandas python-multipart openpyxl sqlalchemy pyodbc
Create the database tables:
python init_db.py
Start the FastAPI server:
python -m uvicorn app.main:app --reload
The backend runs at:
http://127.0.0.1:8000
Interactive API documentation:
http://127.0.0.1:8000/docs
4. Set up the frontend
Open a second terminal:
cd frontend
npm install
npm run dev
Open the local URL printed by Vite, usually:
http://localhost:5173
Keep both frontend and backend servers running while using the application.
API Endpoints
Method	Endpoint	Description
GET	/	Returns the API welcome message and status
GET	/health	Checks backend health
POST	/upload	Uploads and processes a CSV or Excel dataset
GET	/datasets	Returns uploaded dataset metadata


Using the Dashboard
1. Start the backend and frontend servers.
2. Open the frontend in your browser.
3. Select Upload Dataset.
4. Choose a .csv or .xlsx file.
5. After successful processing, the KPI cards display the calculated metrics.
The sales and profit metrics depend on the relevant columns being present in the uploaded dataset and matching the column names expected by the backend analytics code.
Notes
- The uploaded dataset is processed by the backend. The current SQL Server table stores dataset metadata such as filename, row count, column count, and upload timestamp.
- The project currently uses a local SQL Server configuration. Update it for your own environment before running the application elsewhere.
- The venv, node_modules, local datasets, and environment files should not be committed to GitHub.
Future Improvements
- Add interactive charts and visual analysis.
- Add user authentication and role-based access.
- Add dataset preview and upload history to the dashboard.
- Add more data-cleaning options and downloadable reports.
- Add automated tests and deployment configuration.
Author
Adwaitha
Adwaitha

Built as a full-stack Business Intelligence Dashboard project using React, FastAPI, Python, Pandas, and Microsoft SQL Server.
