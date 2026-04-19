import os
from datetime import datetime

def sudga_yuborish(jarima_id, davlat_raqam):
    filename = f"avto_jarima/data/sudga/DA'VO-{jarima_id}-{davlat_raqam}.txt"
    
    with open(filename, 'w') as f:
        f.write("SUDGA ARIZA\n")
        f.write(f"Jarima: {jarima_id}\n")
        f.write(f"Sana: {datetime.now()}\n")
    
    return filename
