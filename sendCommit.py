import datetime, os

timeStamp = datetime.datetime.now().ctime()

os.chdir('obisidian_path')
os.system(f'git add .')
os.system(f'git commit -m "{timeStamp}" && git push')
print('\033[32mCommit feito com sucesso!\033[0m')
os.system('pause')