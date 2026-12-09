def assess_pcos_risk(data):

    score = 0
    reasons = []

    # Irregular periods
    if data["cycle_regular"] == "No":
        score += 2
        reasons.append("Irregular menstrual cycles")

    # Frequently skipping periods
    if data["skipped_periods"] == "Yes":
        score += 2
        reasons.append("Frequently skipped periods")

    # Long menstrual cycle
    if data["cycle_length"] > 35:
        score += 1
        reasons.append("Long menstrual cycle")

    # Excess hair
    if data["excess_hair"] == "Yes":
        score += 2
        reasons.append("Excess facial/body hair")

    # Acne
    if data["acne"] == "Yes":
        score += 1
        reasons.append("Persistent/severe acne")

    # Hair thinning
    if data["hair_thinning"] == "Yes":
        score += 1
        reasons.append("Scalp hair thinning")

    # Acanthosis nigricans
    if data["acanthosis"] == "Yes":
        score += 1
        reasons.append("Darkened/thickened skin")

    # Risk classification
    if score >= 6:
        risk = "Higher pattern risk"
    elif score >= 3:
        risk = "Moderate pattern risk"
    else:
        risk = "Lower pattern risk"

    return {
        "score": score,
        "risk": risk,
        "reasons": reasons
    }


def assess_anemia(data):

    hb = data["hemoglobin"]

    # Pregnancy requires different Hb thresholds,
    # so this prototype does not classify pregnant users.
    if data["pregnant"] == "Yes":
        return {
            "status": "Clinical review required",
            "message": "Pregnancy detected. Use pregnancy-specific haemoglobin assessment."
        }

    if hb < 8.0:
        status = "Severe anaemia range"
    elif hb < 11.0:
        status = "Moderate anaemia range"
    elif hb < 12.0:
        status = "Mild anaemia range"
    else:
        status = "No anaemia by Hb threshold"

    return {
        "status": status,
        "hemoglobin": hb
    }