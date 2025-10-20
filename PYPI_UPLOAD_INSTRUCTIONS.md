# Instructions for uploading to PyPI

## Prerequisites
1. Create an account on PyPI: https://pypi.org/account/register/
2. Create an account on TestPyPI: https://test.pypi.org/account/register/
3. Install required tools:
   ```bash
   pip install build twine
   ```

## Build the package
```bash
# Clean previous builds
rm -rf dist/ build/ *.egg-info/

# Build the package
python -m build
```

## Upload to TestPyPI first (recommended)
```bash
# Upload to TestPyPI for testing
python -m twine upload --repository testpypi dist/*
```

## Install from TestPyPI to test
```bash
pip install --index-url https://test.pypi.org/simple/ xkfuzzy
```

## Upload to PyPI (production)
```bash
# Upload to PyPI
python -m twine upload dist/*
```

## Alternative: Using setup.py (legacy method)
```bash
# Build source distribution
python setup.py sdist

# Build wheel
python setup.py bdist_wheel

# Upload to PyPI
python -m twine upload dist/*
```

## Notes
- Make sure to update version number in both setup.py and pyproject.toml before uploading
- TestPyPI is a separate instance of PyPI for testing packages
- You can upload the same version multiple times to TestPyPI, but not to PyPI
- Use API tokens for authentication instead of passwords for better security
