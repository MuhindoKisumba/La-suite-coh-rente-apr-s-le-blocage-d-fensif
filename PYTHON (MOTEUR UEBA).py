import psycopg2
from datetime import datetime
import statistics

DB_CONFIG = {
    "host": "localhost",
    "database": "logistique",
    "user": "postgres",
    "password": "1234"
}

RISK_THRESHOLD = 75

def db():
    return psycopg2.connect(**DB_CONFIG)

def get_user_logs(user_id):
    conn = db()
    cur = conn.cursor()

    cur.execute("""
        SELECT action, date_action
        FROM logistique.audit_logs
        WHERE utilisateur_id = %s
        ORDER BY date_action DESC
        LIMIT 100
    """, (user_id,))

    logs = cur.fetchall()
    conn.close()
    return logs

def score_geo(logs):
    countries = []

    for action, _ in logs:
        if "PAYS:" in action:
            c = action.split("PAYS:")[1].split("|")[0].strip()
            countries.append(c)

    if len(set(countries)) > 3:
        return 30

    return 0

def score_failed_logins(logs):
    fails = sum(1 for l in logs if "LOGIN FAILED" in l[0])

    if fails >= 5:
        return 35
    elif fails >= 3:
        return 20

    return 0

def score_time_anomaly(logs):
    hours = [log[1].hour for log in logs]

    if len(hours) < 5:
        return 0

    avg = statistics.mean(hours)

    now = datetime.now().hour

    if abs(now - avg) > 8:
        return 25

    return 0

def score_critical_actions(logs):
    critical = [
        "DELETE PRODUIT",
        "DELETE USER",
        "ACCESS DENIED"
    ]

    count = sum(1 for l in logs if any(c in l[0] for c in critical))

    return min(count * 10, 30)

def compute_risk(user_id):
    logs = get_user_logs(user_id)

    risk = 0
    risk += score_geo(logs)
    risk += score_failed_logins(logs)
    risk += score_time_anomaly(logs)
    risk += score_critical_actions(logs)

    return risk

def evaluate(user_id):
    risk = compute_risk(user_id)

    if risk >= RISK_THRESHOLD:
        return {
            "risk": risk,
            "status": "HIGH"
        }

    return {
        "risk": risk,
        "status": "NORMAL"
    }

if __name__ == "__main__":
    print(evaluate(1))