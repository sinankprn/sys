import sys; sys.path.insert(0, "tools")
from evidence_writer import Paper
p = Paper(15)
B = "Bibliographic"; S = "Sample & setting"; F = "Frameworks & critical elements"
D = "Binary / dummy"; C = "Categorical / ordinal bands"
p.o("O2", quote="Tobias Nowy1", loc="p.22", cat=B, why="O2: three authors (Nowy, Feiler, Breuer), so 'et al.'.")
p.o("O3", quote="https://doi.org/10.1177/0193723519875889", loc="p.22", cat=B)
p.o("O4", quote="2020, Vol. 44(1)", loc="p.22", cat=B, why="O4: issue year 2020 (online 2019).")
p.o("O5", quote="Journal of Sport and Social Issues", loc="p.22", cat=B)
p.o("O6", quote="Data from an online survey of sports clubs in Germany were used", loc="p.29", cat=S)
p.o("O7", quote="Club offers more than one sport", loc="p.32", cat=S)
p.o("O8", quote="Club offers football", loc="p.33", cat=S, why="O8: a national sample of all sports clubs; only football is named (as a control), so 'Not specified'.")
p.o("O9", quote="four logit models were constructed", loc="p.33")
p.o("O10", quote="that was accessible from September to", loc="p.29", why="O10: one survey wave (Sept–Dec 2015); the authors call the data cross-sectional.")
p.o("O11", quote="were invited to take part in the online survey", loc="p.29")
p.o("O12", quote="Data from an online survey of sports clubs in Germany were used", loc="p.29")
p.o("O13", quote="only complete cases were considered for the underlying study (n = 5,170)", loc="p.29", cat=S)
p.o("O14", quote="Almost 94% of the respondents were members", loc="p.29", cat=S, why="O14: board members answered for their club (sometimes more than one per club), so no participant sample: blank.")
p.o("O15", quote="HR capacity is measured by the number of members", loc="p.30", cat="Human Resources Capacity")
p.o("O16", quote="Financial capacity is reflected by a clubs’ annual revenues per member", loc="p.30", cat="Financial Capacity")
p.o("O17", quote="Infrastructure and process capacity comprise availability, condition, and adequacy of", loc="p.31", cat="Infrastructure and Process Capacity")
p.o("O18", quote="Planning and development capacity is approximated by a club’s involvement in", loc="p.31", cat="Planning and Development Capacity")
p.o("O19", quote="constitutes a club’s relationship and network capacity (cooperation)", loc="p.31", cat="Relationship and Network Capacity")
p.o("O20", quote="Further external facilitators and constraints captured perceived", loc="p.31", cat="External")
p.o("O21", quote="common focus and the presence of potentially marginalized members", loc="p.27", cat=F,
    why="O21: Doherty et al. (2014) is used to justify some HR elements (common focus, marginalised members), but the measures are not built from the critical-elements list, so Partly.")
p.o("O22", quote="A generalized ordered logit (GOLogit)", loc="p.33", why="O22: generalised ordered logit (Model 1) and three binary logit models (Models 2–4).")
p.o("O23", quote="Descriptive statistics are used to portray the extent to which different types of clubs are", loc="p.33", sug="Descriptive statistics", status="Suggest change",
    why="O23: engagement is described across institutional logics with descriptive statistics (Table 5) before the models. Currently blank.")

p.v(1, quote="a new variable (PE_3) was constructed which takes on the value of 1 when the", loc="p.29", measure=C,
    why="MEASURE: the 5-point item is recoded into 3 ordered categories (do not agree / undecided / agree) and modelled as ordinal, so 'Categorical / ordinal bands' rather than Likert.")
p.v(2, quote="Club initiated concrete measures for refugees", loc="p.30", measure=D, why="MEASURE: dummy (1 = yes), not a ratio; the table shows % of clubs.")
p.v(3, quote="Club provided targeted sport activities and/or special teams", loc="p.30", measure=D, why="MEASURE: dummy (1 = yes).")
p.v(4, quote="Club provided concessionary membership fees (reduced or", loc="p.30", measure=D, why="MEASURE: dummy (1 = yes).")
il = {5: ("Our club tries to offer sports to as many population groups", "Integrative logic: club tries to offer sports to as many population groups as possible, inexpensive sport, sport for older people, families, disabled people, people on low income and people with a migration background, equal participation of girls/women and boys/men; dummy = 1 when the item mean > 3.5"),
      6: ("Our club should stay the way it is, should only be governed", "Conviviality logic: club should stay the way it is, be governed only by volunteers, values tradition, non-sports programmes, companionship and conviviality; dummy = 1 when the item mean > 3.5"),
      7: ("Our club has the objective of getting adolescents off the", "Youth logic: club aims to get adolescents off the streets and is highly engaged in youth work; dummy = 1 when the item mean > 3.5"),
      8: ("Our club has a strategic concept, is committed to the field", "Service logic: club has a strategic concept, is committed to health sports, sees itself as a service provider, cares about the quality of the sports supply; dummy = 1 when the item mean > 3.5"),
      9: ("Our club is proud of its success in competitive sports, is", "Performance logic: club is proud of its success in competitive sports and highly engaged in promoting young talent; dummy = 1 when the item mean > 3.5")}
for n, (q, d) in il.items():
    p.v(n, quote=q, loc="p.31", measure=D, definition=d,
        why="DEFINITION added from Table 2 (Breuer & Wicker 2011 club types). MEASURE: dummy, not a ratio. DIMENSION: the authors keep institutional logics as a separate block from organisational capacity, so Other (even though they link logics to culture).")
p.v(10, quote="Size of club [101; 300] members", loc="p.32", definition="Club size: small ≤ 100 members (reference), medium 101–300, large > 300", why="DEFINITION: reference category added.", status="Suggest change")
p.v(11, quote="Share of migrants among clubs’ members >10%", loc="p.32", definition="Share of migrants among members: none (reference), low (> 0–10%), high (> 10%)", status="Suggest change",
    why="DEFINITION: the reference category is 'no migrants', not 'low'; low = above 0 up to 10%.")
p.v(12, quote="Monthly voluntary work by core volunteers >240 hr", loc="p.32", definition="Monthly voluntary work by core volunteers at board/executive level: low ≤ 65 hr (reference), medium 65–240 hr, high > 240 hr", status="Suggest change", why="DEFINITION: reference category added.")
p.v(13, quote="Club employs at least one paid board member", loc="p.32", measure=D, why="MEASURE: dummy (1 = yes).")
p.v(14, quote="Share of members participating in social events of the club >50%", loc="p.32", definition="Share of members participating in the club's social events: low ≤ 30% (reference), medium 30–50%, high > 50%", status="Suggest change", why="DEFINITION: reference category added.")
p.v(15, quote="Annual revenues per member >€150", loc="p.32", definition="Annual revenues per member: small ≤ €75 (reference), medium €75–€150, large > €150", status="Suggest change", why="DEFINITION: reference category added.")
p.v(16, quote="Subsidies per member higher than €3.50", loc="p.32", definition="Public subsidies per member: none €0 (reference), small > €0 to ≤ €3.50, large > €3.50", status="Suggest change",
    why="DEFINITION: the reference is no subsidies; 'small' starts above €0.")
p.v(17, quote="Degree of revenue diversification >0.6", loc="p.32", definition="Revenue diversification (1 minus Herfindahl index of revenue concentration): small ≤ 0.4 (reference), medium 0.4–0.6, large > 0.6", status="Suggest change", why="DEFINITION: how the index is built and the reference category added.")
p.v(18, quote="Interorganizational cooperation with respect to the integration of", loc="p.32", measure=D, why="MEASURE: a dummy (table shows % of clubs), not a Likert scale.")
p.v(19, quote="Club offers more than one sport", loc="p.32", measure=D, why="MEASURE: dummy (single vs multisport).")
p.v(20, quote="Sufficient availability, condition, and adequacy of sporting facilities", loc="p.32", measure=D, why="MEASURE: dummy.")
p.v(21, quote="Club delegates decision-making from the board to committees", loc="p.32", measure=D, why="MEASURE: dummy.")
p.v(22, quote="Club aims to involve members when making important decisions", loc="p.32", measure=D, why="MEASURE: dummy.")
p.v(23, quote="Club engages in long-term planning and monitors/controls plans", loc="p.32", measure=D, why="MEASURE: dummy.")
p.v(24, quote="Club offers various opportunities for imparting personal/social", loc="p.32", measure=D, why="MEASURE: dummy. Dimension follows the authors (planning and development).")
ext = "DIMENSION: the authors present all controls as community characteristics and 'further external facilitators and constraints' (Hall et al. 2003), so External; role stays Control."
p.v(25, quote="Size of community [20,000; 100,000] inhabitants", loc="p.33", dim="External", definition="Community size: small ≤ 20,000 inhabitants (reference), medium 20,000–100,000, large > 100,000", why=ext + " DEFINITION: reference category added.")
p.v(26, quote="Club is located in East Germany", loc="p.33", dim="External", measure=D, why=ext + " MEASURE: dummy.")
p.v(27, quote="(Very) big problem with the demographic development in", loc="p.33", dim="External", measure=D, definition="(Very) big problem with the demographic development in the region (1 = yes)", why=ext + " MEASURE: dummy. DEFINITION added.")
p.v(28, quote="(Very) big problem with bureaucracy (number of laws,", loc="p.33", dim="External", measure=D, definition="(Very) big problem with bureaucracy (number of laws, orders, directives) (1 = yes)", why=ext + " MEASURE: dummy. DEFINITION added.")
p.v(29, quote="(Very) big problem with the competition with other sports", loc="p.33", dim="External", measure=D, definition="(Very) big problem with the competition with other sports clubs (1 = yes)", why=ext + " MEASURE: dummy. DEFINITION added.")
p.v(30, quote="sport, that is, football. The reason behind the inclusion of the latter variable (football)", loc="p.31", dim="External", measure=D, status="Decision needed", basis="Inferred",
    why="MEASURE: dummy. DIMENSION (judgement): the authors list football among the 'further external facilitators and constraints' because the federal government subsidises football clubs' integration projects; but offering football is a club characteristic. Accept = External; Keep = Other.")
p.v_new({"I3": "Descriptive only", "I4": "Other", "I5": "compensation", "I6": "Club should receive financial compensation for various integrative efforts (1 = yes)", "I7": D},
        quote="Club should receive financial compensation for various", loc="p.33", basis="Inferred",
        why="Listed with the control variables in Table 4 but not entered in the models (Tables 6–7), so Descriptive only. 'Don't add' if you only want modelled variables.")

# Limitations: no dedicated section; the limitations paragraph at the end of the discussion (pp.40-41). Nothing inferred (CODEBOOK L5).
p.lim("Lim", 1, quote="As the study is rather explorative in nature, it is possible that further, potentially important, predictors", loc="p.40")
p.lim("Lim", 2, quote="surveys were mainly completed by one board member, and his or her assessment might not reflect the general club's opinion", loc="p.40")
p.lim("Lim", 3, quote="The perspective of one respondent, moreover, carries the risk of (social) desirability to present the respective club", loc="p.40")
p.lim("Lim", 4, quote="Moreover, this study is based on cross-sectional data. Therefore, no information about whether engagement levels for refugees have changed", loc="p.40")
p.lim("FR", 1, quote="Future studies should control for such social desirability by employing instruments such as the", loc="p.40")
p.lim("FR", 2, quote="potential topics for future research include the comparison of refugee engagement", loc="p.40")
p.lim("FR", 3, quote="across different countries, and how engagement levels change over time", loc="p.41")
p.lim("FR", 4, quote="which concerns the quality and sustainability of integration, remains to be empirically evaluated with larger samples", loc="p.41")
p.save()
