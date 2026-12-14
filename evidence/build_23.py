import sys; sys.path.insert(0, "tools")
from evidence_writer import Paper
p = Paper(23)
B = "Bibliographic"; S = "Sample & setting"; F = "Frameworks & critical elements"
p.o("O2", quote="Philipp Swierzy, Pamela Wicker & Christoph Breuer (2018)", loc="p.1", cat=B, why="O2: three authors; '2018a' separates it from the IJSF paper (2018b).")
p.o("O3", quote="https://doi.org/10.1016/j.smr.2017.08.001", loc="p.1", cat=B)
p.o("O4", quote="Sport Management Review 21 (2018) 307–320", loc="p.307", cat=B, why="O4: issue year 2018 (online 31 Aug 2017).")
p.o("O5", quote="Sport Management Review 21 (2018) 307–320", loc="p.307", cat=B)
p.o("O6", quote="The research context for this study is Germany", loc="p.308", cat=S)
p.o("O7", quote="the majority of clubs has a multi-department structure", loc="p.314", cat=S, why="O7: 70% (adult sample) and 60% (parent sample) of clubs offer more than one sport.")
p.o("O8", quote="is home to 5260 sports clubs offering football and/or track and", loc="p.311", cat=S)
p.o("O9", quote="The results of multi-level", loc="p.307")
p.o("O10", quote="The survey period was from March 15, 2016 to April 29, 2016", loc="p.311", why="O10: one survey round of clubs and members, so cross-sectional.")
p.o("O11", quote="the clubs were asked to forward another online survey", loc="p.311")
p.o("O12", quote="we invited 3569 clubs to the online survey, which we created via the online software SoSci Survey", loc="p.311")
p.o("O13", quote="ﬁeld clubs (n = 296) and their members (n = 1222)", loc="p.307", cat=S, basis="Inferred",
    why="O13: the abstract gives n = 296 clubs (229 clubs in the adult-member sample and 166 in the parent sample, with overlap).")
p.o("O14", quote="Altogether, 637 adult members belonging to 229 clubs as well as 585 parents of underage members", loc="p.311", cat=S, sug="1222", status="Suggest change",
    why="O14: the codebook counts individual survey respondents such as members. 637 adult members + 585 parents = 1222 (the abstract's n = 1222).")
p.o("O15", quote="human resources capacity was measured by the", loc="p.312", cat="Human Resources Capacity")
p.o("O16", quote="As measures of a club’s ﬁnancial capacity", loc="p.313", cat="Financial Capacity")
p.o("O17", quote="Regarding the infrastructure and process capacity, a dummy variable", loc="p.313", cat="Infrastructure and Process Capacity")
p.o("O18", quote="With the intention to reﬂect the planning and development capacity", loc="p.313", cat="Planning and Development Capacity")
p.o("O19", quote="Relationship and network capacity was represented by the number of co-operations", loc="p.313", cat="Relationship and Network Capacity")
p.o("O20", quote="Future research should add more levels to the presented two-level", loc="p.318", cat="External", basis="Inferred",
    why="O20: no external or environmental factors are measured; community- and state-level factors are only suggested for future research. FALSE.")
p.o("O21", quote="The dimension includes volunteers and paid staff", loc="p.309", cat=F, basis="Inferred",
    why="O21: Doherty et al. (2014) is cited to describe dimensions and justify variables, not to code or measure data with the critical elements. No (as paper 3).")
p.o("O22", quote="multi-level mixed effects probit", loc="p.313", sug="Multilevel / mixed-effects; Probit regression", status="Decision needed",
    why="O22 (judgement): six of the eight models are multilevel mixed-effects probit models (binary outcomes) and two are multilevel linear. 'Multilevel / mixed-effects' alone covers the structure; adding 'Probit regression' records the link function. Accept = add Probit; Keep = Multilevel only.")
p.o("O23", quote="wave analyses were executed to investigate statistical differences", loc="p.311",
    why="O23: the ANOVAs are wave analyses for nonresponse bias (a diagnostic), not analyses for the research question, so blank.")

p.v(1, quote="Member/parent of underage member volunteers (incl. formal and informal) in club (1 = yes)", loc="p.312")
p.v(2, quote="indicated by holding an ofﬁcial position at the club", loc="p.312")
p.v(3, quote="characterized by sporadic engagement without holding an ofﬁcial position", loc="p.312")
p.v(4, quote="Number of hours the member/parent of underage member engages as volunteer per month", loc="p.312")
p.v(5, quote="CLUBSIZE", loc="p.312")
p.v(6, quote="Number of paid staff", loc="p.312")
p.v(7, quote="Share of members who volunteer", loc="p.312")
p.v(8, quote="The revenues were equal to or higher than the expenses in 2015 (1 = yes)", loc="p.312")
p.v(9, quote="Financial situation (1 = no problem; 5 = very big problem)", loc="p.312", definition="Club representative's assessment of the severity of financial problems (subjective)",
    why="DEFINITION added from the variables section ('a measure for the subjective seriousness of the problem').")
p.v(10, quote="Number of co-operations with other organizations", loc="p.312", measure="Count / amount", why="MEASURE: a count of partner organisations (metric), not a ratio.")
p.v(11, quote="More than one sport is offered (1 = yes)", loc="p.312")
p.v(12, quote="The club is a sports for all club (1 = strongly disagree; 5 = strongly agree)", loc="p.312", why="Culture → Infrastructure and Process; the authors place culture in infrastructure and process capacity.")
p.v(13, quote="The club strongly engages in youth work (1 = strongly disagree; 5 = strongly agree)", loc="p.312")
p.v(14, quote="The club should stay the way it is (1 = strongly disagree; 5 = strongly agree)", loc="p.312")
p.v(15, quote="Number of social events held in 2015", loc="p.312")
p.v(16, quote="Availability of sporting facilities (1 = no problem; 5 = very big problem)", loc="p.312", definition="Perceived severity of problems regarding the availability of sporting facilities used by the club",
    why="DEFINITION added from the variables section.")
p.v(17, quote="Condition of sporting facilities (1 = no problem; 5 = very big problem)", loc="p.312", definition="Perceived severity of problems regarding the condition of sporting facilities used by the club",
    why="DEFINITION added from the variables section.")
p.v(18, quote="The club has a strategic policy (1 = strongly disagree; 5 = strongly agree)", loc="p.312")
p.v(19, quote="we included several individual-level", loc="p.313",
    name="Age, age squared, gender, net household income, weekly work/school hours, education, family members in club, own children in club, friends in club, social events attended, years of membership, utilisation of facilities/offers, sport performed, competition participation",
    status="Suggest change",
    why="NAME: the current text is cut off ('own childre') and misses six controls from Table 1 (CHILD, FRIENDS, EVENTS, MEMBYEARS, UTILIZATION, SPORT, COMPETITION). Full list from Table 1.")

p.lim("Lim", 1, quote="First, nonresponse bias could be an issue", loc="p.318")
p.lim("Lim", 2, quote="the individual-level response rate could not be calculated because of the sampling procedure", loc="p.318")
p.lim("Lim", 3, quote="since the focus was on football and track and ﬁeld clubs and their members", loc="p.318")
p.lim("FR", 1, quote="Future research should add more levels to the presented two-level", loc="p.318")
p.lim("FR", 2, quote="to other sports clubs would allow identifying potential differences", loc="p.318")
p.lim("FR", 3, quote="Another avenue for future studies is to examine whether and how organizational capacity affects volunteers in different roles", loc="p.318")
p.lim_new("Lim", "Volunteers were probably over-represented among respondents because they are more engaged and interested in the topic, which may explain the high share of volunteers in the sample",
          quote="The relatively high share of volunteers in both subsamples might be explained", loc="p.314", basis="Inferred",
          why="Stated in the descriptive results (85% of respondents volunteer), not the limitations paragraph; a self-selection issue. 'Don't add' if you only take points from the limitations section.")
p.save()
