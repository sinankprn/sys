import sys; sys.path.insert(0, "tools")
from evidence_writer import Paper
p = Paper(30)
B = "Bibliographic"; S = "Sample & setting"; F = "Frameworks & critical elements"
p.o("O2", quote="Jackson Willis, City of Grande Prairie, Canada", loc="p.73", cat=B)
p.o("O3", quote="https://doi.org/10.18848/2152-7857/CGP/v15i01/73-93", loc="p.73", cat=B)
p.o("O4", quote="Volume 15, Issue 1, 2024", loc="p.73", cat=B, why="O4: volume 15, issue 1, 2024 (published online 5 Dec 2023).")
p.o("O5", quote="The International Journal of Sport and Society", loc="p.73", cat=B)
p.o("O6", quote="data were collected in the spring of 2020 from youth baseball", loc="p.78", cat=S)
p.o("O7", quote="Criteria for inclusion", loc="p.78", cat=S, why="O7: all organisations offer baseball programming, so a single sport.")
p.o("O8", quote="Criteria for inclusion", loc="p.78", cat=S)
p.o("O9", quote="This study used social network analysis (SNA)", loc="p.77")
p.o("O10", quote="data were collected in the spring of 2020 from youth baseball", loc="p.78", why="O10: one data collection (spring 2020).")
p.o("O11", quote="This study used social network analysis (SNA)", loc="p.77")
p.o("O12", quote="Therefore, a decision was made to collect data over the telephone.", loc="p.78",
    why="O12: mainly telephone; a few respondents completed the survey themselves and sent it in (mode not stated), so 'Telephone survey' alone is enough.")
p.o("O13", quote="Completed surveys were received from ten of the 15 baseball organizations", loc="p.80", cat=S,
    why="O13: 10 responding organisations (the network roster has 15 actors). Not all are clubs (private and public providers are included).")
p.o("O14", quote="ensuring informant competence by confirming that respondents held a managerial", loc="p.78", cat=S, why="O14: one representative per organisation, so blank.")
p.o("O15", quote="Coaching Clinics/Certifications", loc="p.81", cat="Human Resources Capacity")
p.o("O16", quote="Sponsorship Money, External Funding", loc="p.81", cat="Financial Capacity")
p.o("O17", quote="Playing Fields", loc="p.81", cat="Infrastructure and Process Capacity")
p.o("O18", quote="General Planning, Strategic Planning", loc="p.81", cat="Planning and Development Capacity")
p.o("O19", quote="Of the ninety total ties in the global IOR", loc="p.82", cat="Relationship and Network Capacity",
    sug="TRUE", status="Decision needed", basis="Inferred",
    why="O19 (judgement): the relationship-capacity resource item had no ties and was dropped (p.79), which is why it is FALSE. But the whole paper measures interorganisational relationships (formal/informal ties with the other organisations in the network), and §1.1 lists 'cooperation and partnerships with other clubs' and 'network ties' under Relationships. The authors treat IORs as separate from capacity (a predictor of it), so they do not assign it to a Hall dimension; mapped by Hall's definition it is Relationship and Network. Accept = TRUE (and V2 → Relationships); Keep = FALSE.")
p.o("O20", quote="These factors were not a focus of this study", loc="p.86", cat="External", basis="Inferred",
    why="O20: no external/environmental factors are analysed; COVID-19 only affected data collection.")
p.o("O21", quote="each capacity dimension was accompanied by a description", loc="p.78", cat=F, basis="Inferred",
    why="O21: capacity is captured as resources shared per Hall dimension; Doherty et al.'s critical elements are not used to code or measure.")
p.o("O22", quote="To test the hypothesis, a Multiple Regression Quadratic Assignment Procedure", loc="p.80")
p.o("O23", quote="Specific network measures related to individual properties (i.e., average degree) and", loc="p.79",
    sug="Descriptive statistics", status="Suggest change", basis="Inferred",
    why="O23: aims 1 and 2 (nature of relationships; types of capacity resources shared) are answered with descriptive network measures (density, centralisation, average degree, Table 2) and resource frequencies (Table 1), so descriptive statistics are a main analysis.")

N = "Network ties"; DO = "Descriptive only"
p.v(1, quote="The global organizational capacity matrix was developed by giving each organization a value", loc="p.79",
    definition="Number of capacity dimensions (human, financial, infrastructure, planning) in which an organisation received resources from another organisation, dichotomised into a tie (0/1)",
    why="DEFINITION expanded from the data analysis section.")
p.v(2, quote="identify the formality (formal vs. informal) of their relationships", loc="p.77", dim="Relationship and Network Capacity", status="Decision needed", basis="Inferred",
    why="DIMENSION (judgement): IORs are cooperative relationships with other organisations, which is Hall's Relationship and Network Capacity by definition (codebook §1.1: 'network ties'). The authors treat them as a separate concept that predicts capacity, which is why it was coded Other. Decide together with O19.")
p.v(3, quote="operated in the same sector predicted organizational capacity ties", loc="p.80", measure=N,
    definition="Whether two organisations operate in the same sector (public, private, non-profit)",
    why="MEASURE: a same-sector tie matrix entered in the QAP regression, not a Likert scale.")
for n, q, d in [(4, "Sponsorship Money, External Funding", "Ties through which financial resources were shared or received (e.g. sponsorship money, external funding, registration, tournament and rental fees)"),
                (5, "Coaching Clinics/Certifications", "Ties through which human resources were shared or received (e.g. coaching and umpire clinics/certifications, umpires, players, coaches)"),
                (6, "Facility Rentals, Insurance", "Ties through which infrastructure resources were shared or received (e.g. playing fields, facility rentals, insurance, constitution/rules, equipment)"),
                (7, "Playing Procedure/Guidelines", "Ties through which planning resources were shared or received (e.g. playing procedures/guidelines, general and strategic planning, programme development)")]:
    p.v(n, quote=q, loc="p.81", role=DO, definition=d, measure=N if n == 4 else "",
        why="ROLE: the dimension matrices are only described (density, centralisation, Table 2); the QAP regression uses the global capacity matrix, global IORs and sector only, so Descriptive only. DEFINITION from Table 1." + (" MEASURE: a dichotomised tie matrix, not a ratio." if n == 4 else ""))
p.v(8, quote="noted that no respondents identified the capacity dimension relationship", loc="p.79", name="Relationship and network resource ties", role=DO,
    definition="Ties through which relationship and network resources were shared or received; measured in the survey but no respondent reported any, so excluded from the analysis",
    status="Decision needed", basis="Inferred",
    why="The current row puts a note in the indicator name. Accept = rename and make it Descriptive only (measured, nothing reported); or use 'Remove row' since the variable never enters the analysis.")
p.v_new({"I3": DO, "I4": "Other", "I5": "Formality of ties", "I6": "Whether a relationship is formal, informal or both", "I7": "Categorical / ordinal bands"},
        quote="38 percent of ties were described as formal", loc="p.82", basis="Stated", why="Reported for the global IOR network; not in the sheet.")
p.v_new({"I3": DO, "I4": "Other", "I5": "Direction, frequency and importance of resource ties",
         "I6": "For each capacity resource tie: direction (sent, received, reciprocated), frequency of interaction, and importance of the interaction (out of five)", "I7": "Categorical / ordinal bands"},
        quote="the direction of the", loc="p.78", basis="Stated", why="Collected and reported descriptively (p.81–82); not in the sheet. 'Don't add' if you treat these as attributes of the ties above.")

p.lim("Lim", 1, quote="The first limitation to this study involves the generalizability of this data within broader sport", loc="p.87")
p.lim("Lim", 2, quote="The focus on baseball", loc="p.87")
p.lim("Lim", 3, quote="limitation is the lack of balanced sector representation", loc="p.88")
p.lim("Lim", 4, quote="As a result of the pandemic, the baseball season in the Region was cancelled making data", loc="p.78",
      why="Not in the limitations section; from the methods and results. Combines three ideas (COVID-19 data collection, 67% response rate, relationship dimension excluded); one idea per row is the codebook rule, so consider splitting with Edit.")
p.lim("FR", 1, quote="Future research should continue to examine", loc="p.85")
p.lim("FR", 2, quote="Future research is needed in different sport contexts", loc="p.88")
p.lim("FR", 3, quote="research that considers what can be inferred from SNA results", loc="p.88")
p.lim_new("Lim", "Only IORs and sector were examined; other factors (e.g. organisational size, life stage, internal resource profile) may also explain capacity ties, as the model explained 34% of the variance",
          quote="These factors were not a focus of this study", loc="p.86", basis="Stated", why="Stated in the discussion, not the limitations section.")
p.lim_new("FR", "Consider that not all IORs are developed for resource sharing when studying the link between IORs and organisational capacity",
          quote="it also provides a key consideration for future studies of this", loc="p.86", basis="Stated", why="Phrased as a consideration for future studies in the discussion.")
p.save()
