from datetime import datetime
from os import chdir, getenv
from subprocess import run
import sys
from dotenv import load_dotenv

load_dotenv()

timeStamp = datetime.now().ctime()
obsidianPath = getenv("OBSIDIAN_FULL_PATH")

if not obsidianPath:
  print("OBSIDIAN_FULL_PATH invalid.")
  sys.exit(1)

try:
  chdir(obsidianPath)
  run(["git", "add", "."], check=True)
  run(["git", "commit", "-m", timeStamp], check=True)
  run(["git", "pull", "--rebase"], check=True)
  run(["git", "push"], check=True)
  print('\033[32mChanges committed.\033[0m')
except Exception as error:
  print(error)
  sys.exit(1)

input("Press Enter to continue...")