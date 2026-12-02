import subprocess
import json
destination = input("Wpisz docelowego hosta: ").strip()
command = ["./out/build/x64-debug/network_monitor.exe"]

if destination:
    command.append(destination) 

try:
    stdout = subprocess.PIPE
    text = True

    processes = subprocess.Popen(
        command,
        stdout=stdout,
        text=text
    )#Uruchomienie cpp i przygotowanie na odczyt wyjscia

    results = []
    total = 0
    successful = 0

    for line in processes.stdout:
        data = json.loads(line)
        results.append(data) #wczytywanie pomiarow z json
        total += 1

        if data["ok"]:
            successful += 1

    print("Wszystkich pomiarów:", total)
    print("Udanych pomiarów:", successful) 

except FileNotFoundError:
    print("Nie znaleziono pliku C++") #obsluga wyjatkow