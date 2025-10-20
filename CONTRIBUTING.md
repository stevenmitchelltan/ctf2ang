# Contributing to ctf2ang

Thank you for your interest in contributing to ctf2ang! This document 
provides guidelines for contributing to the project.

## Code Style

- Follow PEP 8 guidelines
- **Maximum line length: 88 characters** (project standard)
- Use type hints for function arguments and return values
- Write docstrings for all public functions and classes
- Use meaningful variable names

## Development Setup

1. Fork the repository
2. Clone your fork:
   ```bash
   git clone https://github.com/stevenmitchelltan/ctf2ang.git
   cd ctf2ang
   ```

3. Install in development mode:
   ```bash
   pip install -e ".[dev]"
   ```

4. Create a feature branch:
   ```bash
   git checkout -b feature/your-feature-name
   ```

## Testing

Run the test suite before submitting changes:

```bash
python tests/test_converter.py
```

For pytest (if installed):
```bash
pytest tests/
```

Ensure all tests pass before creating a pull request.

## Adding New Features

### Adding Support for New Space Groups

Edit `src/ctf2ang/converter.py`:

```python
SPACE_GROUP_TO_SYMMETRY = {
    225: 43,  # Fe-FCC (Fm-3m) -> m-3m (cubic)
    229: 43,  # Fe-BCC (Im-3m) -> m-3m (cubic)
    # Add your space group here
    YOUR_SPACE_GROUP: SYMMETRY_ID,
}
```

### Adding New Functionality

1. Implement the feature in the appropriate module
2. Add tests to `tests/test_converter.py`
3. Update documentation in `README.md`
4. Add entry to `CHANGELOG.md`

## Submitting Changes

1. Ensure your code follows the style guidelines
2. Run all tests
3. Update documentation as needed
4. Commit your changes with a clear message:
   ```bash
   git commit -m "Add feature: brief description"
   ```

5. Push to your fork:
   ```bash
   git push origin feature/your-feature-name
   ```

6. Create a Pull Request at https://github.com/stevenmitchelltan/ctf2ang/pulls

## Pull Request Guidelines

- Provide a clear description of the changes
- Reference any related issues
- Ensure all tests pass
- Keep changes focused (one feature per PR)
- Update documentation if needed

## Reporting Issues

When reporting issues, include:
- Operating system and Python version
- Steps to reproduce the problem
- Expected vs. actual behavior
- Sample CTF file (if possible)
- Error messages or stack traces

## Questions?

Feel free to:
- Open an issue for discussion
- Ask questions in pull requests
- Suggest improvements

## Code of Conduct

- Be respectful and professional
- Focus on constructive feedback
- Help create a welcoming environment

## License

By contributing, you agree that your contributions will be licensed 
under the MIT License.

