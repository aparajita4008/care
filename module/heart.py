from utils.aleart import alert_beep
from utils.report import log

def handle_heart_attack():
    pulse = int(input("Enter pulse: "))
    pain = input("Chest pain? ").lower()

    findings = [f"Pulse: {pulse}, Pain: {pain}"]

    if pulse > 120 and pain == "yes":
        msg = "HIGH risk"
        alert_beep()
    else:
        msg = "Low risk"

    print(msg)
    findings.append(msg)
    log("Heart", findings)