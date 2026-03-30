from utils.alerts import alert_beep
from report.report import log

def handle_diabetes():
    try:
        sugar = int(input("Enter blood sugar level: "))
    except:
        print("Invalid input")
        return

    findings = [f"Sugar: {sugar}"]

    if sugar < 70:
        msg = "LOW sugar"
        alert_beep()
    elif sugar <= 140:
        msg = "Normal"
    else:
        msg = "HIGH sugar"
        alert_beep()

    print(msg)
    findings.append(msg)
    log("Diabetes", findings)