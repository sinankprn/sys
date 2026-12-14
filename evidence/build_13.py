import sys; sys.path.insert(0, "tools")
from evidence_writer import Paper
p = Paper(13)  # Limitations only
p.lim("Lim", 1, quote="Each of the six CSOs were soccer clubs", loc="p.8", status="Remove",
      why="Not stated where the authors discuss limitations/future research (closing paragraphs of the Discussion, p.765 (no dedicated limitations section)); taken from the method section (sample).")
p.lim("Lim", 2, quote="Six CSOs from one Canadian province that", loc="p.8", status="Remove",
      why="Not stated where the authors discuss limitations/future research (closing paragraphs of the Discussion, p.765 (no dedicated limitations section)); taken from the method section (sample).")
p.lim("Lim", 3, quote="Due to space limitations, only the findings from the", loc="p.11", status="Remove",
      why="Not stated where the authors discuss limitations/future research (closing paragraphs of the Discussion, p.765 (no dedicated limitations section)); a reporting note in the method section.")
p.lim("Lim", 4, quote="as this current paper did not seek to describe", loc="p.20")
p.lim("FR", 1, quote="Future research may explore the tension between competitive advantage and", loc="p.20")
p.lim("FR", 2, quote="Further research should expand the investigation of the conditions that influence strategic", loc="p.20")
p.lim("FR", 3, quote="Future research may also involve an examination of the connection between strategy context", loc="p.20")
p.lim("FR", 4, quote="using a processual approach to examine strategy realization and outcomes in CSOs", loc="p.20")
p.lim("FR", 5, quote="development and health services literature that draws on process-related concepts", loc="p.20")
p.save()
