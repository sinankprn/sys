import sys; sys.path.insert(0, "tools")
from evidence_writer import Paper
p = Paper(10)  # Limitations only
p.lim("Lim", 1, quote="Although not typical, this particular CSO is similar to 12% of", loc="p.7", basis="Inferred",
      why="No limitations section. The case's substantial capacity (three full-time staff, owned facilities, stable revenue) is described in the discussion as 'not typical'.")
p.lim("Lim", 2, quote="The findings are directly informative to other CSOs with similar contexts", loc="p.10", basis="Inferred")
p.lim("Lim", 3, quote="Our study did not delve into the determinants that work against the innovation process", loc="p.10")
p.lim("FR", 1, quote="additional research might examine determinants and processes of innovation in a broad range of CSOs", loc="p.10")
p.lim("FR", 2, quote="across a variety of innovations in CSOs", loc="p.10")
p.lim("FR", 3, quote="We recommend that future research examine and highlight those", loc="p.10")
p.save()
