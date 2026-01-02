def check_coi(proposal, evaluator):
    if proposal.proposer == evaluator:
        return {
            "coi": True,
            "reason": "Proponente e avaliador coincidem"
        }
    return {"coi": False}
