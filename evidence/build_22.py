import sys; sys.path.insert(0, "tools")
from evidence_writer import Paper
p = Paper(22)
B = "Bibliographic"; S = "Sample & setting"; F = "Frameworks & critical elements"
p.o("O2", quote="Philipp Swierzy1, Pamela Wicker1, and Christoph Breuer1", loc="p.261", cat=B, why="O2: three authors, so 'et al.'; '2018b' separates it from Swierzy, Wicker & Breuer (2018) in the same year.")
p.o("O3", quote="International Journal of Sport Finance, 2018, 13, 261-278", loc="p.261", cat=B, basis="Inferred", why="O3: the DOI is not printed on the PDF; checked on Crossref (codebook change log 2026-11-26).")
p.o("O4", quote="International Journal of Sport Finance, 2018, 13, 261-278", loc="p.261", cat=B)
p.o("O5", quote="International Journal of Sport Finance, 2018, 13, 261-278", loc="p.261", cat=B)
p.o("O6", quote="The specific research context is North Rhine-Westphalian football and track and field clubs", loc="p.262", cat=S)
p.o("O7", quote="the majority of clubs provide multiple sports", loc="p.270", cat=S, why="O7: 70.4% of clubs offer more than one sport (MULTISPORT).")
p.o("O8", quote="football and/or track and field within the federal state of North Rhine-Westphalia", loc="p.264", cat=S)
p.o("O9", quote="Multi-level analyses reveal that human resources, financial, and structural capacities", loc="p.261")
p.o("O10", quote="future studies could extend the cross-sectional design employed in this research", loc="p.276")
p.o("O11", quote="clubs were asked to answer an organizational-level survey and to forward an individual-level survey", loc="p.264")
p.o("O12", quote="Both surveys were created via the online software SoSci Survey", loc="p.264")
p.o("O13", quote="the final samples consist of n = 648 members from n = 228 clubs", loc="p.264", cat=S)
p.o("O14", quote="the final samples consist of n = 648 members from n = 228 clubs", loc="p.264", cat=S, sug="648", status="Suggest change",
    why="O14: the codebook counts individual survey respondents such as members (blank only when one representative answers per club). 648 members answered the member survey (531 in the 'certain' subsample).")
p.o("O15", quote="Human resources capacity", loc="p.268", cat="Human Resources Capacity")
p.o("O16", quote="Financial capacity is reflected", loc="p.268", cat="Financial Capacity")
p.o("O17", quote="Infrastructure and process capacity is measured with single", loc="p.268", cat="Infrastructure and Process Capacity")
p.o("O18", quote="the extent to which the club follows a strategic plan (STRATEGY)", loc="p.268", cat="Planning and Development Capacity")
p.o("O19", quote="Relationship and network capacity is captured with the number of", loc="p.268", cat="Relationship and Network Capacity")
p.o("O20", quote="This capacity dimension is broken down into three sub-dimensions", loc="p.263", cat="External", basis="Inferred",
    why="O20: no external or environmental factors are measured; the club-level variables are all capacity variables and the controls are individual member characteristics. FALSE.")
p.o("O21", quote="The conceptual model of organizational capacity of nonprofit and voluntary", loc="p.262", cat=F, basis="Inferred",
    why="O21: the paper builds on Hall et al. (2003) and earlier German studies; Doherty et al.'s critical elements are not used. No.")
p.o("O22", quote="Multi-level mixed effects analyses are run.", loc="p.269")
p.o("O23", quote="Table 3 presents the summary statistics for the full sample and the certain sample", loc="p.270",
    why="O23: summary statistics describe the sample and mean WTP (RQ1 is answered by mean WTP, but this is a summary, not a separate analysis); kept blank as before. Change to 'Descriptive statistics' with Edit if you count mean WTP for RQ1 as a main analysis.")

p.v(1, quote="Willingness-to-pay for a nonprofit sports club membership as absolute", loc="p.267",
    why="Absolute WTP in € per month from a double-bounded dichotomous-choice CVM scenario; the models use its natural log.")
p.v(2, quote="Willingness-to-pay for a nonprofit sports club membership as relative", loc="p.267")
p.v(3, quote="CLUBSIZE", loc="p.267")
p.v(4, quote="Number of paid staff", loc="p.267")
p.v(5, quote="Share of members who volunteer", loc="p.267")
p.v(6, quote="The revenues were equal to or higher than the expenses in 2015 (1=yes)", loc="p.267")
p.v(7, quote="Financial situation (1=no problem; 5=very big problem)", loc="p.267", definition="Severity of problems with the club's financial situation",
    why="DEFINITION added from Table 1 and the text ('an assessment of the severity of financial problems').")
p.v(8, quote="Number of co-operations with other organizations", loc="p.267", measure="Count / amount",
    why="MEASURE: a count of co-operations (metric, M = 3.63), not a ratio.")
p.v(9, quote="More than one sport is offered (1=yes)", loc="p.267")
p.v(10, quote="Club is a sports for all club (1=strongly disagree; 5=strongly agree)", loc="p.267", why="Culture → Infrastructure and Process; the authors place culture in infrastructure and process capacity.")
p.v(11, quote="Club engages in youth work (1=strongly disagree; 5=strongly agree)", loc="p.267")
p.v(12, quote="Club should stay the way it is (1=strongly disagree; 5=strongly agree)", loc="p.267")
p.v(13, quote="Number of social events held in 2015", loc="p.267")
p.v(14, quote="Availability of sporting facilities (1=no problem; 5=very big problem)", loc="p.267", definition="Severity of problems regarding the availability of sporting facilities",
    why="DEFINITION added from Table 1.")
p.v(15, quote="Condition of sporting facilities (1=no problem; 5=very big problem)", loc="p.267", definition="Severity of problems regarding the condition of sporting facilities",
    why="DEFINITION added from Table 1.")
p.v(16, quote="Club has a strategic policy (1=strongly disagree; 5=strongly agree)", loc="p.267")
# V17 bundled all individual-level controls in one row: split into one row per Table 1 variable
p.v(17, quote="Age in years", loc="p.267", name="Age", definition="Age in years", measure="Count / amount",
    status="Suggest change", basis="Stated",
    why="SPLIT: this row listed several individual-level controls together. Each control in Table 1 ('Individual level') becomes its own row; this one becomes AGE, and the others are suggested as new rows (V18+ onwards). All are controls in every model: 'the following individual-level controls are included: age, gender, income, education level, current membership fee, ...' (p.268).")
IND = [  # (name, definition, measure, Table 1 quote)
    ("Gender", "Gender of the member (1 = male)", "Binary / dummy", "Gender (1=male)"),
    ("Net household income", "Net household income per month in 11 bands (1 = up to €500; 11 = more than €5,000)", "Categorical / ordinal bands", "Net household income per month (1=up to €500; 11=more than €5,000)"),
    ("Education", "Highest academic degree (1 = no school degree; 7 = university degree)", "Categorical / ordinal bands", "Highest academic degree (1=no school degree; 7=university degree)"),
    ("Current membership fee", "Current membership fee in € per month", "Count / amount", "Current membership fee (in € per month)"),
    ("Scenario type", "Type of WTP scenario the member answered (0 = negative; 1 = positive)", "Binary / dummy", "Type of WTP scenario (0=negative; 1=positive)"),
    ("Volunteers as administrative staff", "Member volunteers as administrative staff (1 = yes)", "Binary / dummy", "Voluntary engagement as administrative staff (1=yes)"),
    ("Volunteers as coach", "Member volunteers as coach (1 = yes)", "Binary / dummy", "Voluntary engagement as coach (1=yes)"),
    ("Volunteers as referee", "Member volunteers as referee (1 = yes)", "Binary / dummy", "Voluntary engagement as referee (1=yes)"),
    ("Football", "Member plays football in the club (1 = yes)", "Binary / dummy", "Football is performed in club (1=yes)"),
    ("Track and field", "Member does track and field in the club (1 = yes)", "Binary / dummy", "Track and field is performed in club (1=yes)"),
    ("Identification with club", "Member's identification with the club (1 = not at all; 5 = very strong)", "Likert / rating scale", "Identification with club (1=not at all; 5=very strong)"),
    ("Satisfaction with club", "Member's satisfaction with the club (1 = not at all; 5 = very strong)", "Likert / rating scale", "Satisfaction with club (1=not at all; 5=very strong)"),
    ("Utilisation", "Number of days per month the member uses the club's facilities or offers", "Count / amount", "Number of days per month club facilities/offers are used"),
    ("Competition participation", "Member takes part in competitions (1 = yes)", "Binary / dummy", "Participation in competitions (1=yes)"),
]
for name, definition, measure, q in IND:
    p.v_new(dict(I3="Control", I4="Other", I5=name, I6=definition, I7=measure), quote=q, loc="p.267",
            why="Individual-level control listed in Table 1 and in every model (p.268); split out of the old V17 row.")

S = "Limitations paragraph at the end of the discussion ('This research has some limitations'), p.276."
N = "Not stated where the authors discuss limitations/future research (limitations paragraph, p.276); taken from the {} (p.{})."
p.lim("Lim", 1, quote="First, generalization of results to other sports and regions must be made with caution", loc="p.276", why=S)
p.lim("Lim", 2, quote="as clubs are also nested in other ecological systems, such as states and countries", loc="p.276", why=S)
p.lim("Lim", 3, quote="future studies could extend the cross-sectional design employed in this research", loc="p.276", why=S)
p.lim("Lim", 4, quote="The representativeness of the sample is difficult to judge", loc="p.272", status="Remove", why=N.format("method / sample description", 272))
p.lim("Lim", 5, quote="many clubs in the sample are represented by only one", loc="p.269", status="Remove", why=N.format("method / data description", 269))
p.lim("FR", 1, quote="Applying this research design to another context would allow for the identification of differences and similarities", loc="p.276", why=S)
p.lim("FR", 2, quote="future research could investigate the influence of additional levels on individual WTP for memberships", loc="p.276", why=S)
p.lim("FR", 3, quote="of panel data to examine how changes in organizational capacity affect individual", loc="p.276", why=S)
p.save()
