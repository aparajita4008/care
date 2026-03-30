from utils.helpers import get_max_pulse
from utils.alerts import alert_beep
from report.report import log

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