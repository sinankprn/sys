import sys; sys.path.insert(0, "tools")
from evidence_writer import Paper
p = Paper(14)
B = "Bibliographic"; S = "Sample & setting"; F = "Frameworks & critical elements"
D = "Binary / dummy"
p.o("O2", quote="Tobias Nowy & Christoph Breuer (2019)", loc="p.1", cat=B)
p.o("O3", quote="https://doi.org/10.1080/19406940.2019.1630469", loc="p.1", cat=B)
p.o("O4", quote="2019, VOL. 11, NO. 4, 727–746", loc="p.727", cat=B)
p.o("O5", quote="International Journal of Sport Policy and Politics, 11:4, 727-746", loc="p.1", cat=B)
p.o("O6", quote="Thus, the current study considers grassroots football clubs in Germany, Poland, and Italy.", loc="p.732", cat=S)
p.o("O7", quote="The empirical evaluation draws on a sample of European", loc="p.728", cat=S, why="O7: football clubs only (some are football departments of larger clubs), so a single-sport sample.")
p.o("O8", quote="voluntary sports clubs at the grassroots level that offer football", loc="p.728", cat=S)
p.o("O9", quote="seven logistic regression models were employed", loc="p.733")
p.o("O10", quote="The questionnaire was accessible from October to", loc="p.732", why="O10: one survey wave (Oct–Dec 2014); the authors call the data cross-sectional (limitations).")
p.o("O11", quote="The online survey included more than 30 questions", loc="p.732")
p.o("O12", quote="Data from the corresponding online survey has been", loc="p.732")
p.o("O13", quote="Model statistics (n = 1,585)", loc="p.737", cat=S, why="O13: 1,585 complete grassroots cases used in the models (4,782 clubs started the survey).")
p.o("O14", quote="Surveys were mainly completed by one", loc="p.741", cat=S, why="O14: one board member answered per club, so blank.")
p.o("O15", quote="For the human resources capacity, a club’s size (CLUBSIZE; three categories) and membership", loc="p.733", cat="Human Resources Capacity")
p.o("O16", quote="With respect to financial capacity, clubs stated their annual revenues in 2013", loc="p.735", cat="Financial Capacity")
p.o("O17", quote="infrastructure and process capacity, the availability and condition of sporting facilities (FACILITIES)", loc="p.735", cat="Infrastructure and Process Capacity")
p.o("O18", quote="planning and development capacity was operationalized through a club’s possession of a strategic concept", loc="p.735", cat="Planning and Development Capacity")
p.o("O19", quote="For the relationship and network capacity, responding managers indicated whether", loc="p.735", cat="Relationship and Network Capacity")
p.o("O20", quote="Following Hall et al. (2003), it was controlled for a set of external factors.", loc="p.735", cat="External")
p.o("O21", quote="Critical elements pertaining to this dimension include overall revenues", loc="p.730", cat=F,
    why="O21: Doherty et al. (2014) critical elements are used to choose some variables (common focus, sufficient volunteers, relationships, facilities) and Doherty's call to compare dimensions drives Table 5, but the measures are not built from the critical-elements list, so Partly.")
p.o("O22", quote="For the second research aim, seven logistic regression models were employed.", loc="p.733")
p.o("O23", quote="Descriptive statistics are used to internationally compare", loc="p.733", sug="Descriptive statistics; Non-parametric tests", status="Suggest change",
    why="O23: the first research aim is answered with descriptive statistics (Table 1, Table 3), plus Kruskal–Wallis tests across countries. Add 'Descriptive statistics'.")
p.o("O23b", quote="Kruskal-Wallis test for significant differences across countries", loc="p.736")

dv = "MEASURE: 5-point Likert item recoded into a dummy (1 = agree/totally agree, i.e. ≥ 4), which is the variable used in the models."
for n, q, d in [(1, "RESPECT_DUMMY", "Club stands for respect as a key principle of football: zero tolerance against racism, violence and doping; dummy, 1 = agree/totally agree (5-point Likert)"),
                (2, "EQUAL_DUMMY", "Club promotes the equal participation in football for girls/women and boys/men; dummy, 1 = agree/totally agree (5-point Likert)"),
                (3, "Club is committed to good governance (openness, democracy, transparency", "Club is committed to good governance (openness, democracy, transparency and responsibility) and operates in a spirit of consensus; dummy, 1 = agree/totally agree (5-point Likert)"),
                (4, "DISAB_DUMMY", "Club provides football for people with a disability; dummy, 1 = agree/totally agree (5-point Likert)"),
                (5, "MIGS_DUMMY", "Club provides football for people with a migration background; dummy, 1 = agree/totally agree (5-point Likert)"),
                (6, "ANTI_DISCRIMINATION_DUMMY", "Club participates in anti-discrimination campaigns; dummy, 1 = agree/totally agree (5-point Likert)"),
                (7, "ANTI_RACISM_DUMMY", "Club participates in anti-racism campaigns; dummy, 1 = agree/totally agree (5-point Likert)")]:
    p.v(n, quote=q, loc="p.733", measure=D, definition=d, why="DEFINITION: Table 1 wording. " + dv + (" The current 'Ratio / percentage / share' is wrong." if n == 5 else ""))
for n, q in [(8, "Incidents of discrimination on match-day (0 = no problem, 1 = elsewise)"), (9, "Incidents of racism on match-day (0 = no problem, 1 = elsewise)")]:
    p.v(n, quote=q, loc="p.733", measure=D, why="MEASURE: dummy (0 = no problem, 1 = otherwise). ROLE: not in the regressions, but compared across countries (Kruskal–Wallis, Table 3), like V1–V7, so Outcome stays.")
p.v(10, quote="Club/department with up to 125 members (1 = yes)", loc="p.734")
p.v(11, quote="Percentage of female members (in %)", loc="p.734")
p.v(12, quote="Percentage of members under the age of 18 (in %)", loc="p.734")
p.v(13, quote="At least one board member is financially compensated (1 = yes)", loc="p.734", measure=D, why="MEASURE: dummy (1 = yes).")
p.v(14, quote="Index of gender diversity at board", loc="p.734")
p.v(15, quote="unproblematic (1 = yes)", loc="p.734", measure=D, why="MEASURE: dummy (1 = yes).")
p.v(16, quote="Percentage of members who take part in convivial gatherings of the clubs", loc="p.734")
p.v(17, quote="Per capita annual revenues per member (PPP-adjusted, in €)", loc="p.734")
p.v(18, quote="1-Herfindahl Index for revenue diversification", loc="p.734",
    definition="Revenue diversification: 1 minus the Herfindahl index of revenue concentration (0 = perfect concentration, 1 = perfect diversification)", why="DEFINITION added from Table 2.")
p.v(19, quote="Share of public subsidies to total revenues (in %)", loc="p.734")
p.v(20, quote="Public subsidies are subject to specific and clearly defined requirements", loc="p.734", measure=D, why="MEASURE: dummy (1 = yes).")
p.v(21, quote="Club has a strategic concept (1 = yes)", loc="p.734", measure=D, why="MEASURE: dummy (1 = yes).")
p.v(22, quote="Club works hand in hand with governing federations (1 = yes)", loc="p.734", measure=D, why="MEASURE: dummy (1 = yes), not a ratio.")
p.v(23, quote="Number of co-operations with other institutions", loc="p.734", measure="Count / amount", why="MEASURE: number of institutions cooperated with in the previous year, a count.")
p.v(24, quote="Availability and condition of sporting facilities is unproblematic (1 = yes)", loc="p.734", measure=D, why="MEASURE: dummy (1 = yes).")
p.v(25, quote="Club’s IT-infrastructure is adequate (1 = yes)", loc="p.734", measure=D, why="MEASURE: dummy (1 = yes).")
p.v(26, quote="Club has an appointee for social activities (1 = yes)", loc="p.734", measure=D, why="MEASURE: dummy (1 = yes). Dimension follows the authors (socio-structural culture → infrastructure and process).")
p.v(27, quote="competitive football (1 = yes)", loc="p.734", measure=D, why="MEASURE: dummy (1 = yes). Culture (ideology) → Infrastructure and Process, as the authors place it.")
p.v(28, quote="Our club sets high value on non-sports programmes (1 = yes)", loc="p.734", measure=D, why="MEASURE: dummy (1 = yes). Culture (ideology) → Infrastructure and Process, as the authors place it.")
p.v(29, quote="Demographic development in region is problematic (1 = yes)", loc="p.734", dim="External", measure=D,
    why="DIMENSION: the authors call these controls 'external factors' following Hall et al. (2003), so External (role stays Control). MEASURE: dummy (1 = yes).")
p.v(30, quote="Competition with other sports clubs, commercial and public sport", loc="p.734", dim="External", measure=D,
    why="DIMENSION: an external factor per the authors (Hall et al. 2003), so External; role stays Control. MEASURE: dummy (1 = yes).")
p.v(31, quote="Club is located in Poland (1 = yes)", loc="p.734", dim="External", measure=D, status="Decision needed", basis="Inferred",
    definition="Country dummies: Germany (reference), Poland, Italy",
    why="MEASURE/DEFINITION: country dummies with Germany as reference (current definition lists sample means and the measure 'Count / amount' is wrong). DIMENSION (judgement): the authors list country in the same paragraph as the external factors ('Furthermore, the club's country of origin…'), so External; Keep 'Other' if you treat country as a plain structural control.")
p.v(32, quote="(< 20,000 inhabitants; 1 = yes)", loc="p.734", dim="External", measure="Categorical / ordinal bands", basis="Inferred",
    definition="Community size: small (< 20,000 inhabitants), medium (20,000–100,000; reference), large (> 100,000 inhabitants)",
    why="DIMENSION: grouped with the external factors by the authors, and community size is External in paper 25 (reviewed). MEASURE: three size bands entered as dummies. DEFINITION: sample means removed, reference category added.")

p.lim("Lim", 1, quote="Since this study was the first of its kind in the European football context", loc="p.741")
p.lim("Lim", 2, quote="the response rate is relatively low compared to other", loc="p.741")
p.lim("Lim", 3, quote="of subjective measures might be considered as a limitation", loc="p.741")
p.lim("Lim", 4, quote="carry the risk of social desirability", loc="p.741")
p.lim("Lim", 5, quote="therefore, we relied on gender proxies to analyse gender effects", loc="p.741")
p.lim("Lim", 6, quote="occur with regard to societal functions", loc="p.741")
p.lim("FR", 1, quote="Next to addressing the described short-comings", loc="p.741")
p.lim("FR", 2, quote="and deep level) on the fulfilment of societal functions", loc="p.741")
p.lim("FR", 3, quote="sports. Future studies might consider using panel data", loc="p.741", why="FR3 comes from the same sentence as FR2 ('in VSCs offering different team and/or individual sports').")
p.lim("FR", 4, quote="Future studies might consider using panel data in order to analyse how a VSC’s commitment on", loc="p.741")
p.lim_new("Lim", "The sample cannot be claimed to be representative of grassroots football clubs in each country, as no comparative data were available for Poland and Italy",
          quote="Thus, it cannot be claimed that the sample is representative of the grassroots football club", loc="p.732", why="Stated in the data section, not the limitations section.")
p.lim_new("Lim", "Proxy variables for gender cannot explain why women change board dynamics, so the link between female board representation and outcomes is only partly opened",
          quote="Our measure of gender diversity", loc="p.740", basis="Inferred", why="Stated in the discussion. Close to Lim5; 'Don't add' if you see it as the same point.")
p.save()
