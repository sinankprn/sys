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
# V19 bundled all individual-level controls in one row: split into one row per Table 1 variable
p.v(19, quote='Age (in years)', loc="p.312", name="Age", definition="Age in years", measure="Count / amount",
    status="Suggest change", basis="Stated",
    why="SPLIT: this row listed the individual-level controls together. Each control in Table 1 ('Individual level') becomes its own row; this one becomes AGE and the others are suggested as new rows (V20+ onwards). The paper: 'we included several individual-level' controls (p.313).")
IND = [('Age squared', 'Age in years, squared', 'Count / amount', 'Age (in years) squared'), ('Gender', 'Gender of the member (1 = male)', 'Binary / dummy', 'Gender (1 = male)'), ('Net household income', 'Net monthly household income in 11 bands (1 = up to €500; 11 = more than €5,000)', 'Categorical / ordinal bands', 'Net monthly household income (1 = up to'), ('Weekly work/study hours', 'Weekly number of hours spent on work, school or university', 'Count / amount', 'Weekly number of hours spent on work, school, or university'), ('Education', 'Highest academic degree (1 = no school degree; 7 = university degree)', 'Categorical / ordinal bands', 'Highest academic degree (1 = no school degree; 7 = university degree)'), ('Family members in club', "Number of the member's family members in the club", 'Count / amount', 'Number of family members in club'), ('Own children in club', 'Member has own children in the club (1 = yes)', 'Binary / dummy', 'Own children in club (1 = yes)'), ('Friends in club', "Number of the member's friends in the club", 'Count / amount', 'Number of friends in club'), ('Social events attended', 'Number of social club events the member attended in 2015', 'Count / amount', 'Number of social club events attended in 2015'), ('Years of membership', 'Years of club membership', 'Count / amount', 'Years of club membership'), ('Utilisation', "Number of days per month the member uses the club's facilities or offers", 'Count / amount', 'Number of days per month in which facilities/offers of club are used'), ('Sport performed', 'Sport the member does in the club: football (reference), track and field, or both (three dummies)', 'Categorical / ordinal bands', 'Three variables reflecting whether the member performs (1) football (reference category)'), ('Competition participation', 'Member takes part in competitions (1 = yes)', 'Binary / dummy', 'Member participates in competitions (1 = yes)')]
for name, definition, measure, q in IND:
    p.v_new(dict(I3="Control", I4="Other", I5=name, I6=definition, I7=measure), quote=q, loc="p.312",
            why="Individual-level control in Table 1, included in every model; split out of the old V19 row.")

S = "Limitations paragraph at the end of the discussion ('This study has some limitations'), p.318."
p.lim("Lim", 1, quote="First, nonresponse bias could be an issue, although mitigation strategies were applied to the extent possible", loc="p.318", why=S)
p.lim("Lim", 2, quote="the individual-level response rate could not be calculated because of the sampling procedure", loc="p.318", why=S)
p.lim("Lim", 3, quote="since the focus was on football and track and ﬁeld clubs and their members", loc="p.318", why=S)
p.lim("FR", 1, quote="Future research should add more levels to the presented two-level framework in an effort to provide a more holistic modeling", loc="p.318", why=S)
p.lim("FR", 2, quote="an application of multi-level modeling to other sports clubs would allow identifying potential differences and similarities across sports", loc="p.318", why=S)
p.lim("FR", 3, quote="Another avenue for future studies is to examine whether and how organizational capacity affects volunteers in different roles", loc="p.318", why=S)
p.save()
