import sys; sys.path.insert(0, "tools")
from evidence_writer import Paper
p = Paper(28)
B = "Bibliographic"; S = "Sample & setting"; F = "Frameworks & critical elements"
p.o("O2", quote="Pamela Wicker, Philipp Swierzy & Christoph Breuer (2018)", loc="p.1", cat=B)
p.o("O3", quote="https://doi.org/10.1080/16138171.2018.1540325", loc="p.1", cat=B)
p.o("O4", quote="2018, VOL. 15, NO. 4, 332–351", loc="p.1", cat=B, why="O4: issue year 2018 (published online Feb 2019).")
p.o("O5", quote="EUROPEAN JOURNAL FOR SPORT AND SOCIETY", loc="p.1", cat=B)
p.o("O6", quote="The research context for this study is non-profit sports clubs in North", loc="p.7", cat=S)
p.o("O7", quote="Altogether, 70.4% of clubs were multi-sports clubs.", loc="p.12", cat=S)
p.o("O8", quote="that offer football (soccer) and track and field", loc="p.7", cat=S)
p.o("O9", quote="Given the binary nature of the dependent variable (WTV)", loc="p.10")
p.o("O10", quote="This study’s limitations represent avenues for future research", loc="p.15", why="O10: one club survey and one member survey (March–May 2016); the authors call the data cross-sectional.")
p.o("O11", quote="clubs were asked to", loc="p.7", why="O11: a club survey plus a member survey forwarded by the clubs, linked as members nested in clubs.")
p.o("O12", quote="Both surveys were online between March and May 2016.", loc="p.7")
p.o("O13", quote="the final samples include n", loc="p.7", cat=S, why="O13: 228 clubs (of 615 responding clubs) with matching member data.")
p.o("O14", quote="636 members", loc="p.7", sug="636", status="Suggest change", cat=S,
    why="O14: the member survey has 636 individual respondents (members of the 228 clubs). The codebook counts individual survey respondents such as members; it is blank only when one representative answered per club.")
p.o("O15", quote="Human resources capacity was measured with the number of", loc="p.8", cat="Human Resources Capacity")
p.o("O16", quote="Financial capacity was", loc="p.8", cat="Financial Capacity")
p.o("O17", quote="Infrastructure and process capacity is measured with", loc="p.8", cat="Infrastructure and Process Capacity")
p.o("O18", quote="extent to which the club pursues a strategic policy (STRATEGY) reflects planning and", loc="p.8", cat="Planning and Development Capacity")
p.o("O19", quote="reflects the sub-dimension", loc="p.8", cat="Relationship and Network Capacity")
p.o("O20", quote="Importantly, individual", loc="p.2", cat="External", basis="Inferred",
    why="O20: no environmental or external factors are measured; the models use club capacity, scenario attributes and member characteristics only.")
p.o("O21", quote="Organizational capacity reflects the ability of an organization to develop or rely", loc="p.5", cat=F, basis="Inferred",
    why="O21: Hall et al. (2003) dimensions are used; Misener & Doherty (2009) is cited for the definition only. Critical elements are not used.")
p.o("O22", quote="probit models were estimated", loc="p.11", why="O22: probit models with standard errors clustered by clubs and individuals; multilevel models were only a robustness check (note 4).")
p.o("O23", quote="Table 2 displays the descriptive statistics", loc="p.11",
    why="O23: blank. Descriptive statistics only describe the sample, and the ICC, LR test and correlation check (multicollinearity) are diagnostics, so nothing is listed.")

D = "Binary / dummy"; L = "Likert / rating scale"; C = "Count / amount"
p.v(1, quote="The scenarios", loc="p.10", definition="Member's decision: preference for volunteering more hours (1 = WTV) or paying a higher membership fee (0 = WTP) under the scenario's increases",
    why="DEFINITION completed from the method (double-dichotomous choice, two observations per member).")
p.v(2, quote="Human resources capacity was measured with the number of", loc="p.8")
p.v(3, quote="number of paid staff (PAID_STAFF)", loc="p.8")
p.v(4, quote="Share of members who volunteer (in %)", loc="p.8")
p.v(5, quote="Club revenues were equal to or higher than the expenses in 2015", loc="p.8", measure=D, why="MEASURE: dummy (1 = yes).")
p.v(6, quote="to what extent the financial situation of the club is perceived", loc="p.8", measure=L,
    definition="Extent to which the financial situation of the club is perceived as a problem", why="MEASURE: 1 (no problem) to 5 (very big problem).")
p.v(7, quote="Number of co-operations with other organizations", loc="p.8", measure=C, why="MEASURE: a number of co-operations, so a count, not a ratio.")
p.v(8, quote="Club offers more than one sport (1", loc="p.8", measure=D, why="MEASURE: dummy (1 = yes).")
for n, q in [(9, "Club is a sports for all club (1"), (10, "Club engages in youth work (1"), (11, "Club should stay the way it is (1")]:
    p.v(n, quote=q, loc="p.8", measure=L, why="MEASURE: 1 (strongly disagree) to 5 (strongly agree). Culture → Infrastructure and Process, as the authors assign it.")
p.v(12, quote="Number of social events held in 2015", loc="p.8")
p.v(13, quote="Availability of sporting facilities (1", loc="p.8", measure=L, definition="Temporal availability of sport facilities perceived as a problem",
    why="MEASURE: 1 (no problem) to 5 (very big problem). DEFINITION from the text ('temporal availability').")
p.v(14, quote="Condition of sporting facilities (1", loc="p.8", measure=L, why="MEASURE: 1 (no problem) to 5 (very big problem).")
p.v(15, quote="Club has a strategic policy (1", loc="p.8", measure=L, why="MEASURE: 1 (strongly disagree) to 5 (strongly agree).")
p.v(16, quote="The variable controlling for the type of scenario (SCEN_TYPE) is insignificant", loc="p.13", role="Control", measure=D,
    definition="Type of scenario: positive (service quality improvement) or negative (financial problems), randomly assigned",
    why="ROLE: the authors describe it as 'controlling for the type of scenario', so Control. MEASURE: dummy (0 = negative; 1 = positive), not a ratio. DEFINITION added from the method.")
p.v(17, quote="which were logged given their skewed", loc="p.10", definition="Current monthly membership fee (in €), logged",
    why="DEFINITION added. Role Control: the first set of models 'controls for the baseline levels'.")

def nv(name, role, defn, meas, q, loc, why=""):
    p.v_new({"I3": role, "I4": "Other", "I5": name, "I6": defn, "I7": meas}, quote=q, loc=loc, why=why)
R = "Ratio / percentage / share"
nv("SCEN_FEE%", "Predictor (IV)", "Percentage increase in membership fee proposed in the scenario (randomly assigned, 10–45%)", R,
   "Percentage increase in membership fee proposed in scenario", "p.8", "In Model 1; its effect is interpreted (higher fee increases → WTP). Scenario design variable, so Other.")
nv("SCEN_VOL%", "Predictor (IV)", "Percentage increase in number of volunteer hours per month proposed in the scenario", R,
   "Percentage increase in number of volunteer hours per month proposed in scenario", "p.8", "In Model 1; effect interpreted.")
nv("SCEN_FEE_ABS", "Predictor (IV)", "Absolute increase in membership fee proposed in the scenario", C,
   "Absolute increase in membership fee proposed in scenario", "p.8", "In Model 2; effect interpreted.")
nv("SCEN_VOL_ABS", "Predictor (IV)", "Absolute increase in number of volunteer hours per month proposed in the scenario", C,
   "Absolute increase in number of volunteer hours per month proposed in scenario", "p.8", "In Model 2; effect interpreted.")
nv("LN VOL_HOURS", "Predictor (IV)", "Current voluntary working hours per month, logged", C,
   "the current number of voluntary working hours is significantly and", "p.13",
   "In Model 1 as a baseline control, but its effect is interpreted (volunteering as a stable construct), so Predictor (codebook §3.1). Control is the alternative.")
for name, defn, meas, q in [
    ("AGE", "Age in years", C, "Age in years"),
    ("MALE", "Gender (1 = male)", D, "Gender (1"),
    ("INCOME", "Net household income per month (1 = up to €500; 11 = more than €5000)", "Categorical / ordinal bands", "Net household income per month (1"),
    ("EDUCATION", "Highest educational degree (1 = no school degree; 7 = university degree)", "Categorical / ordinal bands", "Highest educational degree (1"),
    ("FOOTBALL", "Only football is performed in club (1 = yes)", D, "Only football is performed in club (1"),
    ("TRACKFIELD", "Only track and field is performed in club (1 = yes)", D, "Only track and field is performed in club (1"),
    ("IDENTIFY", "Identification with club (1 = not at all; 5 = very strong)", L, "Identification with club (1"),
    ("SATISFY", "Satisfaction with club (1 = not at all; 5 = very strong)", L, "Satisfaction with club (1"),
    ("UTILIZATION", "Number of days per month club facilities/offers are used", C, "Number of days per month club facilities/offers are used"),
    ("COMPETITION", "Participation in competitions (1 = yes)", D, "Participation in competitions (1")]:
    nv(name, "Control", defn, meas, q, "p.8–9",
       "Member-level variable entered in all probit models; effects are not discussed (the paper focuses on organisational factors), so Control and Other.")

p.lim("Lim", 1, quote="the cross-sectional nature of the data does not allow examining how changes in organizational", loc="p.15")
p.lim("Lim", 2, quote="Second, this research is limited to football and track and field clubs within one German state", loc="p.16")
p.lim("Lim", 3, quote="Also, the fit between responding clubs and members and the resulting sample size of the member survey could have been higher", loc="p.16")
p.lim("Lim", 4, quote="Third, respondents were asked to make discrete choices and report their preferences for either WTV or WTP", loc="p.16")
p.lim("Lim", 5, quote="Fourth, this study only included some facets of organizational culture.", loc="p.16")
p.lim("FR", 1, quote="future studies should apply this research design to other sports and regions to confirm or challenge the present findings", loc="p.16")
p.lim("FR", 2, quote="Another avenue for future research is to study whether a combination of WTV and WTP would be an option for club members", loc="p.16")
p.lim("FR", 3, quote="Future studies should examine the role of consumerism and service orientation in individual decisions related to WTV and WTP", loc="p.16")
p.lim("FR", 4, quote="This study’s limitations represent avenues for future research", loc="p.15", status="Remove",
      why="Not stated where the authors discuss limitations/future research (Conclusion, pp.15–16): they never recommend longitudinal data; the point is inferred from 'limitations represent avenues for future research' plus the cross-sectional limitation (Lim1).")
p.save()
