# AI Agent Application

A simple FastAPI-based AI Agent application using Google ADK.

## 📁 Project Structure

```
agentDev/
├── src/
│   └── app/
│       ├── __init__.py
│       ├── main.py              # FastAPI application entry point
│       │
│       ├── api/                 # API endpoints
│       │   ├── router.py        # Main API router
│       │   └── v1/
│       │       ├── api.py       # v1 API router
│       │       └── endpoints/
│       │           └── health.py # Health check endpoint
│       │
│       ├── core/                # Core configuration
│       │   ├── config.py        # App configuration
│       │   └── logging.py       # Logging setup
│       │
│       ├── agents/              # Agent implementations
│       │   ├── __init__.py
│       │   └── base.py          # Base agent interface
│       │
│       └── utils/               # Utility functions
│           └── __init__.py
│
├── frontend/                    # Frontend application
│   ├── index.html              # Main HTML file
│   ├── static/                 # Static assets
│   │   ├── css/
│   │   │   └── style.css       # Styles
│   │   └── js/
│   │       └── app.js          # JavaScript logic
│   ├── package.json            # Frontend dependencies (optional)
│   └── vite.config.js          # Vite config (optional)
│
├── tests/                       # Test files
├── scripts/                     # Utility scripts
├── requirements.txt             # Python dependencies
├── pyproject.toml              # Project configuration
├── Dockerfile                  # Docker configuration
├── docker-compose.yml          # Docker Compose configuration
└── README.md                   # This file
```

## 🚀 Getting Started

### Prerequisites

- Python 3.12 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd agentDev
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv agentdev
   
   # On Windows (CMD)
   agentdev\Scripts\activate.bat
   
   # On Windows (PowerShell)
   agentdev\Scripts\Activate.ps1
   
   # On macOS/Linux
   source agentdev/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   Create a `.env` file in the root directory:
   ```env
   APP_NAME=AI Agent API
   APP_VERSION=0.1.0
   DEBUG=False
   LOG_LEVEL=INFO
   ```

## 🔧 Usage

### Running the Application

**Development mode (recommended):**
```bash
python run.py
```

**Alternative methods:**
```bash
# From project root
python src/main.py

# Using uvicorn directly (from project root)
uvicorn src.app.main:app --reload --host 127.0.0.1 --port 8000
```

**Using Docker:**
```bash
docker-compose up
```

The application will be available at `http://localhost:8000`

- **Frontend**: `http://localhost:8000/` - Main application UI
- **API Docs**: `http://localhost:8000/docs` - Swagger UI
- **Health Check**: `http://localhost:8000/api/v1/health` - API health endpoint

## 🎨 Frontend Development

The frontend is set up as simple static HTML/CSS/JS files served by FastAPI.

### Option 1: Simple Static Files (Current)

The frontend files in `frontend/` are automatically served by FastAPI. Just edit the files and refresh your browser.

### Option 2: Using Vite (Optional)

If you want to use a build tool or add a framework (React, Vue, etc.):

```bash
cd frontend
npm install
npm run dev  # Development server on port 3000
npm run build  # Build for production
```

See `frontend/README.md` for more details.

## 🤖 Using Google ADK

This project uses Google ADK for agent functionality. To create an agent:

```bash
adk create my_agent
```

## 📦 Dependencies

- `fastapi` - Modern web framework
- `uvicorn` - ASGI server
- `python-dotenv` - Environment variable management
- `google-adk` - Google Agent Development Kit
- `pydantic` - Data validation

## 🏗️ Architecture

This is a minimal structure designed to be extended:

- **Frontend** (`frontend/`) - User interface (HTML/CSS/JS, can be extended with React/Vue)
- **API Layer** (`src/app/api/`) - HTTP endpoints
- **Core** (`src/app/core/`) - Configuration and logging
- **Agents** (`src/app/agents/`) - Agent implementations (using Google ADK)
- **Utils** (`src/app/utils/`) - Helper functions

The FastAPI backend serves both the API endpoints and the frontend static files.

## 📝 Environment Variables

Create a `.env` file:
```env
APP_NAME=AI Agent API
APP_VERSION=0.1.0
DEBUG=False
LOG_LEVEL=INFO
```

## 🧪 Testing

```bash
pytest tests/
```

## 🐳 Docker

```bash
docker-compose up
```

## 📄 License

MIT

## 🔗 Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Google ADK Documentation](https://google.github.io/adk-docs/)
