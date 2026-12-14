import sys; sys.path.insert(0, "tools")
from evidence_writer import Paper
p = Paper(20)  # Limitations only
p.lim("Lim", 1, quote="The organization produced few documents or records, which limited the contribution of", loc="p.7")
p.lim("Lim", 2, quote="I was not able to hold a similar formal introduction with parents", loc="p.7")
p.lim("Lim", 3, quote="Key phrases and comments were copied", loc="p.7", basis="Inferred", why="Described in the methods; not called a limitation by the author.")
p.lim("Lim", 4, quote="the value of case studies is found in their ability to illustrate", loc="p.7", basis="Inferred")
p.lim("FR", 1, quote="draw attention toward examining the role of human capital", loc="p.14")
p.lim("FR", 2, quote="forms of capital interact such that they can", loc="p.14", basis="Inferred")
p.lim("FR", 3, quote="Explanations for this shortage have varied.", loc="p.14", basis="Inferred",
      why="Discussion of possible causes (time squeeze, fragmented free time), not an explicit call for further research. Remove the row if you only keep stated directions.")
p.lim("FR", 4, quote="leisure researchers and practitioners also need to direct attention toward", loc="p.15")
p.save()
