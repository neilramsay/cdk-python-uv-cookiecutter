import subprocess

# UV sync
subprocess.run(["uv", "sync"])

# Git Init
subprocess.run(["git", "init"])

# Git Initial Commit
subprocess.run(["git", "add", "-A"])
subprocess.run(["git", "commit", "-m", "'Initial Commit after CookieCutter'"])
