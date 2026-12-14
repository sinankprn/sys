import sys; sys.path.insert(0, "tools")
from evidence_writer import Paper
p = Paper(17)
B = "Bibliographic"; S = "Sample & setting"; F = "Frameworks & critical elements"
p.o("O2", quote="Lea Rossi, Svenja Feiler, Sören Dallmeyer & Christoph Breuer (2024)", loc="p.1", cat=B)
p.o("O3", quote="https://doi.org/10.1080/16184742.2023.2203191", loc="p.1", cat=B)
p.o("O4", quote="2024, VOL. 24, NO. 4", loc="p.1", cat=B, why="O4: issue year 2024 (published online 28 Apr 2023); the issue year is used as for the other papers.")
p.o("O5", quote="European Sport Management Quarterly, 24:4", loc="p.1", cat=B)
p.o("O6", quote="Development Report (SDR), a large-scale", loc="p.7", cat=S)
p.o("O7", quote="Club oﬀers more than one sport", loc="p.10", cat=S, basis="Inferred", why="O7: a nationwide sample of all sport clubs, with single- and multi-sport clubs (multisport control).")
p.o("O8", quote="Club oﬀers more than one sport", loc="p.10", cat=S, basis="Inferred", why="O8: no sports are named, so 'Not specified'.")
p.o("O9", quote="a quantitative approach was chosen by estimating eight", loc="p.7")
p.o("O10", quote="The present study used a longitudinal dataset derived from the 4th wave", loc="p.7", why="O10: capacities (waves 6–8) are regressed on competition two waves earlier (waves 4–6), so the same clubs over time.")
p.o("O11", quote="The present study used a longitudinal dataset derived from the 4th wave", loc="p.7")
p.o("O12", quote="Data were collected through an online survey in each survey wave.", loc="p.7")
p.o("O13", quote="sport clubs in Germany with n = 28,963 observations", loc="p.7", cat=S, why="O13: an unbalanced panel of 19,944 clubs (28,963 observations); the models use between 1,366 and 5,315 observations.")
p.o("O14", quote="Clubs were contacted via email and invited to take part in the online survey.", loc="p.7", cat=S, why="O14: club-level survey (one response per club), so blank.")
p.o("O15", quote="Human resource capacity was measured by the number of volunteers per", loc="p.8", cat="Human Resources Capacity")
p.o("O16", quote="was measured by the total amount of revenue per capita", loc="p.8", cat="Financial Capacity")
p.o("O17", quote="capacity was reﬂected by clubs’ possession of a facility", loc="p.8", cat="Infrastructure and Process Capacity")
p.o("O18", quote="The planning and development capacity was measured by the item", loc="p.8", cat="Planning and Development Capacity")
p.o("O19", quote="the relationship and network capacity could not be included in", loc="p.8", cat="Relationship and Network Capacity")
p.o("O20", quote="The aim of the present study is to explore if and how perceived competition", loc="p.1", cat="External",
    why="O20: perceived competition from other clubs and commercial providers is the external capacity building stimulus and the main predictor.")
p.o("O21", quote="The human resource capacity is the most critical", loc="p.5", cat=F, basis="Inferred",
    why="O21: Doherty et al. (2014) is cited only to describe the dimensions; the critical elements are not used to choose or code variables.")
p.o("O22", quote="were estimated using a", loc="p.9", why="O22: pooled OLS (models 1–4) and logistic regression (models 5–8), with cluster-robust standard errors.")
p.o("O23", quote="First, descriptive statistics were", loc="p.9", sug="Descriptive statistics",
    why="O23: descriptive statistics of the capacity variables across five waves are a separate analysis step (Table 1). VIF and serial-correlation tests are model diagnostics, so they are not listed.")

R = "Ratio / percentage / share"; D = "Binary / dummy"; C = "Count / amount"
p.v(1, quote="Total number of volunteers per capita", loc="p.10")
p.v(2, quote="Total number of paid staﬀper capita", loc="p.10")
p.v(3, quote="Logged total revenue per capita (in €)", loc="p.10")
p.v(4, quote="Logged total expenditure per capita (in €)", loc="p.10")
p.v(5, quote="Club has a positive revenue-expenditure account", loc="p.10")
p.v(6, quote="The variable was recoded in a dummy variable", loc="p.8", measure=D,
    why="MEASURE: the 5-point item was recoded into a dummy (1 = agreement 4–5), and Table 1 lists it as Binary.")
p.v(7, quote="Club owns a facility", loc="p.10")
p.v(8, quote="Club owns a ﬁtness gym", loc="p.10")
p.v(9, quote="Level of perceived problem of competition from", loc="p.10", dim="External",
    definition="Perceived problem of competition from other clubs, 1 (no problem) to 5 (a very big problem), measured two waves earlier (t-2)",
    why="DIMENSION: the authors explicitly treat perceived competition as an 'external capacity building stimulus' (Millar & Doherty, 2016), so External rather than Other (codebook I4: follow the authors). DEFINITION adds the scale and the t-2 lag.")
p.v(10, quote="Level of perceived problem of competition from", loc="p.10", dim="External",
    definition="Perceived problem of competition from commercial sport providers, 1 (no problem) to 5 (a very big problem), measured two waves earlier (t-2)",
    why="DIMENSION: external stimulus, as V9. DEFINITION adds the scale and the t-2 lag.")
p.v(11, quote="Total number of members (in 1,000)", loc="p.10", measure=C, why="MEASURE: a metric member count (in thousands).")
p.v(12, quote="Club oﬀers more than one sport", loc="p.10")
p.v(13, quote="Number of inhabitants in the community (in", loc="p.10", dim="External", measure=C, status="Decision needed", basis="Inferred",
    why="DIMENSION (judgement): community size is a control, included because perceived competition is stronger in larger communities, i.e. an environmental factor (paper 25, reviewed, codes community size as External). Keep 'Other' if you treat it only as a structural control. MEASURE: a metric count of inhabitants (in 100,000).")
p.v(14, quote="Survey year (reference year: 2011)", loc="p.10", measure=D, definition="Survey year dummies (reference year: 2011)", why="MEASURE: year dummies.")
p.v(15, quote="we included the lagged variables of the dependent variables in the respective models", loc="p.9",
    definition="Value of each dependent variable two waves earlier (t-2), to track change and account for serial correlation",
    why="DEFINITION added. Measure follows each dependent variable, so 'Not stated' is kept.")

p.lim("Lim", 1, quote="Each capacity dimension", loc="p.15")
p.lim("Lim", 2, quote="could not be included due to the lack of information in the panel data", loc="p.15")
p.lim("Lim", 3, quote="Second, there is a lack of information on the relationship and network", loc="p.15")
p.lim("Lim", 4, quote="the study contained no information on", loc="p.15")
p.lim("FR", 1, quote="Future studies should address these gaps by investigating the relationship between the", loc="p.15")
p.lim("FR", 2, quote="the emergence of inter-organizational relationships", loc="p.15")
p.lim("FR", 3, quote="more quantitative research should be conducted in the strategic management", loc="p.15")
p.lim("FR", 4, quote="more empirical evidence is needed on the role of internal stimuli", loc="p.15")
p.lim_new("Lim", "The four-year lag may be too short to detect investment in facilities such as sport halls or gyms",
          quote="Four years might be too short to lead to such high", loc="p.13", basis="Inferred",
          why="Raised in the discussion to explain the null facility results, not in the limitations section. 'Don't add' if you only take the limitations section.")
p.lim_new("FR", "Investigate why competition from other clubs is negatively related to having a strategic concept",
          quote="However, more research is needed", loc="p.14", basis="Inferred",
          why="A call for further research in the discussion (strategy finding), not in the limitations section.")
p.save()
