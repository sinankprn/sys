import sys; sys.path.insert(0, "tools")
from evidence_writer import Paper
p = Paper(11)  # Limitations only
p.lim("Lim", 1, quote="There are limitations to investigating dyadic relationships without also examining network interactions among parties", loc="p.145")
p.lim("Lim", 2, quote="gaining the CSO’s perspective was a critical ﬁrst step in understanding relationships within this", loc="p.145",
      why="Stated in the limitations passage (closing paragraphs of the Discussion, pp.145–146 (no dedicated limitations section)): only the CSO's side was gathered; partners' views are the next step.")
p.lim("Lim", 3, quote="While not a focus here, several connections between relationship processes and outcomes were", loc="p.146")
p.lim("FR", 1, quote="Understanding how partners view the relationship is an essential next step", loc="p.145")
p.lim("FR", 2, quote="There are limitations to investigating dyadic relationships without also examining network interactions among parties", loc="p.145",
      why="Codebook L3: a gap the authors flag as needing attention also counts as future research ('requiring further investigation', closing paragraphs of the Discussion, pp.145–146 (no dedicated limitations section)).")
p.lim("FR", 3, quote="future research could examine the link between the particular way partnerships are managed and various", loc="p.146")
p.lim("FR", 4, quote="Future research could also promote new ways of thinking about", loc="p.146")
p.save()
