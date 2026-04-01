from utils.helper import get_max_pulse
from utils.aleart import alert_beep
from utils.report import log

def handle_seizure(age):
    try:
        pulse = int(input("Enter pulse: "))
    except:
        print("Invalid input")
        return

    max_pulse = get_max_pulse(age)
    findings = [f"Pulse: {pulse}"]

    if pulse > max_pulse:
        msg = "High pulse"
        alert_beep()
    else:
        msg = "Normal"

    print(msg)
    findings.append(msg)
    log("Seizure", findings)