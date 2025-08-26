#!/usr/bin/env python3
"""
Version management script for the ChatGPT chatbot.
Handles versioning, release management, and changelog generation.
"""

import os
import re
import sys
from datetime import datetime

class VersionManager:
    """Manages versioning for the ChatGPT chatbot application."""
    
    def __init__(self):
        self.version_file = "VERSION"
        self.changelog_file = "CHANGELOG.md"
        self.current_version = self.get_current_version()
    
    def get_current_version(self):
        """Get the current version from VERSION file."""
        try:
            with open(self.version_file, 'r') as f:
                return f.read().strip()
        except FileNotFoundError:
            return "0.1.0"
    
    def update_version(self, new_version):
        """Update the version in VERSION file."""
        with open(self.version_file, 'w') as f:
            f.write(new_version)
        self.current_version = new_version
        print(f"✅ Version updated to {new_version}")
    
    def bump_version(self, bump_type="patch"):
        """Bump version according to semantic versioning."""
        major, minor, patch = map(int, self.current_version.split('.'))
        
        if bump_type == "major":
            major += 1
            minor = 0
            patch = 0
        elif bump_type == "minor":
            minor += 1
            patch = 0
        elif bump_type == "patch":
            patch += 1
        else:
            raise ValueError("bump_type must be 'major', 'minor', or 'patch'")
        
        new_version = f"{major}.{minor}.{patch}"
        self.update_version(new_version)
        return new_version
    
    def create_changelog_entry(self, version, changes):
        """Create a changelog entry for a new version."""
        date = datetime.now().strftime("%Y-%m-%d")
        
        entry = f"""
## [{version}] - {date}

### Added
{changes.get('added', '- No new features')}

### Changed
{changes.get('changed', '- No changes')}

### Fixed
{changes.get('fixed', '- No fixes')}

### Removed
{changes.get('removed', '- Nothing removed')}

---
"""
        
        # Read existing changelog
        try:
            with open(self.changelog_file, 'r') as f:
                content = f.read()
        except FileNotFoundError:
            content = "# Changelog\n\nAll notable changes to this project will be documented in this file.\n\n"
        
        # Insert new entry after the header
        lines = content.split('\n')
        insert_index = 0
        for i, line in enumerate(lines):
            if line.startswith('## ['):
                insert_index = i
                break
        
        lines.insert(insert_index, entry.strip())
        
        # Write updated changelog
        with open(self.changelog_file, 'w') as f:
            f.write('\n'.join(lines))
        
        print(f"✅ Changelog entry created for version {version}")
    
    def create_release(self, bump_type="patch", changes=None):
        """Create a new release with version bump and changelog entry."""
        if changes is None:
            changes = {
                'added': '- General improvements and bug fixes',
                'changed': '- Code optimizations',
                'fixed': '- Minor bug fixes',
                'removed': '- No features removed'
            }
        
        new_version = self.bump_version(bump_type)
        self.create_changelog_entry(new_version, changes)
        
        print(f"🎉 Release {new_version} created successfully!")
        return new_version
    
    def show_status(self):
        """Show current version and git status."""
        print(f"Current version: {self.current_version}")
        
        # Check git status
        try:
            import subprocess
            result = subprocess.run(['git', 'status', '--porcelain'], 
                                  capture_output=True, text=True)
            if result.stdout.strip():
                print("\nModified files:")
                for line in result.stdout.strip().split('\n'):
                    if line:
                        print(f"  {line}")
            else:
                print("\n✅ Working directory is clean")
        except Exception as e:
            print(f"\n⚠️  Could not check git status: {e}")

def main():
    """Main function for version management."""
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python version.py status                    - Show current version and status")
        print("  python version.py bump [major|minor|patch]  - Bump version")
        print("  python version.py release [type]            - Create release with changelog")
        print("  python version.py set <version>             - Set specific version")
        return
    
    vm = VersionManager()
    command = sys.argv[1]
    
    if command == "status":
        vm.show_status()
    
    elif command == "bump":
        bump_type = sys.argv[2] if len(sys.argv) > 2 else "patch"
        vm.bump_version(bump_type)
    
    elif command == "release":
        bump_type = sys.argv[2] if len(sys.argv) > 2 else "patch"
        vm.create_release(bump_type)
    
    elif command == "set":
        if len(sys.argv) < 3:
            print("❌ Please provide a version number")
            return
        version = sys.argv[2]
        if not re.match(r'^\d+\.\d+\.\d+$', version):
            print("❌ Invalid version format. Use semantic versioning (e.g., 1.0.0)")
            return
        vm.update_version(version)
    
    else:
        print(f"❌ Unknown command: {command}")

if __name__ == "__main__":
    main()
