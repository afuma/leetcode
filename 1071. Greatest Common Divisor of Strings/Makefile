# =============================
#        Makefile Python
# =============================

VENV = .venv
PYTHON = $(VENV)/bin/python
PIP = $(VENV)/bin/pip
PYTEST = $(VENV)/bin/pytest
TEST_DIR = test

# =============================
#           RULES
# =============================

# Default rule
all: help

# Create virtual environment + install dependencies
$(VENV)/bin/activate:
	@echo "📦 Creating virtual environment..."
	@python3 -m venv $(VENV)
	@echo "📥 Installing dependencies..."
	@$(PIP) install --upgrade pip
	@$(PIP) install pytest
	@echo "✅ Virtual environment ready."

# Run tests
test: $(VENV)/bin/activate
	@echo "🔍 Running tests..."
	@$(PYTEST) -q $(TEST_DIR)

# Remove Python cache files
clean:
	@echo "🧹 Cleaning __pycache__ and *.pyc..."
	@find . -type d -name "__pycache__" -exec rm -rf {} +
	@find . -type f -name "*.pyc" -delete

# Full clean including virtual environment
fclean: clean
	@echo "🧨 Removing virtual environment and pytest cache..."
	@rm -rf $(VENV)
	@rm -rf .pytest_cache

# Rebuild: full clean + test
re: fclean test

# Help message
help:
	@echo "📌 Available Makefile commands:"
	@echo "  make all      - Show help"
	@echo "  make test     - Create venv (if needed) & run pytest"
	@echo "  make clean    - Remove __pycache__ and .pyc files"
	@echo "  make fclean   - Full clean including .venv and pytest cache"
	@echo "  make re       - Full clean + run tests"
	@echo "  make help     - Show this help message"

