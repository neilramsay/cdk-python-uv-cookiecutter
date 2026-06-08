import subprocess
from contextlib import suppress
from pathlib import Path
import json
import configparser

# Initialise Python virtualenv
subprocess.run(["uv", "sync"])

# Modify cookiecutter.json
with Path("cookiecutter.json").open("r+") as cookie_cutter_config_file:
    cookie_cutter_config = json.load(cookie_cutter_config_file)

    # Normalise Project Name
    cookie_cutter_config["project_slug"] = '{{ cookiecutter.project_name.lower().translate("".maketrans(" -", "__")) }}'
    cookie_cutter_config["__project_class"] = '{{ cookiecutter.project_name.title().translate("".maketrans("", "", " -")) }}'

    # Replace Git User / Email from local environment
    git_file_path = (Path.home() / ".gitconfig")
    if git_file_path.exists():
        git_config = configparser.ConfigParser()
        git_config.read(git_file_path)
        
        with suppress(KeyError):
            cookie_cutter_config["git_author"] = git_config['user']['name']
            cookie_cutter_config["git_email"] = git_config['user']['email']

    # Write final file
    cookie_cutter_config_file.seek(0)
    json.dump(cookie_cutter_config, cookie_cutter_config_file)
    cookie_cutter_config_file.truncate()
