import sys; sys.path.insert(0, "tools")
from evidence_writer import Paper
p = Paper(20)  # Limitations only
# No dedicated limitations / future research section. Only the discussion (pp.13-15) states
# directions for future work; no limitation is named there.
N = "Not stated where the authors discuss limitations/future research (no dedicated section; discussion pp.13-15 names none); taken from the method section (p.7)."
p.lim("Lim", 1, quote="The organization produced few documents or records, which limited the contribution of", loc="p.7", status="Remove",
      why=N + " The author does say the lack of documents limited the analysis, but in the method, not where limitations are discussed: keep the row if you count this.")
p.lim("Lim", 2, quote="I was not able to hold a similar formal introduction with parents", loc="p.7", status="Remove", why=N)
p.lim("Lim", 3, quote="Key phrases and comments were copied", loc="p.7", status="Remove", why=N + " Describes the procedure; not called a limitation.")
p.lim("Lim", 4, quote="the value of case studies is found in their ability to illustrate", loc="p.7", status="Remove", why=N + " Methodological justification, not a stated limitation.")
p.lim("FR", 1, quote="The findings of this study draw attention toward examining the role of human capital within leisure organizations", loc="p.14",
      why="Discussion p.14: explicit direction for research.")
p.lim("FR", 2, quote="forms of capital interact such that they can convert into or mobilize other forms of capital", loc="p.14", status="Remove",
      why="Not stated as a direction for future research: discussion p.14 notes how forms of capital interact; the research direction was inferred.")
p.lim("FR", 3, quote="Explanations for this shortage have varied.", loc="p.14", status="Remove",
      why="Not stated as a direction for future research: discussion p.14 reviews possible causes (time squeeze, fragmented free time); the research direction was inferred.")
p.lim("FR", 4, quote="leisure researchers and practitioners also need to direct attention toward ensuring space for all members of the community", loc="p.15",
      why="Discussion p.15: explicit direction; the preceding paragraphs say the broader implications of professionalisation 'must be considered'.")
p.save()
