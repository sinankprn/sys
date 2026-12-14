import sys; sys.path.insert(0, "tools")
from evidence_writer import Paper
p = Paper(5)  # Limitations only
p.lim("Lim", 1, quote="framework uncovered here needs to be verified with a larger sample of sport clubs", loc="p.17")
p.lim("Lim", 2, quote="The club size groupings considered here are reflective of the", loc="p.17")
p.lim("FR", 1, quote="framework uncovered here needs to be verified with a larger sample of sport clubs", loc="p.17", why="Same sentence as Lim1; stated as a limitation and implies the future step.")
p.lim("FR", 2, quote="research may examine the relative strength and weakness of the", loc="p.17")
p.lim("FR", 3, quote="also examine the relative impact of each dimension and its elements on club goal", loc="p.17")
p.lim("FR", 4, quote="Multidimensional", loc="p.17", why="'Multidimensional frameworks of capacity in other types of membership associations should also be explored'.")
p.save()
