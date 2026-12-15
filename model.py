
def analyze_problem(problem):
    text = problem.lower()

    if any(word in text for word in ["жол", "шұңқыр", "асфальт"]):
        category = "Жол мәселесі"
        confidence = 95
        recommendation = "Жолды жөндеу және асфальт сапасын тексеру ұсынылады."

    elif any(word in text for word in ["шам", "жарық", "көше қараңғы"]):
        category = "Көше жарығы"
        confidence = 94
        recommendation = "Көше шамдарын тексеріп, жарықтандыруды қалпына келтіру қажет."

    elif any(word in text for word in ["қоқыс", "қалдық", "тазалық"]):
        category = "Қоқыс және тазалық"
        confidence = 93
        recommendation = "Қоқысты шығару және аумақты тазалау ұсынылады."

    elif any(word in text for word in ["су", "құбыр", "ағып"]):
        category = "Сумен қамтамасыз ету"
        confidence = 92
        recommendation = "Су құбырларын тексеріп, ақауды жөндеу қажет."

    else:
        category = "Басқа қалалық мәселе"
        confidence = 75
        recommendation = "Өтінішті тиісті қалалық қызметке жолдау ұсынылады."

    return {
        "category": category,
        "confidence": confidence,
        "recommendation": recommendation
    }
