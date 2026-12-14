import sys; sys.path.insert(0, "tools")
from evidence_writer import Paper
p = Paper(26)
B = "Bibliographic"; S = "Sample & setting"; F = "Frameworks & critical elements"
p.o("O2", quote="Pamela Wicker & Christoph Breuer (2011)", loc="p.1", cat=B)
p.o("O3", quote="https://doi.org/10.1016/j.smr.2010.09.001", loc="p.1", cat=B)
p.o("O4", quote="Sport Management Review 14 (2011) 188–201", loc="p.188", cat=B, why="O4: issue year 2011 (available online October 2010).")
p.o("O5", quote="Sport Management Review 14 (2011) 188–201", loc="p.188", cat=B)
p.o("O6", quote="A large sport club survey in Germany (n = 13,068) was", loc="p.188", cat=S)
p.o("O7", quote="The sample was", loc="p.194", cat=S, basis="Inferred", why="O7: a nationwide survey of all German non-profit sport clubs (representative by size, founding year and state), so multi-sport.")
p.o("O8", quote="The sample was", loc="p.194", cat=S, basis="Inferred", why="O8: sports are not named, so 'Not specified'.")
p.o("O9", quote="This quantitative study gave empirical evidence", loc="p.199")
p.o("O10", quote="cross-sectional data of 2007, but also to longitudinal data from 2005 and 2007", loc="p.194",
    why="O10: cross-sectional 2007 data (n = 13,068) for the resource profiles and longitudinal 2005–2007 panel data (n = 1648) for the indexes, so Both.")
p.o("O11", quote="The central methodological", loc="p.194")
p.o("O12", quote="The Sport Development Report 2007/2008 was conducted by means of an online survey in Germany.", loc="p.194")
p.o("O13", quote="Altogether, n = 13,068 sport clubs participated in the survey", loc="p.194", cat=S, why="O13: 13,068 clubs (1648 in both waves).")
p.o("O14", quote="Usually the survey was completed by one or more members of the sport club’s", loc="p.194", cat=S, why="O14: one club questionnaire per club (possibly filled in by several board members), so blank.")
p.o("O15", quote="Human resources capacity was analysed using volunteers, paid staff, and other forms of", loc="p.195", cat="Human Resources Capacity")
p.o("O16", quote="In the questionnaire sport clubs were asked for the total amount of revenues and expenses", loc="p.195", cat="Financial Capacity")
p.o("O17", quote="Infrastructure resources capacity was illustrated through information about facility ownership", loc="p.195", cat="Infrastructure and Process Capacity")
p.o("O18", quote="capacity, has not been covered by this sport club survey", loc="p.190", cat="Planning and Development Capacity")
p.o("O19", quote="Network resources capacity was analysed by means of relationships with other community institutions.", loc="p.195", cat="Relationship and Network Capacity")
p.o("O20", quote="At present these sport clubs face many challenges such as", loc="p.188", cat="External", basis="Inferred",
    why="O20: environmental challenges (commercial competition, decreasing subsidies, demographic change) are described in the introduction only; no external variable is analysed, so FALSE.")
p.o("O21", quote="A reduced and modiﬁed concept of Hall et al.’s (2003) model has been used as the theoretical", loc="p.190", cat=F,
    why="O21: the framework is Hall et al. (2003) plus Resource Dependency Theory; Doherty et al.'s critical elements are not used, so No.")
p.o("O22", quote="Moreover, it was checked whether these changes were statistically signiﬁcant using paired t-tests.", loc="p.195", why="O22: no statistical model.")
p.o("O23", quote="presented using mean values", loc="p.195", why="O23: means and shares (descriptive) and paired t-tests on the 2005–2007 indexes.")
p.o("O23b", quote="Moreover, it was checked whether these changes were statistically signiﬁcant using paired t-tests.", loc="p.195")

C = "Count / amount"; R = "Ratio / percentage / share"
p.v(1, quote="The scale of the severity of the problem goes from 1 = no problem to 5 = a very", loc="p.195",
    definition="Perceived severity of resource problems (volunteers, financial situation, availability and condition of facilities), 1 (no problem) to 5 (a very big problem)",
    why="DEFINITION completed with the scale. Note: this overlaps with the three problem items V8, V12 and V16; you could remove V1 as a summary row.")
p.v(2, quote="The indexes quantify the relative", loc="p.195", measure=R,
    definition="Index of the relative change in each resource between 2005 and 2007 (2005 = 0, e.g. +12 = 12% increase), from the panel data (n = 1648) and tested with paired t-tests",
    why="DEFINITION added. MEASURE: objective scarcity is a percentage-change index, not a binary variable.")
p.v(3, quote="there was a question about the number of central volunteers on the board level and on the execution", loc="p.195", measure=C,
    why="MEASURE: a number of volunteers (mean 23.0), so Count / amount rather than 'Not stated'.")
p.v(4, quote="The sport clubs were also asked for the average working hours per", loc="p.195")
p.v(5, quote="number of members, the number of secondary volunteers could be calculated", loc="p.195", measure=C,
    why="MEASURE: the share is converted into a number of secondary volunteers (mean 73.1), so Count / amount; the share itself is only an input.")
p.v(6, quote="The sport clubs had to state whether they employed paid staff or paid", loc="p.195",
    definition="Whether the club employs paid staff or paid executives; for paid staff, field of activity (direction and administration; sports, training and supervising; technology and maintenance)",
    why="DEFINITION added.")
p.v(7, quote="Afterwards sport clubs were asked for other forms of employment in their", loc="p.195")
p.v(8, quote="(recruitment/retention of volunteers)", loc="p.195", definition="Perceived severity of the problem of recruiting/retaining volunteers, 1 (no problem) to 5 (a very big problem)", why="DEFINITION completed with the scale.")
p.v(9, quote="Financial resources capacity was illustrated by providing the average", loc="p.195")
p.v(10, quote="The same procedure is applied to the expenditure", loc="p.195")
p.v(11, quote="For this analysis the total expenses are subtracted", loc="p.195")
p.v(12, quote="ﬁnancial resources capacity (ﬁnancial situation of the club)", loc="p.195", definition="Perceived severity of the problem of the club's financial situation, 1 (no problem) to 5 (a very big problem)", why="DEFINITION completed with the scale.")
p.v(13, quote="They were asked to", loc="p.195")
p.v(14, quote="Self-owned sport facilities", loc="p.197", definition="Whether the club owns sport facilities", why="DEFINITION added.")
p.v(15, quote="In the case of the latter, sport clubs were asked to state whether they had to pay user fees", loc="p.195")
p.v(16, quote="resources capacity (availability and condition of the sport facilities)", loc="p.195", definition="Perceived severity of the problems of availability and of condition of sport facilities, 1 (no problem) to 5 (a very big problem)", why="DEFINITION completed with the scale.")

W = "Not stated where the authors discuss limitations/future research (limitations paragraph, Discussion p.198; future-research paragraph, Conclusion p.199); "
p.lim("Lim", 1, quote="The analysis of change was only over a short period of two years and therefore long-term changes could not be analysed", loc="p.198")
p.lim("Lim", 2, quote="whether there was a relationship between changes in resources and the goal achievement of the club", loc="p.198")
p.lim("Lim", 3, quote="connections between dimensions of resources can only be assumed as they could not be proven empirically", loc="p.198")
p.lim("Lim", 4, quote="the data gave no information about the reasons for the measured changes in resources, whether the changes were detrimental for the club", loc="p.198")
p.lim("Lim", 5, quote="As already noted network resources were a proxy for all types of required resources", loc="p.199", status="Remove",
      why=W + "taken from a discussion remark on network resources that is not presented as a limitation (the proxy point is only implied by FR2).")
p.lim("Lim", 6, quote="analysis of organisational capacity runs hand in hand with some limitations. The ﬁfth dimension, planning and development", loc="p.190", status="Remove",
      why="Not stated where the authors discuss limitations/future research (Discussion p.198, Conclusion p.199); taken from the theoretical framework (p.190), where the authors call it a limitation of the capacity framework.")
p.lim("FR", 1, quote="Future research might provide sport clubs with insights into the connections between resources and the relative", loc="p.199")
p.lim("FR", 2, quote="Moreover, network resources have to be speciﬁed and should not be measured with proxy variables", loc="p.199")
p.lim("FR", 3, quote="a combination of quantitative and qualitative research designs could be fruitful as reasons for developments can be better identiﬁed", loc="p.199")
p.lim("FR", 4, quote="future research should focus on longitudinal samples because they are highly important for measuring scarcity", loc="p.199")
p.lim_new("FR", "Analyse the relative severity of problems with sport facilities compared with other club problems",
          quote="however, more research is needed to analyse the relative severity of problems related to sport facilities compared to", loc="p.199",
          why="Explicit call for research in the Discussion.")
p.lim_new("FR", "Confirm whether clubs should increase revenues from external sources such as government funds",
          quote="external resources (Lasby & Sperling, 2007). More research is needed to conﬁrm this suggestion.", loc="p.198",
          why="Explicit call for research in the Discussion; 'this suggestion' follows the recommendation that organisations increase revenues from government funds.")
p.lim_new("FR", "More research on network resources",
          quote="However, more research is needed in the ﬁeld of network resources.", loc="p.199",
          why="Explicit call for research in the Discussion (broader than FR2, which is about measuring network resources).")
p.save()
