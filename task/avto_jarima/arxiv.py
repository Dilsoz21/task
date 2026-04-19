import os
from datetime import datetime

def saqlash(jarima_id, data):
    filename = f"avto_jarima/data/jarimalar/{jarima_id}.txt"
    
    with open(filename, 'w') as f:
        f.write(data)
    
    return filename
