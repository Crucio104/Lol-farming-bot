# Contribution Guidelines

## How to Contribute

We welcome contributions from the community. Here's how you can help:

### Reporting Issues

If you find a bug or have a suggestion:

1. Check if the issue already exists
2. Provide a clear description
3. Include steps to reproduce (for bugs)
4. Mention your system specs and Python version

### Submitting Improvements

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/improvement`)
3. Commit your changes (`git commit -am 'Add improvement'`)
4. Push to the branch (`git push origin feature/improvement`)
5. Submit a Pull Request

### Code Standards

- Follow PEP 8 style guide
- Add type hints for all functions
- Include docstrings for complex logic
- Test changes before submitting PR
- Update README.md if adding features

## Development Setup

```bash
git clone https://github.com/Crucio104/lol-bot.git
cd lol-bot
python -m venv venv
source venv/Scripts/activate
pip install -r requirements.txt
```

## Testing

Run your changes thoroughly before submitting:

- Test with different screen resolutions
- Verify model detection accuracy
- Check bot responsiveness
- Validate error handling

Thank you for contributing!
