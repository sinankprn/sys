import sys; sys.path.insert(0, "tools")
from evidence_writer import Paper
p = Paper(12)  # Limitations only
p.lim("Lim", 1, quote="It is not suggested that the findings", loc="p.8", why="Stated in the methods (case study design), not a limitations section.")
p.lim("Lim", 2, quote="require consciousness, reflection, and integrity of the researcher", loc="p.10")
p.lim("Lim", 3, quote="researchers needed to take great care to analyze the", loc="p.10")
p.lim("Lim", 4, quote="The researchers were both Canadian-born, White, female academics who", loc="p.10", basis="Inferred", why="Positionality statement rather than a stated limitation; included as the authors acknowledge it shapes their assumptions.")
p.lim("FR", 1, quote="a broader", loc="p.23", why="'a broader investigation would help to identify the nature and impact of organizational capacity in the population of CSOs'.")
p.lim("FR", 2, quote="merely descriptive lists of capacity characteristics (Eisinger, 2002)", loc="p.23")
p.lim("FR", 3, quote="capacity through various research methods (Wing, 2004)", loc="p.23")
p.lim("FR", 4, quote="can continue to explore the relationship between various dimensions of", loc="p.23")
p.lim("FR", 5, quote="framework and its use in future research on organizational capacity in other", loc="p.22")
p.save()
