# AI Agent Application

A Python-based AI Agent application framework with modular architecture for building intelligent agents.

## 📁 Project Structure

```
agentDev/
├── agents/          # Agent implementations
├── config/          # Configuration files
├── data/            # Data storage
├── logs/            # Log files
├── src/             # Main application source code
├── tests/           # Test files
├── tools/           # Tools and utilities for agents
├── utils/           # Helper utilities
├── requirements.txt # Python dependencies
└── README.md        # This file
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
   - Create a `.env` file in the root directory
   - Add your environment variables (see `.env.example` if available)
   - Example:
     ```env
     API_KEY=your_api_key_here
     DEBUG=True
     LOG_LEVEL=INFO
     ```

## 📦 Dependencies

Key dependencies include:
- `python-dotenv` - Environment variable management
- `httpx` - HTTP client library
- `requests` - HTTP library
- `PyYAML` - YAML file parsing
- And more (see `requirements.txt` for complete list)

## 🏗️ Architecture

### Agents (`agents/`)
Place your agent implementations here. Each agent should be a self-contained module.

### Tools (`tools/`)
Reusable tools and utilities that agents can use to perform specific tasks.

### Configuration (`config/`)
Configuration files for different environments and settings.

### Source Code (`src/`)
Main application entry points and core logic.

### Utilities (`utils/`)
Helper functions and utilities used across the application.

## 🔧 Usage

### Running the Application

```bash
python src/main.py
```

### Development

1. Add your agent implementations in the `agents/` directory
2. Create tools in the `tools/` directory
3. Configure settings in the `config/` directory
4. Write tests in the `tests/` directory

## 📝 Environment Variables

Create a `.env` file in the root directory with your configuration:

```env
# API Keys
API_KEY=your_key_here

# Application Settings
DEBUG=False
LOG_LEVEL=INFO

# Agent Settings
AGENT_NAME=MyAgent
```

## 🧪 Testing

Run tests using your preferred test framework:

```bash
pytest tests/
```

## 📊 Logging

Logs are stored in the `logs/` directory. Configure logging levels in your environment variables or configuration files.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License.

## 🔗 Resources

- [Python Documentation](https://docs.python.org/3/)
- [python-dotenv Documentation](https://pypi.org/project/python-dotenv/)

## 📧 Contact

For questions or support, please open an issue in the repository.
