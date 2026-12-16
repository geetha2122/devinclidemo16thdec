# Coding Standards

This project follows [PEP 8](https://peps.python.org/pep-0008/), the Python style guide.

## Naming Conventions

- Use `snake_case` for module names, function names, method names, and variable names.
- Use `PascalCase` (CapWords) for class names and type variable names.
- Use `UPPER_SNAKE_CASE` for constants.
- Use a single leading underscore (for example, `_internal_helper`) for internal implementation details.
- Avoid single-letter names except for simple counters, indexes, or mathematical variables.
- Choose descriptive names that clearly communicate intent.

## Formatting

- Use 4 spaces per indentation level; do not use tabs.
- Keep lines to at most 79 characters where practical.
- Use blank lines consistently:
  - Two blank lines before top-level function and class definitions.
  - One blank line between methods inside a class.
- Surround binary operators with spaces.
- Do not use spaces immediately inside parentheses, brackets, or braces.
- Use trailing commas in multi-line collections when appropriate.
- End files with a single newline.

## Imports

- Place imports at the top of the file.
- Group imports in this order, separated by blank lines:
  1. Standard library imports
  2. Third-party imports
  3. Local application imports
- Prefer absolute imports.
- Avoid wildcard imports such as `from module import *`.

## Code Style

- Write simple, readable code rather than overly clever code.
- Keep functions small and focused on a single responsibility.
- Prefer meaningful exceptions and clear error messages.
- Avoid unnecessary comments; write self-explanatory code where possible.
- Use comments to explain why non-obvious decisions were made, not what the code does.
- Use docstrings for public modules, classes, and functions.
- Prefer f-strings for string formatting.
- Use `is` or `is not` when comparing with `None`.
- Use truthiness checks for empty collections where appropriate.

## Testing

- Use `pytest` for unit testing.
- Place tests in files named `test_*.py`.
- Name test functions `test_*`.
- Run tests with:

```bash
.venv/bin/python -m pytest -q
```
