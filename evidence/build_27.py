import sys; sys.path.insert(0, "tools")
from evidence_writer import Paper
p = Paper(27)
B = "Bibliographic"; S = "Sample & setting"; F = "Frameworks & critical elements"
p.o("O2", quote="Pamela Wicker a,b,*, Christoph Breuer a", loc="p.23", cat=B)
p.o("O3", quote="http://dx.doi.org/10.1016/j.smr.2013.03.005", loc="p.23", cat=B)
p.o("O4", quote="Sport Management Review 17 (2014) 23–34", loc="p.23", cat=B)
p.o("O5", quote="Sport Management Review 17 (2014) 23–34", loc="p.23", cat=B)
p.o("O6", quote="The research context is disability sport clubs in Germany", loc="p.24", cat=S)
p.o("O7", quote="large multi-sports clubs that have greater capacity", loc="p.23", cat=S, why="O7: the disability sport clubs are large multi-sport clubs (8 sports on average in the matched sample).")
p.o("O8", quote="A list of 30 sports was provided", loc="p.26", cat=S, why="O8: the 30 listed sports are not named, so 'Not specified'.")
p.o("O9", quote="The data analysis consisted of three main steps.", loc="p.28")
p.o("O10", quote="This research uses data from the 2009 survey, which was", loc="p.26", why="O10: one wave (2009), so cross-sectional.")
p.o("O11", quote="This research uses data from the 2009 survey, which was", loc="p.26")
p.o("O12", quote="clubs are questioned about their situation using an online survey", loc="p.26")
p.o("O13", quote="disability sport clubs could be identiﬁed in the total sample", loc="p.26", cat=S,
    why="O13: 521 disability sport clubs (regressions); the matched-pairs ANOVAs use 632 clubs (316 pairs) drawn from 19,345 clubs.")
p.o("O14", quote="The questionnaire was completed by a voluntary board member in 94% of the cases", loc="p.26", cat=S, why="O14: one representative per club, so blank.")
p.o("O15", quote="Human resources capacity was captured by the variables Voluntary engagement, Secondary volunteers, Paid staff, and", loc="p.26", cat="Human Resources Capacity")
p.o("O16", quote="A club’s ﬁnancial capacity was captured by the variables Revenues and (1-Herf)", loc="p.27", cat="Financial Capacity")
p.o("O17", quote="Infrastructure and process capacity is assessed using four variables", loc="p.27", cat="Infrastructure and Process Capacity")
p.o("O18", quote="Planning and development capacity was measured using the two variables Formation policy and Strategic policy", loc="p.27", cat="Planning and Development Capacity")
p.o("O19", quote="Relationship and network capacity was assessed using one variable that captures the number of relationships", loc="p.28", cat="Relationship and Network Capacity")
p.o("O20", quote="sport clubs that are located in larger", loc="p.32", cat="External", basis="Inferred",
    why="O20: community size is analysed (matching and regression control) and interpreted as an environmental factor (competition in larger communities, p.32). TRUE holds if community size counts as External (see the V21 decision, as in paper 25).")
p.o("O21", quote="This study is based on the conceptual model of organizational capacity that has been introduced by Hall et al. (2003).", loc="p.24", cat=F,
    why="O21: Hall et al. (2003) only; Doherty et al.'s critical elements are not used, so No.")
p.o("O22", quote="analyses of", loc="p.28", why="O22: ANOVAs on the matched pairs (propensity-score matching) and four OLS regressions in the disability-club subsample.")
p.o("O22b", quote="In a third step, linear regression analyses were run to answer the second research question", loc="p.29")
p.o("O23", quote="This assumption is supported by a signiﬁcant negative correlation between the proportion of members aged over 60", loc="p.30",
    sug="Correlation / bivariate tests",
    why="O23: a bivariate correlation is reported as a result (over-60 share vs secondary volunteers, r = −.180). The t-tests before matching only justify the matching, so they are not listed (as for paper 7's equivalence tests).")

D = "Binary / dummy"; L = "Likert / rating scale"; BOTH = "Outcome (DV); Predictor (IV)"
role_why = "ROLE: the capacity variables are the dependent variables in the matched-pairs ANOVAs (disability club as the independent variable) and predictors in the regressions (p.28–29), so both roles."
p.v(1, quote="Recruitment/retention of volunteers", loc="p.27", definition="Perceived severity of the problem of recruiting and retaining volunteers, 1 (no problem) to 5 (a very big problem)", why="DEFINITION completed with the scale (Table 1).")
p.v(2, quote="Financial situation of the club", loc="p.27", definition="Perceived severity of the club's financial problems, 1 (no problem) to 5 (a very big problem)", why="DEFINITION completed with the scale.")
p.v(3, quote="Availability of sport facilities", loc="p.27", definition="Perceived severity of problems with the availability of sport facilities, 1 (no problem) to 5 (a very big problem)", why="DEFINITION completed with the scale.")
p.v(4, quote="Ambiguity of the club’s future development", loc="p.27", definition="Perceived severity of uncertainty about the club's future development, 1 (no problem) to 5 (a very big problem)", why="DEFINITION completed with the scale.")
p.v(5, quote="Voluntary engagement (in %) = number of core volunteers with positions/number of members", loc="p.27", role=BOTH, why=role_why)
p.v(6, quote="Share of members who have worked sporadically in the club in 2008 (in %)", loc="p.27", role=BOTH, why=role_why)
p.v(7, quote="Club has paid staff (1 = yes)", loc="p.27", role=BOTH, why=role_why)
p.v(8, quote="Share of members who have participated in social events in 2008 (in %)", loc="p.27", role=BOTH, why=role_why)
p.v(9, quote="Per capita revenues of the club (in s) = annual revenues of club in 2008/number of members", loc="p.27", role=BOTH, why=role_why)
p.v(10, quote="1-Herﬁndahl Index; measures revenue diversiﬁcation (0 = perfect concentration,", loc="p.27", role=BOTH, measure="Composite index / factor",
    definition="Revenue diversification across 21 income sources plus 'other': 1 minus the Herfindahl index (0 = perfect concentration, 1 = perfect diversification)",
    why=role_why + " MEASURE: a 0–1 index, not a dummy (as REV_DIV in paper 14). DEFINITION completed.")
p.v(11, quote="Club owns sport facilities (1 = yes)", loc="p.27", role=BOTH, definition="Club owns sport facilities (1 = yes)", why=role_why + " DEFINITION added.")
p.v(12, quote="Club uses public sport facilities that are owned by the community (1 = yes)", loc="p.27", role=BOTH, definition="Club uses public sport facilities owned by the community (1 = yes)", why=role_why + " DEFINITION added.")
p.v(13, quote="Our club facilitates sport for older adults (1 = do not agree at all, 5 = totally agree)", loc="p.27", role=BOTH, why=role_why + " Dimension follows the authors (culture, Infrastructure and process).")
p.v(14, quote="Our club facilitates sport for low-income people (1 = do not agree at all, 5 = totally agree)", loc="p.27", role=BOTH, why=role_why)
p.v(15, quote="Club has a policy for the training and formation of employees (1 = yes)", loc="p.27", role=BOTH, why=role_why)
p.v(16, quote="Our club has a strategic policy (1 = do not agree at all, 5 = totally agree)", loc="p.27", role=BOTH,
    definition="Agreement that 'our club has a strategic policy', 1 (do not agree at all) to 5 (totally agree)", why=role_why + " DEFINITION completed with the scale.")
p.v(17, quote="This variable was excluded because it was assumed that relationships are rather", loc="p.29", role="Outcome (DV)",
    definition="Number of relationships with 10 listed community institutions plus one open category (other sport club, kindergarten, school, health insurance company, youth office, health office, home for the aged, business company, commercial sport provider, unemployment office); used in the matched-pairs comparison only",
    why="ROLE: excluded from the regressions, so it is only a dependent variable in the matched-pairs ANOVA (disability club as the independent variable). DEFINITION: the list of institutions added.")
p.v(18, quote="the variable Disability sport club (0 = other club; 1 = yes) as the independent variable", loc="p.28",
    definition="Club provides 'sport for people with disabilities or chronic diseases' (1 = yes; 0 = other club)", why="DEFINITION added (identification criterion, p.26).")
p.v(19, quote="it was excluded from the regression", loc="p.29")
p.v(20, quote="The other two structural variables Sports and Community size were included as controls.", loc="p.29")
p.v(21, quote="Number of inhabitants in community (1 = up to 20,000, 2 = 20,001–100,000, 3 = 100,001–500,000,", loc="p.27", dim="External", status="Decision needed", basis="Inferred",
    why="DIMENSION (judgement): community size is a structural control, but the authors interpret its effect as environmental (more competition from other clubs and commercial providers in larger communities, p.32), and paper 25 (reviewed) codes community size as External. Keep = Other.")
p.v_new({"I3": "Outcome (DV)", "I4": "Other", "I5": "Structure of members",
         "I6": "Proportion of female members and of members in DOSB age groups (up to 6, 7–14, 15–18, 19–26, 27–40, 41–60, over 60 years), whole club", "I7": "Ratio / percentage / share"},
        quote="twins with regard to the gender and age structure of members, organizational capacity, and organizational problems", loc="p.29",
        why="Compared in the matched-pairs ANOVAs (Table 2) but not in the sheet.")

p.lim("Lim", 1, quote="The item is only a simple measure that does not give information about the types of disabilities and the level of support needs", loc="p.32")
p.lim("Lim", 2, quote="this study was focusing on the organizational perspective only and not on the needs, interests, and desires of those persons with a disability", loc="p.32")
p.lim("Lim", 3, quote="Second, only the number and types of sports was measured in the questionnaire, not the number of programs per sport", loc="p.32")
p.lim("Lim", 4, quote="it is still not optimal. It could still be that other factors not controlled in the analysis are responsible for the evident differences", loc="p.32")
p.lim("Lim", 5, quote="A fourth limitation is that it was not assessed whether the strategic policy was related to disability sport", loc="p.32")
p.lim("Lim", 6, quote="the ﬁndings of this study can only be generalized with caution", loc="p.33")
p.lim("FR", 1, quote="Future research should look at the organizational capacity and organizational problems of disability sport clubs in other countries", loc="p.33")
p.lim("FR", 2, quote="Another avenue for future research is to improve the measures for the organizational capacity disability sport clubs", loc="p.33")
p.lim("FR", 3, quote="researchers are encouraged to control for size effects in future studies and utilize adequate procedures when a small sub-sample is compared", loc="p.33")
p.lim_new("FR", "Investigate why a higher share of members taking part in social events reduces facility availability problems",
          quote="Yet, the reason behind this effect is unclear and needs further investigation.", loc="p.32",
          why="Explicit call for further investigation in the Discussion.")
p.lim_new("FR", "More research on providers of disability sport, and on disability sport clubs in particular",
          quote="The limited body of research on providers of disability sport in general and speciﬁcally on disability sport clubs suggests a pressing need", loc="p.33",
          why="Explicit call for research in the Conclusion.")
p.save()
