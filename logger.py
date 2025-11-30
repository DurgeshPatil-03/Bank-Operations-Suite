from datetime import datetime as dt

def log(msg):
    with open(r"D:\Education\My GitHub\My Projects\Log File.txt", "at") as fh:
        fh.write(f"\n[{dt.now()}] | {msg}")