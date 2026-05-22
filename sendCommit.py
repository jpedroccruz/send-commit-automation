from datetime import datetime
from os import system, chdir, getenv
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
  system(f'git add .')
  system(f'git pull && git commit -m "{timeStamp}" && git push')
  print('\033[32mChanges commited.\033[0m')
except Exception as error:
  print(error)
  sys.exit(1)

input("Press Enter to continue...")