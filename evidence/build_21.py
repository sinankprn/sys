import sys; sys.path.insert(0, "tools")
from evidence_writer import Paper
p = Paper(21)
B = "Bibliographic"; S = "Sample & setting"; F = "Frameworks & critical elements"
p.o("O2", quote="Philipp Swierzy, Pamela Wicker & Christoph Breuer (2019)", loc="p.1", cat=B)
p.o("O3", quote="https://doi.org/10.1080/1091367X.2018.1438289", loc="p.1", cat=B)
p.o("O4", quote="2019, VOL. 23, NO. 4, 325–336", loc="p.1", cat=B, why="O4: issue year 2019 (published online 23 Feb 2018).")
p.o("O5", quote="MEASUREMENT IN PHYSICAL EDUCATION AND EXERCISE SCIENCE", loc="p.1", cat=B)
p.o("O6", quote="field clubs located in the geographical area of the", loc="p.4", cat=S)
p.o("O7", quote="are multi-sports", loc="p.5", cat=S, why="O7: 70% of clubs are multi-sport.")
p.o("O8", quote="distributed amongst football and track and", loc="p.4", cat=S)
p.o("O9", quote="Thus, multilevel probit regressions were estimated.", loc="p.6")
p.o("O10", quote="Between March 15 and", loc="p.5", why="O10: one club survey and one member survey in spring 2016, so cross-sectional.")
p.o("O11", quote="To gather individual-level data, clubs were asked to", loc="p.5")
p.o("O12", quote="Online questionnaires", loc="p.4")
p.o("O13", quote="a total of 636 adult members from 228 clubs", loc="p.5", cat=S)
p.o("O14", quote="a total of 636 adult members from 228 clubs", loc="p.5", cat=S, sug="636", status="Suggest change",
    why="O14: the member survey has individual respondents (636 members), which the codebook counts ('for surveys, also count individual respondents such as members').")
p.o("O15", quote="Human resources capacity is measured by the number", loc="p.5", cat="Human Resources Capacity")
p.o("O16", quote="The two financial capacity items capture", loc="p.5", cat="Financial Capacity")
p.o("O17", quote="Infrastructure and process capacity includes a measure", loc="p.5", cat="Infrastructure and Process Capacity")
p.o("O18", quote="The extent to which clubs follow a", loc="p.5", cat="Planning and Development Capacity")
p.o("O19", quote="with the number of co-operations with other institutions", loc="p.5", cat="Relationship and Network Capacity")
p.o("O20", quote="all acting in a", loc="p.6", cat="External", why="O20: no external factors are measured; the authors stress clubs act in one homogeneous area with similar legal, economic, social and political circumstances, so FALSE.")
p.o("O21", quote="dimensions of organizational capacity are captured", loc="p.5", cat=F, why="O21: capacity items follow earlier Swierzy/Wicker & Breuer studies; Doherty et al. (2014) is only cited to define human resources, so No.")
p.o("O22", quote="Thus, multilevel probit regressions were estimated.", loc="p.6", why="O22: multilevel probit models, compared with conventional probit regressions (Tables 3 and 4).")
p.o("O23", quote="The contextual variables were checked for", loc="p.5", why="O23: correlations and VIF are only multicollinearity diagnostics, so not listed; blank.")

ro = "Ordinal"
p.v(1, quote="Member volunteers as administrative staff (1 = yes)", loc="p.4",
    definition="Member volunteers in an administrative role (board member, head of department, treasurer, secretary) (1 = yes)", why="DEFINITION added from Table 1 and the variable text (p.5).")
p.v(2, quote="Member volunteers as coach (1 = yes)", loc="p.4",
    definition="Member volunteers as a coach (first/second team, youth or assistant coach) (1 = yes)", why="DEFINITION added from Table 1 and p.5.")
p.v(3, quote="Member volunteers as referee (1 = yes)", loc="p.4",
    definition="Member volunteers as a referee (youth or senior level) (1 = yes)", why="DEFINITION added from Table 1 and p.5.")
p.v(4, quote="Number of members", loc="p.4")
p.v(5, quote="Number of paid staff", loc="p.4")
p.v(6, quote="Share of members who volunteer", loc="p.4")
p.v(7, quote="The revenues were equal to or higher than the expenses in 2015 (1 = yes)", loc="p.4")
p.v(8, quote="Financial situation (1 = no problem; 5 = very big problem)", loc="p.4",
    definition="Severity of financial problems: financial situation (1 = no problem; 5 = very big problem)", why="DEFINITION added from Table 1.")
p.v(9, quote="Number of co-operations with other organizations", loc="p.4", measure="Count / amount",
    why="MEASURE: a number of co-operations, a count rather than a ratio.")
p.v(10, quote="More than one sport is offered (1 = yes)", loc="p.4")
p.v(11, quote="The club sees itself primarily as a sports for all club", loc="p.4")
p.v(12, quote="The club engages strongly in youth work", loc="p.4")
p.v(13, quote="The club should stay the way it is", loc="p.4")
p.v(14, quote="Number of social events held in 2015", loc="p.4")
p.v(15, quote="Temporal availability of sport facilities (1 = no problem; 5 = very big problem)", loc="p.4",
    definition="Temporal availability of sport facilities as a problem (1 = no problem; 5 = very big problem)", why="DEFINITION added from Table 1.")
p.v(16, quote="Condition of sport facilities (1 = no problem; 5 = very big problem)", loc="p.4",
    definition="Condition of sport facilities as a problem (1 = no problem; 5 = very big problem)", why="DEFINITION added from Table 1.")
p.v(17, quote="The club has a strategic development plan", loc="p.4")
# V18 bundled all individual-level controls in one row: split into one row per Table 1 variable
p.v(18, quote='Age (in years)', loc="p.328", name="Age", definition="Age in years", measure="Count / amount",
    status="Suggest change", basis="Stated",
    why="SPLIT: this row listed the individual-level controls together. Each control in Table 1 ('Individual level') becomes its own row; this one becomes AGE and the others are suggested as new rows (V19+ onwards). The paper: 'Additionally, individual-level controls are included' (p.329).")
IND = [('Age squared', 'Age in years, squared', 'Count / amount', 'Age (in years) squared'), ('Gender', 'Gender of the member (1 = male)', 'Binary / dummy', 'Gender (1 = male)'), ('Net household income', 'Net monthly household income in 11 bands (1 = up to €500; 11 = more than €5,000)', 'Categorical / ordinal bands', 'Net monthly household income (1 = up to'), ('Weekly work/study hours', 'Weekly number of hours spent on work, school or university', 'Count / amount', 'Weekly number of hours spent on work, school, or university'), ('Education', 'Highest academic degree (1 = no school degree; 7 = university degree)', 'Categorical / ordinal bands', 'Highest academic degree (1 = no school degree; 7 = university degree)'), ('Family members in club', "Number of the member's family members in the club", 'Count / amount', 'Number of family members in club'), ('Own children in club', 'Member has own children in the club (1 = yes)', 'Binary / dummy', 'Own children in club (1 = yes)'), ('Friends in club', "Number of the member's friends in the club", 'Count / amount', 'Number of friends in club'), ('Social events attended', 'Number of social club events the member attended in 2015', 'Count / amount', 'Number of social club events attended in 2015'), ('Years of membership', 'Years of club membership', 'Count / amount', 'Years of club membership'), ('Utilisation', "Number of days per month the member uses the club's facilities or offers", 'Count / amount', 'Number of days per month in which facilities/offers of club are used'), ('Football and track and field', 'Member does both football and track and field in the club (1 = yes; football only is the reference)', 'Binary / dummy', 'Member performs both, football and track and field in club (1 = yes)'), ('Track and field', 'Member does track and field in the club (1 = yes; football only is the reference)', 'Binary / dummy', 'Member performs track and field in club (1 = yes)'), ('Competition participation', 'Member takes part in competitions (1 = yes)', 'Binary / dummy', 'Member participates in competitions (1 = yes)')]
for name, definition, measure, q in IND:
    p.v_new(dict(I3="Control", I4="Other", I5=name, I6=definition, I7=measure), quote=q, loc="p.328",
            why="Individual-level control in Table 1, included in every model; split out of the old V18 row.")

S = "Conclusion, limitations paragraph ('The conducted research has some shortcomings'), pp.334-335."
p.lim("Lim", 1, quote="as this study investigates a sample of North-Rhine Westphalian nonprofit football and track and field clubs", loc="p.334", why=S)
p.lim("Lim", 2, quote="Second, further levels of potential relevance for individual voluntary engagement", loc="p.335", why=S)
p.lim("FR", 1, quote="were not considered but should be taken into account in future studies", loc="p.335", why=S)
p.lim("FR", 2, quote="Technically, MLM with more than two levels of data are possible, which would enhance our understanding of higher level determinants", loc="p.335", why=S)
p.lim("FR", 3, quote="apply MLM to a greater extent as this procedure", loc="p.325", status="Remove",
      why="Not stated where the authors discuss limitations/future research (conclusion, pp.334-335); taken from the introduction (p.325).")
p.save()
