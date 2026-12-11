line = "Restart required to update: honest version — I changed nothing you wanted, moved your buttons, and will ask again tomorrow."
print(line, end="")
import os; os.makedirs('/output', exist_ok=True); open('/output/entry.txt','w').write(line)
