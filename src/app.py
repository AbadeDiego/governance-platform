from models.proposal import Proposal
from rules.rule_engine import RuleEngine
from compliance.coi_checker import check_coi
from audit.audit_logger import log_event

proposal = Proposal(
    id="P001",
    title="Projeto Inovação ANEEL",
    trl=3,
    investment=500000,
    regulatory=True,
    proposer="empresa_x"
)

engine = RuleEngine()
decision = engine.evaluate(proposal)

coi = check_coi(proposal, evaluator="empresa_y")

log_event("DECISION", decision)
log_event("COI_CHECK", coi)

print(decision)
print(coi)
