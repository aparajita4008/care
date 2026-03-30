from utils.alerts import alert_beep
from report.report import log

def handle_bp():
    sys = int(input("Systolic: "))
    dia = int(input("Diastolic: "))

    findings = [f"{sys}/{dia}"]

    if sys < 90:
        msg = "Low BP"
        alert_beep()
    elif sys > 140:
        msg = "High BP"
        alert_beep()
    else:
        msg = "Normal"

    print(msg)
    findings.append(msg)
    log("BP", findings)