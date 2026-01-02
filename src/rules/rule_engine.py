class RuleEngine:

    def evaluate(self, proposal):
        score = 0
        justification = []

        if proposal.trl <= 4:
            score += 2
            justification.append("Baixo TRL favorece LAB")

        if proposal.regulatory:
            score += 3
            justification.append("Projeto regulado favorece Tec")

        if proposal.investment > 1000000:
            justification.append("Alto investimento sugere Partner")

        return {
            "recommended_track": "Tec" if score >= 3 else "LAB",
            "justification": justification,
            "score": score
        }
