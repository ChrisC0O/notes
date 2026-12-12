# Python Notes

Reusable Python snippets and recipes.

## Build an .exe with PyInstaller

```powershell
pyinstaller -F .\SCRIPT.py --onefile
```

If using [alive-progress](https://pypi.org/project/alive-progress/):

```powershell
pyinstaller -F --collect-data grapheme .\SCRIPT.py --onefile
```

Use `--windowed` to hide the terminal window:

```powershell
pyinstaller --onefile --windowed your_script.py
```

## URL-encode with urllib

```python
import urllib.parse

print(urllib.parse.quote("http://www.sample.com/", safe=""))
```

## Get a Unix timestamp

```python
import time

time.time()
```

## F-string alignment & padding

```python
part_type = "Engine"
print(f"{part_type:<30}")   # Left-align with spaces
print(f"{part_type:>30}")   # Right-align with spaces
print(f"{part_type:^30}")   # Center with spaces
print(f"{part_type:.<30}")  # Left-align, padded with dots
print(f"{part_type:*^30}")  # Center, padded with asterisks
```

## Config files with configparser

INI files are simple, human-readable text files with sections and key/value pairs.
Example `config.ini`:

```ini
[settings]
last_portfolio_id = 123456
username = Chris
```

Basic read / update / save:

```python
import configparser

CONFIG_FILE = "config.ini"
config = configparser.ConfigParser()
config.read(CONFIG_FILE)  # does nothing if the file doesn't exist yet

# Ensure the section exists
if "settings" not in config:
    config["settings"] = {}

# Read values safely with defaults
last_id = config["settings"].getint("last_portfolio_id", 0)
username = config["settings"].get("username", "")
print(f"Last portfolio ID: {last_id}")
print(f"Username: {username}")

# Update or add values
config["settings"]["last_portfolio_id"] = str(last_id + 1)
config["settings"]["username"] = "ChrisUpdated"

# Save back to disk
with open(CONFIG_FILE, "w") as f:
    config.write(f)
```

### Reusable helper class

```python
import configparser
import os


class ConfigManager:
    def __init__(self, file_path="config.ini", default_section="settings"):
        self.file_path = file_path
        self.section = default_section
        self.config = configparser.ConfigParser()

        if os.path.exists(self.file_path):
            self.config.read(self.file_path)

        if self.section not in self.config:
            self.config[self.section] = {}

    def get(self, key, default=None, value_type=str):
        """Get a value from the config, with optional type conversion."""
        if key not in self.config[self.section]:
            return default
        value = self.config[self.section][key]
        try:
            if value_type == int:
                return int(value)
            elif value_type == float:
                return float(value)
            elif value_type == bool:
                return self.config[self.section].getboolean(key)
            return value  # default: str
        except ValueError:
            return default

    def set(self, key, value):
        """Set a value and save immediately."""
        self.config[self.section][key] = str(value)
        self._save()

    def _save(self):
        with open(self.file_path, "w") as f:
            self.config.write(f)


if __name__ == "__main__":
    cfg = ConfigManager()

    last_id = cfg.get("last_portfolio_id", 0, int)
    print(f"Last portfolio ID: {last_id}")

    cfg.set("last_portfolio_id", last_id + 1)
    cfg.set("username", "ChrisUpdated")

    print(f"Updated last ID: {cfg.get('last_portfolio_id', 0, int)}")
```
