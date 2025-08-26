# Git Workflow Guide

This guide explains how to use Git versioning and the version management system for the ChatGPT Chatbot project.

## 🚀 Quick Start

### Initial Setup
```bash
# Clone the repository (if working with remote)
git clone <repository-url>
cd PythonChatbot

# Check current version
python version.py status
```

## 📋 Git Commands

### Basic Git Operations
```bash
# Check status
git status

# Add files
git add .                    # Add all files
git add <filename>           # Add specific file

# Commit changes
git commit -m "Description of changes"

# View commit history
git log --oneline

# Create and switch to new branch
git checkout -b feature/new-feature

# Switch between branches
git checkout main
git checkout <branch-name>

# Merge branch
git merge <branch-name>
```

## 🔄 Version Management

### Using the Version Manager
```bash
# Check current version and status
python version.py status

# Bump version (patch, minor, major)
python version.py bump patch    # 1.0.0 → 1.0.1
python version.py bump minor    # 1.0.1 → 1.1.0
python version.py bump major    # 1.1.0 → 2.0.0

# Set specific version
python version.py set 1.2.3

# Create release with changelog
python version.py release patch
```

### Semantic Versioning
- **Patch** (1.0.0 → 1.0.1): Bug fixes and minor improvements
- **Minor** (1.0.1 → 1.1.0): New features, backward compatible
- **Major** (1.1.0 → 2.0.0): Breaking changes, major features

## 🏷️ Release Workflow

### 1. Development
```bash
# Create feature branch
git checkout -b feature/new-feature

# Make changes and commit
git add .
git commit -m "Add new feature"

# Push to remote (if using remote repository)
git push origin feature/new-feature
```

### 2. Testing
```bash
# Test your changes
python debug_test.py
python -m streamlit run app.py
```

### 3. Merge to Main
```bash
# Switch to main branch
git checkout main

# Merge feature branch
git merge feature/new-feature

# Delete feature branch (optional)
git branch -d feature/new-feature
```

### 4. Create Release
```bash
# Bump version and create changelog
python version.py release patch

# Commit version changes
git add .
git commit -m "Release v1.0.1"

# Create git tag
git tag v1.0.1

# Push to remote (if using remote repository)
git push origin main
git push origin v1.0.1
```

## 📝 Commit Message Guidelines

### Format
```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

### Types
- **feat**: New feature
- **fix**: Bug fix
- **docs**: Documentation changes
- **style**: Code style changes (formatting, etc.)
- **refactor**: Code refactoring
- **test**: Adding or updating tests
- **chore**: Maintenance tasks

### Examples
```bash
git commit -m "feat(chatbot): add conversation export functionality"
git commit -m "fix(api): resolve OpenAI authentication error"
git commit -m "docs(readme): update installation instructions"
git commit -m "test(debug): add unit tests for chatbot responses"
```

## 🔧 Branch Strategy

### Main Branches
- **main**: Production-ready code
- **develop**: Development branch (optional)

### Feature Branches
- **feature/***: New features
- **bugfix/***: Bug fixes
- **hotfix/***: Critical fixes for production

### Example Workflow
```bash
# Start new feature
git checkout -b feature/user-preferences

# Work on feature
# ... make changes ...

# Commit changes
git add .
git commit -m "feat(preferences): add user preference settings"

# Merge to main
git checkout main
git merge feature/user-preferences

# Create release
python version.py release minor
git add .
git commit -m "Release v1.1.0"
git tag v1.1.0
```

## 🚨 Important Notes

### Sensitive Files
- `.env` file is ignored by Git (contains API keys)
- Never commit API keys or sensitive data
- Use `.env.example` for template files

### Before Committing
1. Test your changes
2. Update documentation if needed
3. Check that no sensitive data is included
4. Use descriptive commit messages

### Before Releasing
1. Ensure all tests pass
2. Update CHANGELOG.md
3. Test the application thoroughly
4. Create proper git tags

## 🛠️ Troubleshooting

### Common Issues
```bash
# Undo last commit (keep changes)
git reset --soft HEAD~1

# Undo last commit (discard changes)
git reset --hard HEAD~1

# View file changes
git diff <filename>

# View commit changes
git show <commit-hash>

# Revert to specific commit
git revert <commit-hash>
```

### Version Management Issues
```bash
# Reset version to specific number
python version.py set 1.0.0

# View version history
git log --oneline VERSION
```

## 📚 Additional Resources

- [Git Documentation](https://git-scm.com/doc)
- [Semantic Versioning](https://semver.org/)
- [Conventional Commits](https://www.conventionalcommits.org/)
- [Keep a Changelog](https://keepachangelog.com/)

---

**Happy coding and versioning! 🚀**
