import subprocess
import json
from unittest import result
destination = input("Wpisz docelowego hosta: ").strip()
command = ["out/build/x64-debug/CMakeTarget.exe"]
if destination:
    command.append(destination)

    try:
        stdout = subprocess.PIPE
        text = True

        processes = subprocess.Popen(
            command,
            stdout=stdout,
            text=text
        )
        results = []
        total = 0
        successful = 0
        for line in processes.stdout:
            data = json.loads(line)
            results.append(data)
            total +=1
            if data["ok"]:
                successful +=1
        print("Wszystkich pomiarów:", total)
        print("Udanych pomiarów:", successful)

    except FileNotFoundError:
        print("Nie znaleziono pliku Cpp")