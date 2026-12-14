import sys; sys.path.insert(0, "tools")
from evidence_writer import Paper
p = Paper(13)  # Limitations only
p.lim("Lim", 1, quote="Each of the six CSOs were soccer clubs", loc="p.8", basis="Inferred", why="No limitations section; implied by FR2 (expand to a variety of sports).")
p.lim("Lim", 2, quote="Six CSOs from one Canadian province that", loc="p.8", basis="Inferred", why="Sampling described in the methods; not stated as a limitation by the authors.")
p.lim("Lim", 3, quote="Due to space limitations, only the findings from the", loc="p.11")
p.lim("Lim", 4, quote="as this current paper did not seek to describe", loc="p.20")
p.lim("FR", 1, quote="Future research may explore the tension between competitive advantage and", loc="p.20")
p.lim("FR", 2, quote="Further research should expand the investigation of the conditions that influence strategic", loc="p.20")
p.lim("FR", 3, quote="Future research may also involve an examination of the connection between strategy context", loc="p.20")
p.lim("FR", 4, quote="using a processual approach to examine strategy realization and outcomes in CSOs", loc="p.20")
p.lim("FR", 5, quote="development and health services literature that draws on process-related concepts", loc="p.20")
p.save()
