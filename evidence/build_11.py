import sys; sys.path.insert(0, "tools")
from evidence_writer import Paper
p = Paper(11)  # Limitations only
p.lim("Lim", 1, quote="There are limitations to investigating dyadic relationships without also examining network interactions among parties", loc="p.145")
p.lim("Lim", 2, quote="Understanding how partners view the relationship is an essential next step", loc="p.145", basis="Inferred", why="Only the CSO's perspective was gathered ('gaining the CSO's perspective was a critical first step').")
p.lim("Lim", 3, quote="While the direct connection between speciﬁc attributes of relationship processes and outcomes of relationships was not a speciﬁc focus", loc="p.145")
p.lim("FR", 1, quote="Understanding how partners view the relationship is an essential next step", loc="p.145")
p.lim("FR", 2, quote="There are limitations to investigating dyadic relationships without also examining network interactions among parties", loc="p.145", basis="Inferred", why="Implied by the limitation; not stated separately as a future direction.")
p.lim("FR", 3, quote="future research could examine the link between the particular way partnerships are managed and various", loc="p.146")
p.lim("FR", 4, quote="Future research could also promote new ways of thinking about", loc="p.146")
p.save()
