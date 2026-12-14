import sys; sys.path.insert(0, "tools")
from evidence_writer import Paper
p = Paper(8)
B = "Bibliographic"; S = "Sample & setting"
p.o("O2", quote="Svenja Feiler *", loc="p.1", cat=B, basis="Inferred", why="O2: two authors, Feiler and Breuer; year as O4.")
p.o("O3", quote="Sustainability 2021, 13, 6937. https://doi.org/10.3390/su13126937", loc="p.1", cat=B)
p.o("O4", quote="Sustainability 2021, 13, 6937. https://doi.org/10.3390/su13126937", loc="p.1", cat=B, why="O4: online-only journal, published June 2021.")
p.o("O5", quote="Sustainability 2021, 13, 6937. https://doi.org/10.3390/su13126937", loc="p.1", cat=B)
p.o("O6", quote="The study is based on large-scale primary data (n = 4295) collected among German", loc="p.1", cat=S)
p.o("O7", quote="Club offers more than one type of sport (1 = yes)", loc="p.9", cat=S, basis="Inferred", why="O7: a national sample of all sports clubs, with sport-type dummies.")
p.o("O8", quote="20 most often sports in the sample plus 5 representing contact and outdoor sports (football,", loc="p.9", cat=S,
    sug="Football; Fitness; Apparatus gymnastics; Table tennis; Volleyball; Tennis; Shooting; Track and field; Dancing; Badminton; Swimming; Hiking; Equestrian; Cycling; Handball; Skittles; Basketball; Skiing; Karate; Judo; Sailing; Canoe; Boxing; Rowing; Golf",
    status="Decision needed", basis="Inferred",
    why="O8 (judgement): the paper names 25 sports, but only as control dummies (the 20 most common sports in the sample plus 5 contact/outdoor sports), not as the full list of sports in the sample. The codebook says 'every sport the paper names', which points to the list; but the sample is all German sports clubs, and paper 25 (same survey series) was kept as 'Not specified'. Accept = list; Keep = Not specified.")
p.o("O9", quote="The data analysis consists of descriptive and analytical statistics.", loc="p.12")
p.o("O10", quote="For the underlying study, data from this eighth wave of the SDR is used", loc="p.8", why="O10: one wave of the panel, so cross-sectional (codebook O10); the authors also call the data cross-sectional in the limitations.")
p.o("O11", quote="For the underlying study, data from this eighth wave of the SDR is used", loc="p.8")
p.o("O12", quote="was gathered from 21 October to 21 December 2020 through an online survey", loc="p.8")
p.o("O13", quote="the underlying study can make use of a maximum of n", loc="p.8", cat=S, why="O13: maximum n = 4295 (models 2 and 3 have slightly fewer cases: 4287 and 4279, Figure 1).")
p.o("O14", quote="In 97% of these cases, voluntary board members filled out the survey", loc="p.8", cat=S, why="O14: one representative answered per club, so blank.")
p.o("O15", quote="Human resources capacity is captured by five", loc="p.9", cat="Human Resources Capacity")
p.o("O16", quote="The financial capacity is covered with five variables.", loc="p.10", cat="Financial Capacity")
p.o("O17", quote="Infrastructure and process capacity is reflected by a set of variables.", loc="p.11", cat="Infrastructure and Process Capacity")
p.o("O18", quote="Finally, the planning and development capacity is reflected by the variable strategy.", loc="p.11", cat="Planning and Development Capacity")
p.o("O19", quote="Relationship and network capacity is reflected by two variables.", loc="p.10", cat="Relationship and Network Capacity")
p.o("O20", quote="This seems important since the second lockdown", loc="p.12", cat="External", basis="Inferred",
    why="O20: the models include COVID-19 lockdown timing and urbanisation (inhabitant density) as context variables, which are environmental factors (§1.2). Political and administrative support is assigned by the authors to relationships, so it doesn't count here.")
p.o("O21", quote="This result underlines the importance", loc="p.16", cat="Frameworks & critical elements", basis="Inferred",
    why="O21: Doherty et al. (2014) is cited to justify single variables (e.g. volunteer commitment 'as a critical element'), but the critical elements are not used to code or measure the data, so No (codebook O21, as paper 3).")
p.o("O22", quote="To analyse RQ2, three fractional logistic regression models are applied.", loc="p.12")
p.o("O23", quote="The first is used to give an overview of the sample characteristics, the included variables, and to answer", loc="p.12",
    why="O23: descriptive statistics answer RQ1, and correlations between the three dependent variables are reported (p.13).")
p.o("O23b", quote="A correlation analysis between the three dependent variables further shows a positive", loc="p.13")

D = "Binary / dummy"; R = "Ratio / percentage / share"
p.v(1, quote="Estimated probability of facing existential threats through the COVID-19 pandemic regarding the", loc="p.9")
p.v(2, quote="Estimated probability of facing existential threats through the COVID-19 pandemic regarding", loc="p.9", measure=R,
    definition="Estimated probability of facing existential threats through the COVID-19 pandemic regarding retaining/recruiting volunteers within the next 12 months",
    why="DEFINITION completed from Table 1. MEASURE: a 0–100 percentage, like covid_finances.")
p.v(3, quote="retaining/recruiting members within the next 12 months", loc="p.9", measure=R,
    definition="Estimated probability of facing existential threats through the COVID-19 pandemic regarding retaining/recruiting members within the next 12 months",
    why="DEFINITION completed from Table 1. MEASURE: a 0–100 percentage.")
p.v(4, quote="This variable was calculated by dividing the total number of volunteers", loc="p.10")
p.v(5, quote="the variable was recoded into a dummy variable, reflecting whether the club has", loc="p.10", measure=D,
    why="MEASURE: the 5-point problem item was recoded into a dummy (1 = big/very big problem).")
p.v(6, quote="Club has paid employees (1 = yes)", loc="p.9")
p.v(7, quote="Problem with member identification with the club (1 = big/very big)", loc="p.9")
p.v(8, quote="Share of members who participated in social events of the club in 2019 (in %)", loc="p.9")
p.v(9, quote="the index was subtracted from 1 to obtain revenue diversification", loc="p.10",
    definition="Revenue diversification across 30 income sources: 1 minus the Herfindahl index (0 = perfect revenue concentration; 1 = perfect revenue diversification)",
    why="DEFINITION added from the variables section.")
p.v(10, quote="the total amount of revenue was divided by the total number of members (revenue_pc)", loc="p.10")
p.v(11, quote="meaning that total revenues reached or exceeded total expenditure", loc="p.10")
p.v(12, quote="Sum of club’s assets per member end of 2019 (in €)", loc="p.9")
p.v(13, quote="Sum of club’s liabilities per member end of 2019 (in €)", loc="p.9")
p.v(14, quote="the total number of collaboration partners was calculated", loc="p.10", measure="Count / amount",
    why="MEASURE: a count of partner types (0–13), not a ratio.")
p.v(15, quote="Problem with political and administrative support (1 = big/very big)", loc="p.9",
    why="Dimension follows the authors: they place political and administrative support in relationship and network capacity.")
p.v(16, quote="Our club communicates regularly with our members (1 = agree/totally agree)", loc="p.9")
p.v(17, quote="Share of members that took part in the club’s annual meeting in 2019 (in %)", loc="p.9")
p.v(18, quote="Club is in possession of its own sports facilities (1 = yes)", loc="p.9")
p.v(19, quote="Club uses public sports facilities (1 = yes)", loc="p.9")
p.v(20, quote="Therefore, a variable reflecting", loc="p.11", why="Dimension follows the authors: multi-sport is placed in infrastructure and process (internal processes).")
p.v(21, quote="Problem with the organization of division of labor and responsibilities within the club (1 =", loc="p.9")
p.v(22, quote="lacks the necessary resources (time, personnel, money) to drive digitization forward", loc="p.11", measure=D,
    why="MEASURE: 5-point item recoded into a dummy (applies / applies completely).")
p.v(23, quote="due to the COVID-19 pandemic, our club had digital substitutes for members", loc="p.11", measure=D,
    why="MEASURE: 5-point item recoded into a dummy.")
p.v(24, quote="Our club sees itself as a solidarity community (1 = agree/strongly agree)", loc="p.9", why="Culture → Infrastructure and Process (codebook I4); the authors treat culture as structural capacity.")
p.v(25, quote="Our club sees itself as a service provider (1 = agree/strongly agree)", loc="p.9")
p.v(26, quote="Our club attaches importance to the cultivation of tradition (1 = agree/strongly agree)", loc="p.9")
p.v(27, quote="Our club attaches importance to community (1 = agree/strongly agree)", loc="p.9")
p.v(28, quote="Our club is involved in competitive sports (1 = agree/strongly agree)", loc="p.9")
p.v(29, quote="Our club is involved in children’s and youth sports (1 = agree/strongly agree)", loc="p.9")
p.v(30, quote="This variable reflects the proportion of health-related", loc="p.11")
p.v(31, quote="Club generates revenues from course offers (1 = yes)", loc="p.9")
p.v(32, quote="Problem with the clarity about strategy and future development of the club", loc="p.9")
p.v(33, quote="Total number of members in the club", loc="p.9")
p.v(34, quote="Urbanization is considered by inhabitant density at the clubs’ location (inhsqkm)", loc="p.11", dim="External", measure=R, status="Decision needed", basis="Inferred",
    why="DIMENSION (judgement): the authors use density as urbanisation and expect urban clubs to be hit harder by the second COVID wave, i.e. an environmental factor (§1.2: 'community size or urbanisation as context'), as paper 25's community size (External). Keep 'Other' if you treat it only as a structural control. MEASURE: inhabitants per km², a ratio rather than 'Not stated'.")
p.v(35, quote="20 most often sports in the sample plus 5 representing contact and outdoor sports (football,", loc="p.9", measure=D,
    why="MEASURE: one dummy per sport.")
p.v(36, quote="16 federal states of Germany (reference category: Bavaria)", loc="p.9", measure=D, why="MEASURE: state dummies (reference: Bavaria).")
p.v(37, quote="Club participated in the survey during the 2nd lockdown (1 = yes)", loc="p.9")

p.lim("Lim", 1, quote="First, the study uses cross-sectional data. Thus,", loc="p.20")
p.lim("Lim", 2, quote="the dependent variables reflect subjective perceptions about potential existential threats in the future", loc="p.20")
p.lim("Lim", 3, quote="Such a change happened during the survey when the second lockdown was decided", loc="p.20")
p.lim("Lim", 4, quote="it is unclear if the perceptions about potential problems measured in winter 2020 will actually result in real problems", loc="p.20")
p.lim("FR", 1, quote="investigating the impact of the COVID-19 pandemic on sports clubs using objective measures and longitudinal data", loc="p.20")
p.lim("FR", 2, quote="real changes in membership numbers, volunteers, employees, revenues and expenses of sports clubs need to be examined", loc="p.20")
p.lim("FR", 3, quote="received support during the crisis (e.g., financial aid or consultancy by public institutions or sports associations)", loc="p.21")
p.lim("FR", 4, quote="implemented measures as reactions to the crisis", loc="p.21")
p.lim("FR", 5, quote="whether clubs that were already better positioned digitally before the pandemic were better able to cope with the crisis", loc="p.21")
p.lim_new("FR", "Examine clubs' readiness to adapt and change in crises so that they become more resilient to unexpected external shocks",
          quote="it is necessary to further examine sports clubs’ readiness to adapt and potentially change in situations of crises", loc="p.20",
          why="Stated in the implications section (5.1), not the limitations section, but it is a call for further research.")
p.save()
