import sys; sys.path.insert(0, "tools")
from evidence_writer import Paper
p = Paper(24)
B = "Bibliographic"; S = "Sample & setting"; F = "Frameworks & critical elements"
p.o("O2", quote="Hanne Vandermeerschen1", loc="p.307", cat=B, why="O2: five authors, first author Vandermeerschen, so 'et al.'.")
p.o("O3", quote="DOI 10.1007/s11266-016-9799-8", loc="p.307", cat=B)
p.o("O4", quote="Voluntas (2017) 28:307–334", loc="p.307", cat=B, why="O4: issue year 2017 (published online 13 October 2016).")
p.o("O5", quote="Voluntas (2017) 28:307–334", loc="p.307", cat=B)
p.o("O6", quote="Data are based on a survey among 580 nonproﬁt sports", loc="p.307", cat=S)
p.o("O7", quote="Type of sports practice", loc="p.320", cat=S, basis="Inferred", why="O7: a stratified sample of all sports clubs in 30 municipalities across Flanders, so multi-sport.")
p.o("O8", quote="no administrative data available providing an overview of all", loc="p.317", cat=S, basis="Inferred", why="O8: sports are not named or reported, so 'Not specified'.")
p.o("O9", quote="For the second research question we rely on multivariate logistic regression", loc="p.318")
p.o("O10", quote="For the current study, only the data from 2012", loc="p.316", why="O10: the 2012 wave of the panel only, so cross-sectional.")
p.o("O11", quote="The 2012 survey", loc="p.316")
p.o("O12", quote="which was held online. However, paper questionnaires were available", loc="p.317")
p.o("O13", quote="In total, the sample consists of 580 sports clubs", loc="p.317", cat=S, why="O13: 580 clubs (the regression uses 217 with complete data; the descriptives use 414–525).")
p.o("O14", quote="In 81 % of the cases, the survey", loc="p.317", cat=S, why="O14: one representative questionnaire per club, so blank.")
p.o("O15", quote="Concerning human resources capacity, ‘volunteers’ are people who take an active", loc="p.319", cat="Human Resources Capacity")
p.o("O16", quote="Yearly revenue of the club", loc="p.319", cat="Financial Capacity")
p.o("O17", quote="Here, we focus on the availability of sufﬁcient accommodation.", loc="p.319", cat="Infrastructure and Process Capacity")
p.o("O18", quote="Lastly, the presence or absence of a policy plan", loc="p.319", cat="Planning and Development Capacity")
p.o("O19", quote="partnership with local sports authorities, because of the central role of the latter", loc="p.319", cat="Relationship and Network Capacity")
p.o("O20", quote="Resource dependence is included in the analysis by the percentage of total annual", loc="p.319", cat="External", basis="Inferred",
    why="O20: the extra predictors are resource dependence (share of revenue from local subsidies), members' social composition and type of sport practice; none is an environmental factor in the community, so FALSE. The policy context (Sport-for-All decree) is described but not analysed. See the V11 dimension decision: if you code resource dependence as External, change this to TRUE.")
p.o("O21", quote="Organisational capacity is to", loc="p.314", cat=F, why="O21: Doherty et al. (2014) is cited only for the definition of capacity and the fit of Hall's framework; critical elements are not used, so No.")
p.o("O22", quote="a binary logistic regression has", loc="p.323", why="O22: four binary logistic regressions (models 1–4); multilevel modelling was tested but dropped (ICC near zero).")
p.o("O23", quote="their role with regard to broader social goals such as social inclusion, and how they", loc="p.317", sug="Descriptive statistics; Correlation / bivariate tests",
    why="O23: RQ1 is answered with descriptive analysis (Tables 4 and 5), which is missing; bivariate analyses precede the regression (Table 6).")
p.o("O23b", quote="Table 6 presents the results", loc="p.323")

C = "Categorical / ordinal bands"; D = "Binary / dummy"; L = "Likert / rating scale"
p.v(1, quote="The variable has value 0 when no efforts are mentioned, 1 when efforts are", loc="p.318")
p.v(2, quote="Table 8 presents the results of the regression analyses for", loc="p.326")
p.v(3, quote="Financial capacity: yearly revenue", loc="p.320", definition="Yearly revenue of the club: <2500 euro (ref.); 2500–12,499 euro; >12,500 euro", why="DEFINITION added from Table 3.")
p.v(4, quote="HR capacity: board members", loc="p.320", definition="Whether the club has sufficient board members (not sufficient = ref.)", why="DEFINITION added from Table 3.")
p.v(5, quote="HR capacity: trainers", loc="p.320", definition="Whether the club has sufficient trainers (not sufficient = ref.)", why="DEFINITION added from Table 3.")
p.v(6, quote="HR capacity: volunteers", loc="p.320", definition="Sufficiency of volunteers (people refereeing, maintaining infrastructure or material, serving in the cafeteria, paramedical staff): not sufficient (ref.); sufficient but club keeps searching; sufficient, club does not keep searching",
    why="DEFINITION: the authors' description of 'volunteers' (p.319) added.")
p.v(7, quote="HR capacity: total amount of members", loc="p.320", definition="Total number of members: 100 or less (ref.); 101–249; 250 or more", why="DEFINITION added from Table 3. Dimension follows the authors (Table 2 places members under HR).")
p.v(8, quote="External relationships: cooperation with local sports authorities", loc="p.320", definition="Presence or absence of a partnership with local sports authorities (no = ref.)", why="DEFINITION added.")
p.v(9, quote="Infrastructure and process: ‘the club has sufﬁcient accommodation at its disposal’", loc="p.320",
    definition="'The club has sufficient accommodation at its disposal': disagree (ref.); neutral; agree", why="DEFINITION added from Table 3.")
p.v(10, quote="Planning and development: does the club have a policy plan?", loc="p.320",
    definition="Whether the club has a policy plan containing its strategic and operational goals (no = ref.)", why="DEFINITION added.")
p.v(11, quote="Resource dependence: % of revenues from local subsidies", loc="p.320", dim="External", status="Decision needed", basis="Inferred",
    definition="Percentage of total annual revenues coming from subsidies from the local sports authority: none (ref.); 1–20%; more than 20%",
    why="DEFINITION corrected: the 1–20% category was missing. DIMENSION (judgement): the authors keep resource dependence separate from capacity and frame it as dependence on an external resource provider (local government; resource dependence theory), which could be External. It is also a revenue-structure measure (cf. revenue diversification = Financial). Keep = Other.")
p.v(12, quote="Underprivileged people among members", loc="p.320", definition="Presence of underprivileged people among the members, according to the club representative (no = ref.)", why="DEFINITION added.")
p.v(13, quote="Type of sports practice", loc="p.320", definition="Sports practice offered: recreational (ref.); competitive; both", why="DEFINITION added.")
p.v_new({"I3": "Descriptive only", "I4": "Other", "I5": "Perceived task of the club to encourage diversity",
         "I6": "Agreement that 'it is the task of a sports club to encourage diversity among the members and to try to accomplish that disadvantaged groups in society also take part in the club', 1 (totally disagree) to 5 (totally agree)", "I7": L},
        quote="agreed with the following statement: ‘it is the task of a sports club to encourage", loc="p.317", why="RQ1 descriptive measure; not in the sheet.")
p.v_new({"I3": "Descriptive only", "I4": "Other", "I5": "Everybody is welcome at the club",
         "I6": "Agreement that 'everybody is welcome at our club, regardless of a person's social, cultural or ethnic background', 1 to 5", "I7": L},
        quote="everybody is welcome at our club, regardless of a person’s social, cultural or ethnic", loc="p.321", why="RQ1 descriptive measure; not in the sheet.")
p.v_new({"I3": "Descriptive only", "I4": "Other", "I5": "Structural anchoring of diversity policy",
         "I6": "Additional attention to diversity/inclusion; someone designated responsible within/outside the board; mentioned in the policy plan; specific actions; separate budget", "I7": D},
        quote="Table 4 Structural anchoring of diversity policy in the club", loc="p.321", why="RQ1 descriptive items (Table 4); not in the sheet.")
p.v_new({"I3": "Descriptive only", "I4": "Other", "I5": "Concrete efforts by target group",
         "I6": "Promotion, lowering financial barriers, lowering social/cultural barriers, facilitating integration and a specific sports offer, for people in poverty, people with a mental or physical/sensory disability, people with a different ethnic-cultural background and elderly people", "I7": D},
        quote="Table 5 Concrete efforts (% yes) of sports clubs regarding diversity and social inclusion", loc="p.322", why="RQ1 descriptive items (Table 5) for all target groups; the sheet only has the poverty outcomes (V1, V2).")

p.lim("Lim", 1, quote="First, the large number of missing values on the dependent variable (36 %) may have inﬂuenced the results", loc="p.330")
p.lim("Lim", 2, quote="Second, socially desirable responding may have had an impact on the results as well", loc="p.330",
      sug="Socially desirable responding may have affected the results",
      why="The limitations paragraph does not mention self-reporting by club representatives or external checking; that part of the wording is not stated there.")
p.lim("Lim", 3, quote="Third, as this study is explorative, it is possible that some important determinants were not included in this study", loc="p.330")
p.lim("Lim", 4, quote="no information on ‘organisational culture’ could be included in the analysis. The same holds for the proﬁle of volunteers and board members", loc="p.330")
p.lim("Lim", 5, quote="The results of this study were not fully conclusive with regard to the impact of the number of volunteers", loc="p.330",
      sug="Results not conclusive for the effect of the number of volunteers and of partnerships (financial and otherwise) with local sports authorities",
      why="Stated in the limitations paragraph (p.330). The 'lack of statistical power, 217 cases' explanation comes from the results (p.326), not from where the authors discuss limitations.")
p.lim("FR", 1, quote="To investigate the impact of a club’s culture, qualitative research is more suitable", loc="p.330",
      sug="Examine the impact of club culture, preferably with qualitative research",
      why="The limitations paragraph does not give 'culture of similarity vs. diversity' as an example.")
p.lim("FR", 2, quote="The same holds for the proﬁle of volunteers and board members. Further research is needed to offer additional clariﬁcation in this regard", loc="p.330",
      sug="Further research on organisational culture and on the profile of volunteers and board members",
      why="The paragraph asks for further clarification on culture and on the profile of volunteers and board members; 'motivation and capacities' and 'predictors of inclusionary efforts' are not stated.")
p.lim("FR", 3, quote="Further research is needed to corroborate (or contradict) the ﬁndings of this study in this regard", loc="p.330")
p.save()
