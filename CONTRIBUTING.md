# Contributing to E-commerce Chatbot 🤝

Thank you for your interest in contributing to the E-commerce Chatbot project! This guide will help you get started.

## 📋 Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Setup](#development-setup)
- [Project Structure](#project-structure)
- [Coding Guidelines](#coding-guidelines)
- [Testing](#testing)
- [Submitting Changes](#submitting-changes)
- [Reporting Issues](#reporting-issues)

## 🤝 Code of Conduct

- Be respectful and inclusive
- Focus on constructive feedback
- Help others learn and grow
- Maintain a welcoming environment

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- Git
- Basic knowledge of Flask and chatbot systems
- (Optional) Arabic/Egyptian dialect knowledge

### First Time Setup

1. **Fork and Clone**
   ```bash
   git clone https://github.com/YOUR_USERNAME/Chatbot-E-commerce-Assistance-bot.git
   cd Chatbot-E-commerce-Assistance-bot
   ```

2. **Create Virtual Environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Setup Environment**
   ```bash
   cp .env.example .env
   # Edit .env with your test credentials
   ```

5. **Run Tests**
   ```bash
   python test_chatbot.py
   ```

## 🛠️ Development Setup

### Project Structure

See `PROJECT_STRUCTURE.md` for complete documentation of all files and their purposes.

### Key Files for Development

- `chatbot_engine.py` - Core bot logic
- `egyptian_nlp.py` - Egyptian dialect processing
- `app.py` - API endpoints
- `config.py` - Configuration settings

## 📝 Coding Guidelines

### Python Style

Follow PEP 8 guidelines:

```python
# Good
def process_message(user_id, message):
    """
    Process user message and return response.
    
    Args:
        user_id (str): Unique user identifier
        message (str): User's message text
    
    Returns:
        dict: Response object with type and content
    """
    # Implementation
    pass

# Use descriptive variable names
product_count = len(products)

# Use type hints where possible
def get_product(product_id: str) -> dict:
    return product_database.get(product_id)
```

### Documentation

- Add docstrings to all functions and classes
- Use clear, concise comments
- Update relevant `.md` files when adding features

### Arabic/Egyptian Dialect

When working with Arabic text:

```python
# Always use Arabic strings with proper encoding
greeting = "السلام عليكم"

# Egyptian dialect examples
egyptian_phrases = [
    "عامل إيه",  # How are you?
    "عايز",      # I want
    "بكام",      # How much?
]

# Document dialect variations
def normalize_egyptian(text):
    """Convert Egyptian dialect to standard patterns."""
    # Implementation
    pass
```

### Configuration

- Never hardcode values - use `config.py`
- Add new settings to `config.py` with clear comments
- Provide sensible defaults

```python
# In config.py
NEW_FEATURE_CONFIG = {
    'enabled': True,
    'option_1': 'default_value',  # Description of what this does
    'option_2': 100,               # Numeric limits or thresholds
}
```

## 🧪 Testing

### Running Tests

```bash
# Run all tests
python test_chatbot.py

# Run specific component tests
python test_analytics.py
python test_social_media.py
```

### Writing Tests

Add tests for new features:

```python
def test_new_feature():
    """Test description"""
    # Setup
    chatbot = ChatbotEngine()
    
    # Test
    result = chatbot.new_feature("test input")
    
    # Assertions
    assert result is not None
    assert result['status'] == 'success'
    
    print("✅ New feature test passed")
```

### Test Checklist

- [ ] Unit tests for new functions
- [ ] Integration tests if connecting components
- [ ] Test with Arabic text
- [ ] Test with Egyptian dialect
- [ ] Test error cases
- [ ] Test edge cases

## 📤 Submitting Changes

### Commit Messages

Use clear, descriptive commit messages:

```bash
# Good examples
git commit -m "Add product comparison feature"
git commit -m "Fix Egyptian dialect normalization for 'عايز' pattern"
git commit -m "Update API documentation for /recommendations endpoint"

# Bad examples
git commit -m "fix bug"
git commit -m "update"
git commit -m "changes"
```

### Pull Request Process

1. **Create a Branch**
   ```bash
   git checkout -b feature/your-feature-name
   # or
   git checkout -b fix/your-bug-fix
   ```

2. **Make Changes**
   - Write clean, documented code
   - Add tests
   - Update documentation

3. **Test Thoroughly**
   ```bash
   python test_chatbot.py
   python examples.py
   ```

4. **Commit Changes**
   ```bash
   git add .
   git commit -m "Clear description of changes"
   ```

5. **Push to Your Fork**
   ```bash
   git push origin feature/your-feature-name
   ```

6. **Open Pull Request**
   - Provide clear description
   - Reference any related issues
   - List what was changed and why

### PR Description Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Performance improvement
- [ ] Code refactoring

## Testing
- [ ] All existing tests pass
- [ ] New tests added
- [ ] Tested with Arabic/Egyptian text
- [ ] Manual testing completed

## Related Issues
Closes #123
```

## 🐛 Reporting Issues

### Bug Reports

Include:
- Clear description of the issue
- Steps to reproduce
- Expected vs actual behavior
- Python version and OS
- Error messages or logs
- Screenshots if applicable

### Feature Requests

Include:
- Description of the feature
- Use case / why it's needed
- Proposed implementation (optional)
- Examples

## 🌟 Areas Needing Contribution

### High Priority

- [ ] More Egyptian dialect patterns
- [ ] Additional FAQ categories
- [ ] Performance optimizations
- [ ] Better error handling
- [ ] More comprehensive tests

### Medium Priority

- [ ] UI/UX improvements for Gradio interface
- [ ] Additional product categories
- [ ] Analytics enhancements
- [ ] Documentation translations

### Good First Issues

- [ ] Add more example phrases to Egyptian NLP
- [ ] Improve error messages
- [ ] Add code comments
- [ ] Fix typos in documentation
- [ ] Add more test cases

## 🎓 Resources

### Learn More About

- **Flask**: https://flask.palletsprojects.com/
- **Egyptian Arabic**: See `EGYPTIAN_DIALECT_GUIDE.md`
- **API Design**: See `API_DOCUMENTATION.md`
- **NLP Basics**: Resources in chatbot_engine.py comments

### Project Documentation

- `README.md` - Project overview
- `PROJECT_STRUCTURE.md` - File organization
- `API_DOCUMENTATION.md` - API reference
- `QUICK_START.md` - Getting started guide

## 📞 Contact

- **Issues**: GitHub Issues
- **Discussions**: GitHub Discussions
- **Email**: [Project maintainer email]

## ❓ Questions?

Don't hesitate to ask questions! You can:
- Open an issue with the "question" label
- Check existing documentation
- Look at code examples in `examples.py`
- Review test files for usage patterns

## 🙏 Thank You!

Your contributions make this project better for everyone. We appreciate your time and effort!

---

Happy Coding! 🚀
