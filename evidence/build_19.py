import sys; sys.path.insert(0, "tools")
from evidence_writer import Paper
p = Paper(19)
B = "Bibliographic"; S = "Sample & setting"; F = "Frameworks & critical elements"
p.o("O2", quote="Feiler, Szilvia Perényi, Monika Piątkowska & Jeroen Scheerder (2023)", loc="p.1", cat=B, why="O2: seven authors, first author Seippel, so 'et al.'.")
p.o("O3", quote="https://doi.org/10.1080/24704067.2020.1806493", loc="p.1", cat=B)
p.o("O4", quote="2023, VOL. 8, NO. 1, 203–225", loc="p.1", cat=B, why="O4: issue year 2023 (published online 31 Aug 2020).")
p.o("O5", quote="JOURNAL OF GLOBAL SPORT MANAGEMENT", loc="p.1", cat=B)
p.o("O6", quote="Because the Swiss data was collected in connection", loc="p.9", cat=S, why="O6: ten SIVSCE countries, but Switzerland is excluded from the analyses, so nine countries.")
p.o("O7", quote="Sports clubs were sampled to be as representative of the population of sports clubs", loc="p.9", cat=S)
p.o("O8", quote="In England, it", loc="p.9", cat=S, why="O8: the sports in the sample are not named, so 'Not specified'.")
p.o("O9", quote="We do two sorts of statistical analyses.", loc="p.11")
p.o("O10", quote="We collected data on clubs through an online survey in the fall of 2015.", loc="p.9")
p.o("O11", quote="We collected data on clubs through an online survey in the fall of 2015.", loc="p.9")
p.o("O12", quote="from the World Bank (2019)", loc="p.10", why="O12: online club survey plus World Bank GDP data (secondary data).")
p.o("O13", quote="a total number of 30,455 clubs replied to the survey", loc="p.9", cat=S, why="O13: 30,455 clubs replied; the regression models use about 13,700–13,800 clubs (Table 4).")
p.o("O14", quote="In most cases this involved the chairperson of the club.", loc="p.9", cat=S, why="O14: one representative (mostly the chairperson) answered per club, so blank.")
p.o("O15", quote="number of employees (level of professionalization)", loc="p.6", cat="Human Resources Capacity")
p.o("O16", quote="We have included two measures for financial capacity", loc="p.8", cat="Financial Capacity")
p.o("O17", quote="whether clubs possess (some of the) facilities they use", loc="p.11", cat="Infrastructure and Process Capacity")
p.o("O18", quote="Structural capacities first addresses planning capacity being an index", loc="p.11", cat="Planning and Development Capacity")
p.o("O19", quote="To measure social relations and networks, we asked for the level of agreement with", loc="p.11", cat="Relationship and Network Capacity",
    why="O19: the authors treat 'networks' (companionship and conviviality) as their networking capacity (§3, capacity iv). It is internal social climate, so see the I-V11 decision.")
p.o("O20", quote="national prosperity, measured as the gross domestic product (GDP) per capita, as a", loc="p.6", cat="External",
    why="O20: GDP per capita is a national-level variable in the models, treated as a national 'opportunity structure' (economic environment), so TRUE.")
p.o("O21", quote="A seminal contribution", loc="p.6", cat=F, why="O21: Hall et al. (2003) only; Doherty et al.'s critical elements are not used, so No.")
p.o("O22", quote="the best way to analyze these data is by using ordinary multilevel OLS-regression models", loc="p.12")
p.o("O23", quote="We do two sorts of statistical analyses. First, we describe percentages", loc="p.11", sug="Descriptive statistics", status="Add",
    why="O23: the first analysis describes the percentages of clubs reporting each problem as big/very big, overall (Table 2) and by country (Figure 1).")

L = "Likert / rating scale"
d = "Perceived problem ('How serious are certain problems in your club at the moment?'), 1 = no problem to 5 = a very big problem"
p.v(1, quote="‘How serious are certain problems in your club at the moment?’", loc="p.12")
for n, q in [(2, "Recruitment/retention of volunteers at the board level"), (3, "Recruitment/retention of coaches/instructors"),
             (4, "Financial situation of the club"), (5, "Availability of sport facilities")]:
    p.v(n, quote=q, loc="p.12", definition=d, measure=L, why="DEFINITION and MEASURE: the same 5-point problem item as V1 (Table 3: range 1–5).")
p.v(6, quote="‘How many members does your", loc="p.10")
p.v(7, quote="Our variable ‘Paid staff’’ is the sum of paid staff across these", loc="p.10")
p.v(8, quote="Financial capacity is operationalized using two variables", loc="p.10")
p.v(9, quote="the second is whether the club has a negative balance or not", loc="p.10")
p.v(10, quote="the question used was whether clubs possess (some of the) facilities they use or", loc="p.11")
p.v(11, quote="‘Our club sets a high value on companionship and conviviality’", loc="p.11", dim="Infrastructure and Process Capacity", status="Decision needed", basis="Inferred",
    why="DIMENSION (judgement): the authors place it under networks (their networking capacity, so Relationship and Network follows their assignment, codebook I4). But the item measures internal social climate (companionship among members), not relationships with outside parties as Hall defines network capacity; club culture maps to Infrastructure and Process. Keep = follow the authors; Accept = Infrastructure and Process.")
p.v(12, quote="engages in long-term planning’ and ‘Our club monitors the degree of implementation", loc="p.11")
p.v(13, quote="GDP per capita (2016, $)", loc="p.12", dim="External", definition="GDP per capita in 2016 (US$, World Bank), country level", status="Suggest change", basis="Inferred",
    why="DIMENSION: national prosperity is the authors' national 'opportunity structure' (the economic environment, §1.2), the reason O20 is TRUE; it is not a club capacity. DEFINITION added.")
p.v(14, quote="clubs on the lower level", loc="p.12", measure="Categorical / ordinal bands",
    why="MEASURE: country is a grouping (random intercept for 9 countries), not a count.")

S = "Section 6.3 'Limits and Future Research Directions', pp.18-19."
p.lim("Lim", 1, quote="However, it is less useful for understanding nuances and the intricate social mechanisms behind some of the correlations described", loc="p.18", why=S)
p.lim("Lim", 2, quote="We were able to include data on GDP in our multivariate analyses, but more information on national levels", loc="p.18",
      sug="Only GDP was included at the national level; more national information (civil society traditions, political organisation, sport systems) was not available",
      why=S + " The section names GDP as the only national data; the 'small number of countries' reason is from the methods (p.12), so it is dropped from the point.")
p.lim("Lim", 3, quote="An unresolved challenge in these types of analyses is the direction of effects.", loc="p.18",
      sug="Direction of effects unresolved (e.g. whether social success helps volunteer recruitment or the reverse)",
      why=S + " The section does not say 'cross-sectional'; the wording now follows the authors.")
p.lim("Lim", 4, quote="We report the findings from this study as if they are valid for Europe", loc="p.18", why=S)
p.lim("Lim", 5, quote="larger clubs were more inclined to reply to the survey than smaller clubs", loc="p.9", status="Remove",
      why="Not stated where the authors discuss limitations/future research (section 6.3, pp.18-19); taken from the data section (p.9).")
p.lim("Lim", 6, quote="Problems are social constructs, both when it comes to the facts they are based on", loc="p.19", why=S)
p.lim("FR", 1, quote="making it possible to go more in detail concerning how clubs experience and ascribe meaning to their situations", loc="p.18", why=S + " Calls for qualitative interviews and observations.")
p.lim("FR", 2, quote="more information on national levels (civil society traditions, political organization and sport systems) could also help", loc="p.18", why=S)
p.lim("FR", 3, quote="Longitudinal data could help the understanding of such challenges.", loc="p.18", why=S)
p.lim("FR", 4, quote="Future studies need a more global approach with more", loc="p.19", why=S)
p.lim("FR", 5, quote="What interests make clubs communicate some problems at the cost of others?", loc="p.19", why=S)
p.lim_new("FR", "Complementary research with specific data and improved analyses to uncover the social mechanisms behind the findings",
          quote="this would require complementary research (specific data, improved analyses) along the lines we have followed in this study", loc="p.18", why=S)
p.lim_new("FR", "Understand how the interpretation of survey questions varies between nations and between sports",
          quote="one should also aim to understand better variations in interpretations of questions both between nations and between", loc="p.19", why=S)
p.save()
