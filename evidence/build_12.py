import sys; sys.path.insert(0, "tools")
from evidence_writer import Paper
p = Paper(12)  # Limitations only
p.lim("Lim", 1, quote="The present study represents an initial examination of multidimensional capacity in the context of one community sport organization", loc="p.478",
      sug="Initial examination of a single community sport organisation; findings are case-specific", why="Stated in Conclusions and Future Research, pp.477–479. The workbook wording on transferability comes from the method section (p.8).")
p.lim("Lim", 2, quote="require consciousness, reflection, and integrity of the researcher", loc="p.10", status="Remove",
      why="Not stated where the authors discuss limitations/future research (Conclusions and Future Research, pp.477–479); taken from the method section (active-member researcher role).")
p.lim("Lim", 3, quote="researchers needed to take great care to analyze the", loc="p.10", status="Remove",
      why="Not stated where the authors discuss limitations/future research (Conclusions and Future Research, pp.477–479); taken from the method section (data analysis).")
p.lim("Lim", 4, quote="The researchers were both Canadian-born, White, female academics who", loc="p.10", status="Remove",
      why="Not stated where the authors discuss limitations/future research (Conclusions and Future Research, pp.477–479); taken from the positionality statement in the method section.")
p.lim("FR", 1, quote="a broader investigation would help to identify the nature and impact of organizational", loc="p.479")
p.lim("FR", 2, quote="merely descriptive lists of capacity characteristics (Eisinger, 2002)", loc="p.479")
p.lim("FR", 3, quote="capacity through various research methods (Wing, 2004)", loc="p.479")
p.lim("FR", 4, quote="can continue to explore the relationship between various dimensions of", loc="p.479")
p.lim("FR", 5, quote="framework and its use in future research on organizational capacity in other", loc="p.478")
p.save()
