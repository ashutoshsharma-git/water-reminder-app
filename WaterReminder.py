#making a water reminder app using plyer library

import subprocess
import time


def water_reminder():
    subprocess.run([
        "osascript",
        "-e",
        'display alert "Water Reminder" message "It is time to drink water! Stay hydrated."'
    ])


while True:
    water_reminder()
    time.sleep(3600) # remind every hour