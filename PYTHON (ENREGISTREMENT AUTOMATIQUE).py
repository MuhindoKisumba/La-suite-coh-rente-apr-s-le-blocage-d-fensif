def save_score(user_id):

    result = evaluate(user_id)

    conn = db()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO logistique.ueba_scores
        (utilisateur_id, risk_score, status)
        VALUES (%s,%s,%s)
    """, (
        user_id,
        result["risk"],
        result["status"]
    ))

    conn.commit()
    conn.close()