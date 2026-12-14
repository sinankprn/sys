import sys; sys.path.insert(0, "tools")
from evidence_writer import Paper
p = Paper(18)
B = "Bibliographic"; S = "Sample & setting"; F = "Frameworks & critical elements"
p.o("O2", quote="Bettina Rulofs", loc="p.1", cat=B, why="O2: five authors, first author Rulofs, so 'et al.'.")
p.o("O3", quote="DOI:10.1111/chso.12322", loc="p.1", cat=B)
p.o("O4", quote="CHILDREN & SOCIETY VOLUME 33, (2019) pp. 270–285", loc="p.1", cat=B)
p.o("O5", quote="CHILDREN & SOCIETY VOLUME 33, (2019) pp. 270–285", loc="p.1", cat=B)
p.o("O6", quote="The research context of this study is Germany", loc="p.6", cat=S)
p.o("O7", quote="Club offers more than one type of sport (1 = yes)", loc="p.7", cat=S, basis="Inferred", why="O7: national sample of all VSCs, with single- and multi-sport clubs.")
p.o("O8", quote="sport dummies of the 20 most practiced sports in the sample are included", loc="p.9", cat=S, basis="Inferred", why="O8: 'sport dummies of the 20 most practiced sports' are included but not named, so 'Not specified'.")
p.o("O9", quote="The empirical analyses consist of descriptive statistics and three regression models (OLS).", loc="p.9")
p.o("O10", quote="The present study used only data", loc="p.6", why="O10: one wave (the sixth) of the panel, so cross-sectional.")
p.o("O11", quote="The present study used only data", loc="p.6")
p.o("O12", quote="The data were collected in autumn 2015 via an online survey.", loc="p.6")
p.o("O13", quote="the number of cases for the present study amounted to n = 8571", loc="p.6", cat=S)
p.o("O14", quote="Questionnaires were ﬁlled in by representatives of each club.", loc="p.6", cat=S, why="O14: one representative per club, so blank.")
p.o("O15", quote="resource capacity is operationalised by a set of different variables", loc="p.6", cat="Human Resources Capacity")
p.o("O16", quote="Clubs’ ﬁnancial capacity is measured by the perceived severity of their ﬁnancial problems", loc="p.8", cat="Financial Capacity")
p.o("O17", quote="With regard to infrastructure, the dummy variable own_fac", loc="p.8", cat="Infrastructure and Process Capacity")
p.o("O18", quote="A club’s planning capacity is determined by three variables.", loc="p.8", cat="Planning and Development Capacity")
p.o("O19", quote="The network capacity, operationalised as clubs being accredited", loc="p.12", cat="Relationship and Network Capacity", sug="TRUE",
    why="O19: the authors explicitly operationalise network capacity as recognition in the free youth welfare system (youthaid, p.5 and p.12), so TRUE. See I-V10.")
p.o("O20", quote="as there might be differences", loc="p.9", cat="External", status="Decision needed", basis="Inferred",
    why="O20 (judgement): no variable is framed as external by the authors. The only environmental variables are controls: community size and federal-state dummies (differences in rules and regulations). TRUE holds only if you code community size (I-V22) as External, as paper 25; otherwise set FALSE with Edit.")
p.o("O21", quote="Mountjoy and others (2015) identiﬁed key pillars", loc="p.4", cat=F, basis="Inferred",
    why="O21: Doherty et al.'s critical elements are not cited or used; No.")
p.o("O22", quote="The empirical analyses consist of descriptive statistics and three regression models (OLS).", loc="p.9")
p.o("O23", quote="The empirical analyses consist of descriptive statistics and three regression models (OLS).", loc="p.9", sug="Descriptive statistics",
    why="O23: descriptive statistics are stated as part of the analysis (Tables 1–4). Breusch–Pagan and VIF are model diagnostics, so they are not listed.")

D = "Binary / dummy"; K = "Composite index / factor"; Cat = "Categorical / ordinal bands"
p.v(1, quote="This factor is a unidimensional construct calculated from four items", loc="p.6", measure=K,
    definition="Factor of four 5-point items (1 = does not apply at all; 5 = applies completely): prevention of sexual violence is a relevant topic; profound knowledge; active engagement; open discussion (alpha 0.879)",
    why="MEASURE: a retrieved factor from four items, like the club-type factors (Composite index / factor), not a single Likert item. Also an explanatory variable in Model 3. DEFINITION adds the scale and alpha.")
p.v(2, quote="Respondents were asked to indicate which of a list of 14", loc="p.6",
    definition="Number of prevention measures installed, out of a list of 14 (range 0–14)", why="DEFINITION adds the list size (Table 4).")
p.v(3, quote="First, the models integrate", loc="p.6", definition="Number of members in five categories (<101, 101–300, 301–1000, 1001–2000, >2500; reference <101)",
    why="DEFINITION adds the bands from Table 1. Dimension follows the authors (members are human resources).")
p.v(4, quote="Share of children and youth (<19) relative to all", loc="p.7")
p.v(5, quote="Club has squad athletes (1 = yes)", loc="p.7")
p.v(6, quote="Share of volunteers relative to all members (in %)", loc="p.7")
p.v(7, quote="Club has a paid manager (1 = yes)", loc="p.7")
p.v(8, quote="Share of women on the board (in %)", loc="p.7")
p.v(9, quote="Financial situation of the club (1 = no problem,", loc="p.7")
p.v(10, quote="network capacity is reﬂected", loc="p.5", dim="Relationship and Network Capacity",
    why="DIMENSION: the authors explicitly treat youthaid as network capacity ('network capacity is reflected by a club's accreditation as an organisation within the youth welfare system'; again on p.12).")
p.v(11, quote="Club possesses its own sport facilities (1 = yes)", loc="p.7")
p.v(12, quote="Club offers more than one type of sport (1 = yes)", loc="p.7", why="Dimension follows the authors: listed under structural capacity (professionalisation).")
p.v(13, quote="Our club is highly engaged in the promotion of young talents", loc="p.10",
    definition="Club-type factor youth and elite sport (alpha 0.757): promotion of young talents, youth work, pride in competitive success, getting adolescents off the streets (1–5)", why="DEFINITION adds the Table 5 items.")
p.v(14, quote="Our club offers sports for older people", loc="p.10",
    definition="Club-type factor diversity (alpha 0.719): sports for older people, families and disabled people, for as many groups as possible, equal participation of girls/women and boys/men (1–5)", why="DEFINITION adds the Table 5 items. Named 'variety' in Table 6.")
p.v(15, quote="Our club offers sports for people with a low income", loc="p.10",
    definition="Club-type factor cheap and integrative (alpha 0.726): sports for people with a low income and with a migration background, inexpensive opportunity to practise sports (1–5)", why="DEFINITION adds the Table 5 items.")
p.v(16, quote="Our club especially cares about the quality of the sports supply", loc="p.10",
    definition="Club-type factor service orientation (alpha 0.667): quality of sports supply, strategic concept, qualified coaches, health sports, service provider (1–5)", why="DEFINITION adds the Table 5 items.")
p.v(17, quote="Our club places high value on companionship and conviviality", loc="p.10",
    definition="Club-type factor tradition (alpha 0.574): companionship and conviviality, tradition, should stay the way it is, run only by volunteers, non-sports programmes (1–5)", why="DEFINITION adds the Table 5 items.")
p.v(18, quote="Club engages in long-term planning (1 = completely", loc="p.7")
p.v(19, quote="Club has a strategy for the recruitment and binding", loc="p.7")
p.v(20, quote="Club has a person responsible for the recruitment", loc="p.7")
p.v(21, quote="Age of the club (counting from 2016)", loc="p.7")
p.v(22, quote="<20 000 inhabitants", loc="p.7", dim="External", status="Decision needed", basis="Inferred",
    definition="Size of the community in four categories (<20,000; 20,001–100,000; 100,001–500,000; >500,000 inhabitants; reference <20,000)",
    why="DIMENSION (judgement): community size is a context factor; paper 25 (reviewed) codes it as External. Keep 'Other' if you treat it only as a control; then O20 should be FALSE. DEFINITION adds the bands.")
p.v(23, quote="sport dummies of the 20 most practiced sports in the sample are included", loc="p.9", measure=D,
    definition="Dummies for the 20 most practised sports in the sample", why="DEFINITION and MEASURE added.")
p.v(24, quote="the models control for the federal state", loc="p.9", measure=D,
    definition="Federal state dummies (16 states), for differences in rules and regulations on prevention measures", why="DEFINITION and MEASURE added.")

# Limitations: no dedicated section; the only explicit limitation is at the end of the discussion (p.13).
# No explicit call for future research anywhere. Nothing inferred (CODEBOOK L5).
p.lim("Lim", 1, quote="This reduction in sample size might lead to a selection bias", loc="p.6", status="Remove",
      why="Not stated where the authors discuss limitations/future research (no dedicated section; the discussion's limitation statement, p.13); taken from the method (data collection, p.6).")
p.lim("Lim", 2, quote="this methodological approach must consider that the desired outcome of the protection of children in VSCs cannot be measured directly", loc="p.6", status="Remove",
      why="Not stated where the authors discuss limitations/future research (no dedicated section; the discussion's limitation statement, p.13); taken from the method (measures, p.6).")
p.lim("Lim", 3, quote="This study is limited to Germany, and the results may not be generalisable to other countries", loc="p.13")
p.lim("FR", 1, quote="this study shows that there is a strong need to monitor the dissemination of policy", loc="p.13", status="Remove",
      why="Not stated where the authors discuss limitations/future research (no dedicated section; the discussion's limitation statement, p.13); a conclusion about policy practice, not a call for future research.")
p.lim("FR", 2, quote="further efforts are needed to fully activate VSCs to prevent sexual violence and safeguard children", loc="p.13", status="Remove",
      why="Not stated where the authors discuss limitations/future research (no dedicated section; the discussion's limitation statement, p.13); a recommendation for organised sport, not a call for future research.")
p.lim("FR", 3, quote="help officers in sport governing bodies responsible for child protection to specifically target traditional clubs", loc="p.13", status="Remove",
      why="Not stated where the authors discuss limitations/future research (no dedicated section; the discussion's limitation statement, p.13); a practical recommendation for governing bodies, not future research.")
p.lim("FR", 4, quote="this finding might raise the question of what kinds of competencies female leaders add to a club's capacity", loc="p.13", status="Remove",
      why="Not stated where the authors discuss limitations/future research (no dedicated section; the discussion's limitation statement, p.13); an interpretation of a result that 'might raise the question'; the authors do not call for research on it.")
p.lim("FR", 5, quote="the present study can provide guidance to help other nations, particularly those whose national sports systems include VSCs", loc="p.13", status="Remove",
      why="Not stated where the authors discuss limitations/future research (no dedicated section; the discussion's limitation statement, p.13); a statement about the study's usefulness to other nations, not a call for future research.")
p.save()
