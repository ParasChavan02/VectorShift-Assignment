# VectorShift Workflow Builder

A visual node-based workflow editor for composing data pipelines and automated processes. Build complex workflows by dragging and connecting reusable components in an intuitive graph interface.

## Features

- **Visual Pipeline Editor** - Drag-and-drop node composition with real-time visualization
- **Multi-Node Support** - API calls, database operations, LLM processing, email delivery, filtering, and more
- **DAG Validation** - Ensures workflows are acyclic and properly structured
- **Modern Tech Stack** - React Flow frontend with FastAPI backend

## Tech Stack

- **Frontend**: React 18, React Flow 11, CSS3
- **Backend**: FastAPI, Python 3.x
- **Architecture**: REST API with CORS support

## Quick Start

### Prerequisites
- Node.js 14+ and npm
- Python 3.8+

### Backend Setup
```bash
cd backend
pip install fastapi uvicorn python-multipart
uvicorn main:app --reload --port 8000
```

### Frontend Setup
```bash
cd frontend
npm install
npm start
```

The application will open at `http://localhost:3000` and connect to the backend at `http://localhost:8000`.

## Project Structure

```
VectorShift/
├── backend/              # FastAPI server with pipeline validation
│   └── main.py          # Core pipeline logic and DAG validation
├── frontend/            # React application
│   ├── src/
│   │   ├── nodes/       # Node type implementations (API, DB, LLM, etc.)
│   │   ├── components/  # Reusable UI components
│   │   ├── styles/      # Workflow styling
│   │   └── App.js       # Main application entry
│   └── package.json
└── README.md
```

## Supported Node Types

- **Input** - Data entry points
- **API** - HTTP endpoint integrations
- **Database** - Data persistence and queries
- **LLM** - Language model processing
- **Email** - Message delivery
- **Filter** - Conditional logic
- **Text** - Text transformations
- **Condition** - Workflow branching
- **Output** - Result collection

## API Endpoints

- `GET /` - Health check
- `POST /pipeline` - Execute pipeline workflow

## Development

Build the frontend:
```bash
cd frontend
npm run build
```

Run tests:
```bash
cd frontend
npm test
```

## License

Proprietary - VectorShift Technical Assessment
