import sys; sys.path.insert(0, "tools")
from evidence_writer import Paper
p = Paper(9)
B = "Bibliographic"; S = "Sample & setting"; F = "Frameworks & critical elements"
p.o("O2", quote="Clare Hanlon, Patti Millar, Alison Doherty & Melinda Craike (2022)", loc="p.1", cat=B)
p.o("O3", quote="https://doi.org/10.1080/01490400.2019.1686445", loc="p.1", cat=B)
p.o("O4", quote="2022, VOL. 44, NO. 7, 827–846", loc="p.1", cat=B, why="O4: issue year 2022 (published online 8 Nov 2019); the issue year is used as for the other papers.")
p.o("O5", quote="Building Capacity of Community Sport Clubs to Increase Female Participation, Leisure Sciences, 44:7", loc="p.1", cat=B)
p.o("O6", quote="The current research focuses on a local government, Moreland City Council", loc="p.5", cat=S)
p.o("O7", quote="A profile of the 20 clubs representing 11 sports", loc="p.7", cat=S)
p.o("O8", quote="A profile of the 20 clubs representing 11 sports", loc="p.7", cat=S, why="O8: 11 sports, but they are not named (tennis, soccer and cycling are only examples of clubs covered by the policy), so 'Not specified'.")
p.o("O9", quote="Descriptive statistics (frequencies, mean, SD) were used in the analyses", loc="p.7", why="O9: open-ended answers are only summarised as examples, with no qualitative analysis method, so Quantitative.")
p.o("O10", quote="In 2017 the online questionnaire was open for two", loc="p.6")
p.o("O11", quote="All 82 sporting clubs in the Council region were invited to complete an online", loc="p.6")
p.o("O12", quote="which was created via the online software Qualtrics Survey", loc="p.6")
p.o("O13", quote="Twenty surveys remained in the dataset after", loc="p.7", cat=S, why="O13: 20 clubs out of 82 invited (24% response rate).")
p.o("O14", quote="two people from the same club completed the survey", loc="p.7", cat=S, why="O14: one manager answered per club, so blank.")
p.o("O15", quote="Human resources (e.g., sufficient number of volunteers,", loc="p.9", cat="Human Resources Capacity")
p.o("O16", quote="Finances (e.g., stable revenue, stable expenses, access to a", loc="p.9", cat="Financial Capacity")
p.o("O17", quote="Infrastructure (e.g., written policies and procedures,", loc="p.9", cat="Infrastructure and Process Capacity")
p.o("O18", quote="Planning and development (e.g., strategic vision, new", loc="p.9", cat="Planning and Development Capacity")
p.o("O19", quote="Relationships with external partners (e.g., communication", loc="p.9", cat="Relationship and Network Capacity")
p.o("O20", quote="According to respondents, 95% (n", loc="p.8", cat="External", basis="Inferred",
    why="O20: the external force (the Council's gender-equity policy) is measured directly (awareness and action on the Policy), and respondents' external factors (competitor clubs, facilities, funding) are reported (p.11). Both are reported separately from the five capacities.")
p.o("O21", quote="more specifically its framing in the community sport context (Doherty et al., 2014)", loc="p.4", cat=F,
    why="O21: the capacity items use Doherty et al.'s critical elements as prompts (e.g. sufficient number of volunteers, stable revenue, dependable partners, Table 3).")
p.o("O22", quote="Descriptive statistics (frequencies, mean, SD) were used in the analyses", loc="p.7", why="O22: no statistical model.")
p.o("O23", quote="Further, bivariate correlation", loc="p.7")

L = "Likert / rating scale"
caps = {1: ("Human resources (e.g., sufficient number of volunteers,", "Capacity to implement initiatives for female players and for female leaders, in terms of human resources (e.g., sufficient number of volunteers, enthusiastic volunteers, knowledgeable volunteers, experienced volunteers, common focus among volunteers)"),
        2: ("Finances (e.g., stable revenue, stable expenses, access to a", "Capacity to implement initiatives for female players and for female leaders, in terms of finances (e.g., stable revenue, stable expenses, access to a variety of funding sources, balanced budget, sufficient funds, contingency funds)"),
        3: ("Relationships with external partners (e.g., communication", "Capacity to implement initiatives for female players and for female leaders, in terms of relationships with external partners (e.g., communication with partners, dependable partners, flexible partners, reasonable demands from partnership, give and take relationships)"),
        4: ("Infrastructure (e.g., written policies and procedures,", "Capacity to implement initiatives for female players and for female leaders, in terms of infrastructure (e.g., written policies and procedures, communication within club and between members, access to facilities, quality facilities)"),
        5: ("Planning and development (e.g., strategic vision, new", "Capacity to implement initiatives for female players and for female leaders, in terms of planning and development (e.g., strategic vision, new ideas are introduced, strategy for the future, committed to long term plans)")}
for n, (q, d) in caps.items():
    p.v(n, quote=q, loc="p.9", definition=d,
        why="DEFINITION: the Table 3 item wording, rated separately for players and for leaders on a 1 (not at all) to 5 (to a great extent) scale. Role: correlations only, no model or group test, so Descriptive only.")
p.v(6, quote="Congruence (Capacity building strategies fit with current plans, systems)", loc="p.10",
    definition="Congruence: capacity building strategies fit with current plans and systems (rated for players and for leaders), 1 (strongly disagree) to 7 (strongly agree)",
    why="DEFINITION from Table 4.")
p.v(7, quote="Organizational readiness (Members were committed, motivated)", loc="p.10",
    definition="Organisational readiness: members were committed and motivated (rated for players and for leaders), 1 to 7", why="DEFINITION from Table 4.")
p.v(8, quote="Existing capacity to build/sustain (Club has existing assets)", loc="p.10",
    definition="Existing capacity to build/sustain: the club has existing assets (rated for players and for leaders), 1 to 7", why="DEFINITION from Table 4.")
p.v(9, quote="Club’s needs/gaps regarding the capacity to implement female player", loc="p.10",
    definition="Club's needs/gaps regarding the capacity to implement female player (and leader) initiatives were met; 1 (strongly disagree) to 7 (strongly agree)",
    why="DEFINITION added from Table 5 (scale a).")
p.v(10, quote="Initiatives incorporated by the club to recruit and retain females as", loc="p.10",
    definition="Initiatives incorporated by the club to recruit and retain females as players (and as leaders) are sustainable; 1 (not at all) to 5 (to a great extent)", why="DEFINITION added from Table 5 (scale b).")
p.v(11, quote="Initiatives will result in long-term changes, in the number of female", loc="p.10",
    definition="Initiatives will result in long-term changes in the number of female players (and leaders) at the club; 1 (not at all) to 5 (to a great extent)", why="DEFINITION added from Table 5 (scale b).")
p.v(12, quote="Importance of encouraging females in the cluba", loc="p.8",
    definition="Importance of encouraging females in the club as players and as leaders; 1 (very unimportant) to 5 (very important)", why="DEFINITION added from Table 2.")
p.v(13, quote="There are benefits to the club in attracting femalesb", loc="p.8",
    definition="There are benefits to the club in attracting females (as players and leaders); 1 (strongly disagree) to 7 (strongly agree)", why="DEFINITION added from Table 2.")
p.v(14, quote="There are benefits to the club in maintaining the involvement of femalesb", loc="p.8",
    definition="There are benefits to the club in maintaining the involvement of females (as players and leaders); 1 to 7", why="DEFINITION added from Table 2.")
p.v(15, quote="Club engagement in encouraging females in the clubc", loc="p.8",
    definition="Extent to which the club encourages females in the club (as players and leaders); 1 (not at all) to 5 (to a great extent)", why="DEFINITION added from Table 2.")
p.v(16, quote="had acted as a result of the policy, 40% (n", loc="p.8",
    definition="Aware of the Council Policy (yes/no); action taken as a result of the Policy (acted, in progress, no action)", why="DEFINITION added from the results text.")
p.v(17, quote="The clubs ranged in size from 50 to 1000 members", loc="p.7", definition="Number of current club members", why="DEFINITION added (Table 1: current club members).")
p.v(18, quote="Number of female teams", loc="p.7")
p.v(19, quote="Number of junior female players", loc="p.7")
p.v(20, quote="Number of female coaches", loc="p.7")
p.v_new({"I3": "Descriptive only", "I4": "Other", "I5": "Change in participation numbers over the past four years",
         "I6": "Slight increase, no change or fluctuating participation numbers over the past four years, particularly of girls and women", "I7": "Categorical / ordinal bands"},
        quote="One-third of clubs (35%, n", loc="p.8", basis="Inferred", why="Reported as a club characteristic but not in the sheet.")
p.v_new({"I3": "Descriptive only", "I4": "Other", "I5": "Engagement in capacity building",
         "I6": "Whether the club engaged in capacity building to implement initiatives for female players and for female leaders", "I7": "Binary / dummy"},
        quote="of clubs were reported to have engaged", loc="p.9", basis="Inferred", why="Stage of the capacity building process measured (80% for players, 75% for leaders); not in the sheet. 'Don't add' if you count it as an outcome rather than an indicator.")
p.v_new({"I3": "Descriptive only", "I4": "Other", "I5": "Origin of the most meaningful initiative",
         "I6": "Whether the most meaningful initiative to increase female players/leaders originated from the club or from an external source (Council, State Sport Association)", "I7": "Categorical / ordinal bands"},
        quote="originated from their club rather than from an external source", loc="p.8", basis="Inferred", why="Measured for the 16 clubs responding to the Policy; not in the sheet. Optional.")

# Limitations: only from the limitations paragraph in the discussion ("While the findings are enlightening, there are some limitations", p.842, PDF p.16)
p.lim("Lim", 1, quote="Broad conceptualizations of capacity and readiness to build were used in the current study", loc="p.16",
      sug="Broad conceptualisations of capacity and readiness to build were used",
      why="The limitations paragraph says only that broad conceptualisations were used; 'a single item per dimension' is not stated there.")
p.lim("Lim", 2, quote="The sample was limited to survey data from 20 sport clubs", loc="p.16",
      sug="Small sample: survey data from only 20 sport clubs, too few for statistical comparisons",
      why="The paragraph names the 20-club sample and says a larger sample is required to enable statistical comparisons; it does not mention the correlation results.")
p.lim("Lim", 3, quote="interpreted with caution", loc="p.11", status="Remove",
      why="Not stated where the authors discuss limitations/future research (limitations paragraph, p.842); taken from the results (correlations).")
p.lim("FR", 1, quote="there is merit in the investigation of more nuanced indicators of these concepts", loc="p.16")
p.lim("FR", 2, quote="Further, an exploratory approach may uncover additional and alternative aspects of capacity and readiness to build capacity", loc="p.16")
p.lim("FR", 3, quote="more indepth, as well as longitudinal, investigation of the capacity building process in specific cases", loc="p.16")
p.lim("FR", 4, quote="readiness and efforts to address other social inequities and in other leisure activity-based", loc="p.16")
p.lim("FR", 5, quote="future research may also identify the year clubs were founded to determine if capacity and readiness", loc="p.16")
p.lim("FR", 6, quote="is there a significant difference between capacity needs for implementing initiatives to increase girls and women", loc="p.16")
p.lim("FR", 7, quote="future research should seek to further understand the capacity dynamics associated with initiatives", loc="p.16")
p.lim_new("FR", "Use a larger sample to examine more robustly whether club characteristics are associated with capacity for gender equity and readiness to build",
          quote="a larger sample may also permit a more robust examination of whether various club characteristics are associated", loc="p.16",
          why="Stated in the limitations paragraph; a separate point from FR6 (which covers differences between needs and readiness dimensions).")
p.save()
