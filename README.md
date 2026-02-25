# 💰 Finance Tracker (Antigravity Edition)

A professional, event-driven personal finance management system built with Python. Designed with the **Antigravity Architecture** for modularity, scalability, and plugin support.

![Status](https://img.shields.io/badge/status-active-success.svg)
![Python](https://img.shields.io/badge/python-3.11+-blue.svg)
![Coverage](https://img.shields.io/badge/coverage-90%25-green.svg)

## 🏗 Architecture

The system follows a clean, layered architecture:

```mermaid
graph TD
    User[User] --> CLI[CLI / Menu]
    CLI --> Services[Service Layer]
    Services --> Domain[Domain Layer]
    Services --> Repos[Repositories]
    Repos --> DB[(SQLite Database)]
    
    Services --> Dispatcher{Event Dispatcher}
    Dispatcher --> Plugins[Plugin System]
    Dispatcher --> Logger[Logging]
    
    subgraph Core
    Domain
    Repos
    Services
    end
    
    subgraph Antigravity
    Dispatcher
    Plugins
    end
```

### Key Components
- **Core**: Domain models (`Transaction`, `Budget`), Repositories (SQLite persistence), and Services (Business Logic).
- **Antigravity Engine**: A lightweight dependency injection container and event dispatcher that powers the plugin system.
- **Plugins**: Extensible modules that react to system events (e.g., `anomaly_detector`).
- **Reports**: Matplotlib-based charting and statistical forecasting.

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/amanshu999/CLI-Finance.git
   cd fintrack
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```
   *(Note: Requires `rich`, `matplotlib`, `pytest`, `pytest-cov`)*

3. **Initialize Database (Required)**
   ```bash
   python manage.py init-db
   ```
   *This creates the SQLite database and all necessary tables.*

4. **Seed Sample Data (Optional)**
   Populate the database with 6 months of realistic dummy data:
   ```bash
   python manage.py seed
   ```

## 📖 Usage

### Quick Start (Demo)
See the API in action programmatically. This script simulates transactions, budgeting, analytics, and reporting:
```bash
python demo.py
```
*Output will be saved to the `exports/` folder.*

### Interactive Application
Launch the Command Line Interface to manage your finances interactively:
```bash
python manage.py run
```
Use the arrow keys to navigate the menu:
- **Add Transaction**: Log expenses.
- **View Transactions**: See history.
- **Manage Budgets**: Set monthly limits per category.
- **Reports**: Generate visualizations.

## ✨ Features

- **Event-Driven Architecture**: Decoupled components communicate via events (`transaction.created`, `budget.exceeded`).
- **Plugin System**: Drop python scripts into `plugins/` to extend functionality without touching core code.
- **Advanced Reporting**:
  - Spending distribution (Pie/Bar charts).
  - Trend analysis.
  - **Forecasting**: Predict future spending using Linear Regression and Moving Averages.
- **Data Export**: Export data to CSV and JSON formats.
- **Robust Logging**: JSON-structured, rotating logs for production monitoring.

## 🔌 Plugin System

The Antigravity Engine automatically loads plugins from `finance_tracker/plugins/`.

**Example Plugin (`anomaly_detector.py`)**:
```python
def setup(dispatcher):
    dispatcher.register("transaction.created", check_anomaly)

def check_anomaly(event):
    if event.payload['amount'] > 1000:
        logger.warning(f"High value transaction detected: {event.payload}")
```
Just create a new `.py` file with a `setup(dispatcher)` function!

## 🧪 Testing...

The project maintains **90% code coverage**.

Run tests:
```bash
python -m pytest
```

Check coverage:
```bash
python -m pytest --cov=finance_tracker finance_tracker/tests/
```

## 📂 Project Structure

```
finance_tracker/
├── antigravity/    # Engine, Container, Plugin Framework
├── cli/            # Interactive Console UI
├── core/           # Business Logic & Database
├── plugins/        # User extensions
├── reports/        # Charts & Forecasting
├── utils/          # Logging & Exports
└── tests/          # Unit Tests
```

---
Built by **Amanshu** 🚀
