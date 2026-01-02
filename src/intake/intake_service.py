from models.proposal import Proposal

def create_proposal(data: dict) -> Proposal:
    """
    Cria uma proposta estruturada a partir de dados brutos simulados.
    Valida campos mínimos obrigatórios.
    """

    required_fields = ["id", "title", "trl", "investment", "regulatory", "proposer"]

    for field in required_fields:
        if field not in data:
            raise ValueError(f"Campo obrigatório ausente: {field}")

    proposal = Proposal(
        id=data["id"],
        title=data["title"],
        trl=int(data["trl"]),
        investment=float(data["investment"]),
        regulatory=bool(data["regulatory"]),
        proposer=data["proposer"]
    )

    return proposal
