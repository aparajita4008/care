from datetime import datetime

report_log = []

def log(issue, findings):
    report_log.append({
        "issue": issue,
        "findings": findings,
        "time": datetime.now().strftime("%H:%M:%S"),
    })

def get_report():
    return report_log
