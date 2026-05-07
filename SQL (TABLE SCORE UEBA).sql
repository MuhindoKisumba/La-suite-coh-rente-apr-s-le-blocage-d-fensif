CREATE TABLE logistique.ueba_scores (
    id SERIAL PRIMARY KEY,
    utilisateur_id INT,
    risk_score INT,
    status VARCHAR(20),
    analysed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);