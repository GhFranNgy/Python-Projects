import os
import sys

runs_data = os.path.join(os.path.dirname(__file__), 'runs.txt')
summary_path = os.path.join(os.path.dirname(__file__), 'summary.txt')

dates, distances, times = [], [], []

def load_file():
    with open(runs_data, "r") as file:
        data = file.readlines()
        linecount = 0
        for line in data:
            linecount += 1
            line = line.strip()
            parts = line.split(",")

            if not line or len(parts) != 3:
                continue

            date, distance, time = parts
            try:
                distance = float(distance)
                time = float(time)
            except ValueError:
                print(f"distance or time not valid in line {linecount}")
                continue

            dates.append(date)
            distances.append(distance)
            times.append(time)

def processing():
    total_runs = len(dates)
    total_distace = round(sum(distances), 2)
    average_distance = round(total_distace / len(distances), 2)

    paces = []
    for i in range(len(dates)):
        paces.append(round(times[i]/distances[i], 2))

    fastest_pace = min(paces)

    for i in range (len(paces)):
        if paces[i] == fastest_pace:
            fastest_pace_idx = i
    fastest_pace_date = dates[fastest_pace_idx]

    report = [f"Total runs logged: {total_runs}\n",
              f"Total distance: {total_distace}\n",
              f"Average distance: {average_distance}\n",
              f"Fastest run: {fastest_pace_date} | {fastest_pace}\n",
              "Every run over 4,2km:\n"]
    
    for i in range(len(distances)):
        if distances[i] >= 4.2:
            report.append(f"\t{dates[i]}\n")

    return report

def write_report(report):
    for line in report:
        print(line, end="")

    with open (summary_path, "w") as file:
        file.writelines(report)

def append_run(date, distance, time):
    with open(runs_data, "a") as file:
        file.write(f"\n{date},{distance},{time}")

load_file()
write_report(processing())
while True:
    new_run = input("Add run? y/n\n").strip().lower()
    if new_run == "y":
        try:
            date = input("Date in YYYY-MM-DD: ")
            distance = float(input("Distance in km: "))
            time = float(input("Time in min: "))
        except ValueError:
            print("invalid input retry")
            continue
        append_run(date, distance, time)
        continue
    elif new_run == "n":
        print("Closing...")
        break
    else:
        print("invalid input retry")