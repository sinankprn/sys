import sys; sys.path.insert(0, "tools")
from evidence_writer import Paper
p = Paper(7)
B = "Bibliographic"; S = "Sample & setting"; F = "Frameworks & critical elements"
p.o("O2", quote="Karsten Elmose-Østerlund", loc="p.1", cat=B, why="O2: first author Elmose-Østerlund, four authors, so 'et al.'; year as O4.")
p.o("O3", quote="https://doi.org/10.1123/jsm.2020-0229", loc="p.1", cat=B)
p.o("O4", quote="Journal of Sport Management, 2021, 35, 440-451", loc="p.1", cat=B, why="O4: print issue year 2021 (vol. 35, no. 5).")
p.o("O5", quote="Journal of Sport Management, 2021, 35, 440-451", loc="p.1", cat=B)
p.o("O6", quote="The Danish Championship for Sports Club Development", loc="p.3", cat=S, basis="Inferred", why="O6: a Danish national programme run by the Danish Gymnastics and Sports Association; all clubs are Danish.")
p.o("O7", quote="Though VSCs of all sizes and within a wide range of sports applied", loc="p.3", cat=S)
p.o("O8", quote="basketball, gymnastics), (b) club size", loc="p.4", cat=S, why="O8: these are examples given for the matching criterion, not the sample's sports, so 'Not specified' stays.")
p.o("O9", quote="This second data collection phase utilized an embedded mixed-methods design", loc="p.3")
p.o("O10", quote="This article utilizes data collected in a longitudinal study design", loc="p.2", why="O10: the participating clubs were surveyed twice (9 months and 3–4 years after the programme), so the same units at two time points.")
p.o("O11", quote="It consisted of a survey study of all participating VSCs and focus group interviews in selected VSCs.", loc="p.3")
p.o("O12", quote="In the second phase, survey and focus group interview data were collected among participating VSCs", loc="p.3", why="O12: the survey mode (online, paper) is not reported, so 'Survey (mode unspecified)'.")
p.o("O13", quote="A total of 62 participating VSCs and 64 nonparticipating VSCs participated in the survey study", loc="p.4", cat=S, why="O13: 62 + 64 = 126 clubs in the main comparison; the follow-up (48 clubs) is a subset of the participating clubs.")
p.o("O14", quote="Each focus group consisted of four to six people", loc="p.4", cat=S, sug="", status="Decision needed", basis="Inferred",
    why="O14: focus-group participants must be counted (codebook O14), but the paper gives only 5 groups of 4–6 people, so 20–30 in total and no exact number. Options: leave blank, or type '20-30' with Edit. Survey answers came from one person per club, so they are not counted.")
p.o("O15", quote="Human resource capacity covered aspects such as volunteer recruitment and retention", loc="p.5", cat="Human Resources Capacity")
p.o("O16", quote="We did not collect any data on financial capacity", loc="p.5", cat="Financial Capacity")
p.o("O17", quote="infrastructure and process capacity examined aspects of delegation, formalization, communication, and facility utilization", loc="p.5", cat="Infrastructure and Process Capacity")
p.o("O18", quote="Planning and development capacity collected data about strategic and creative planning", loc="p.5", cat="Planning and Development Capacity")
p.o("O19", quote="Relationship and network capacity focused on outreach toward the local community", loc="p.5", cat="Relationship and Network Capacity")
p.o("O20", quote="whom they could contact by phone and invite to meetings within the VSC free of charge", loc="p.3", cat="External", sug="FALSE", status="Decision needed", basis="Inferred",
    why="O20 (judgement): the grouping variable is participation in a programme run by an outside organisation (DGI), i.e. support from an external agent (access to resources, §1.2). But all results are coded into the four capacities and output, not an external category, which is the paper 1 situation (O20 = FALSE). Accept = FALSE; Keep = TRUE if you count programme participation as an external factor analysed.")
p.o("O21", quote="our data offer information about elements that have been found to be critical for VSCs", loc="p.5", cat=F, why="O21: the survey items are chosen as Doherty et al.'s (2014) critical elements across the four measured capacities (e.g. common focus, volunteer continuity).")
p.o("O22", quote="we conducted three main types of analysis", loc="p.5", why="O22: Mann–Whitney tests, descriptive tables and thematic analysis; no statistical model.")
p.o("O23", quote="we conducted nonparametric Mann–Whitney tests", loc="p.5", why="O23: Mann–Whitney (non-parametric), descriptive tables of the follow-up survey, and thematic analysis of the focus groups. The chi-square tests in Table 1 only check group equivalence, so they are not listed.")
p.o("O23b", quote="the focus group interviews were transcribed verbatim and analyzed using NVivo", loc="p.7")

# Indicators (Table 2 = Mann-Whitney outcomes; Tables 3-5 = follow-up descriptives)
L = "Likert / rating scale"
p.v(1, quote="An exception is HR1 in Table 1, which was also coded 1–5", loc="p.5",
    definition="Development in the number of volunteers, coded 1–5, where 1 indicated a substantial decline in the numbers of volunteers and 5 indicated a substantial increase",
    why="DEFINITION from the measures section (the paper says 'Table 1' but means Table 2). Measure: 1–5 scale.")
for n, q in [(2, "HR2: Has a positive outlook on the future of the VSC (1–3)"), (3, "HR3: Expects increasing membership numbers (1–3)"),
             (4, "HR4: Will succeed in recruiting enough volunteers (1–3)"), (5, "HR5: Will do well in competition with other sports providers (1–3)")]:
    p.v(n, quote=q, loc="p.6", measure=L, why="MEASURE: a 1–3 agreement scale (Likert scales ranging from 1 to 5 or 1 to 3), not 'Not stated'.")
p.v(6, quote="RN1: Increased cooperation with local community (1–5)", loc="p.6")
for n, q in [(7, "RN2: Initiated cooperation with other VSCs (0–1)"), (8, "RN3: Initiated cooperation with sports organizations (0–1)"),
             (10, "RN5: Initiated cooperation with private companies (0–1)")]:
    p.v(n, quote=q, loc="p.6")
p.v(9, quote="we operationalized cooperation with municipal organizations", loc="p.5",
    definition="Whether the VSC had cooperation arrangements with (a) schools; (b) day-care institutions, leisure clubs, or other institutions frequented by children and young people; and (c) municipal administration",
    why="DEFINITION: an index the authors built from three items (measures section). Still scored 0–1.")
for n, code in [(11, "PD1: Developed new statutes (0–1)"), (12, "PD2: Changed the club goals (0–1)"), (13, "PD3: Conducted a member survey (0–1)"),
                (14, "PD4: Has concrete plans to expand activity offers (0–1)"), (15, "PD5: Developed plan to recruit and retain volunteers (0–1)")]:
    p.v(n, quote=code, loc="p.6")
p.v(16, quote="IP1: Adapted better procedures for board work (1–5)", loc="p.6")
for n, code in [(17, "IP2: Established new branches (0–1)"), (18, "IP3: Delegated voluntary tasks to more people (0–1)"),
                (19, "IP4: Established new subcommittees and ad hoc committees (0–1)"), (21, "IP6: Started utilizing new facilities (0–1)"),
                (22, "IP7: Makes better use of existing facilities (0–1)")]:
    p.v(n, quote=code, loc="p.6")
p.v(20, quote="we operationalized the propensity of clubs to take initiatives to improve communication", loc="p.5",
    definition="Whether the VSC had (a) established a new webpage, (b) established profile(s) on social media, (c) had become more outreaching toward local media, and (d) had appointed a person with responsibility for communication",
    why="DEFINITION: index built from four items (measures section), scored 0–1.")
p.v(23, quote="O1: Launched new activities or initiatives (sports or nonsports related) (0–1)", loc="p.6")
p.v(24, quote="we constructed the output variable regarding whether VSCs had started to offer more diverse programming", loc="p.5",
    definition="Whether clubs had started to offer (a) family sport, (b) senior sport, (c) teams open to nonmembers, (d) sport for people with disabilities, (e) sport for people with migration backgrounds, and (f) sport for inactive people",
    why="DEFINITION: output index built from six items, scored 0–1.")
p.v(25, quote="O3: Recruited members from new target groups (1–5)", loc="p.6")
p.v(26, quote="O4: Launched flexible sports offers (1–5)", loc="p.6")
p.v(27, quote="the output variable regarding whether clubs had started to offer more flexible membership formats", loc="p.5",
    definition="Whether clubs had started to offer (a) payments on the spot, (b) multitrip cards, (c) monthly payment, (d) family memberships, (e) activity cards, and (f) discounted fees for targeted groups",
    why="DEFINITION: output index built from six items, scored 0–1.")
p.v(28, quote="Both VSCs that had participated in the club development program (labeled “participating", loc="p.2",
    definition="Whether the VSC participated in the club development program (the Championship) or was a similar nonparticipating VSC",
    why="DEFINITION added. Predictor: it defines the two groups compared in the Mann–Whitney tests (codebook §3.1).")
p.v(29, quote="Level of Agreement of Club Representatives With Statements About What the Club Has Achieved by", loc="p.7", role="Descriptive only",
    why="ROLE: Table 3 is descriptive only (percentages from the follow-up survey, no test), so Descriptive only (§3.1). It is a block of 10 statements that the authors spread over HR, RN, PD, IP and output, which is why 'Other' is kept for the block.")
p.v(30, quote="Extent to Which the Club Representatives Find That Their Clubs Work With Different Measures to Maintain", loc="p.7", role="Descriptive only", measure=L,
    why="ROLE: Table 4 is descriptive only. MEASURE: an extent scale (very large to very limited), so a rating scale.")
p.v(31, quote="Level of Increase or Decrease in the Number of Members and Volunteers Since the Clubs’ Enrollment in the", loc="p.8", role="Descriptive only", measure="Categorical / ordinal bands",
    why="ROLE: Table 5 is descriptive only. MEASURE: three bands (increase >10%, ±10%, decrease >10%), not a percentage.")
p.v(32, quote="the sports type, according to the single sport versus multisport divide", loc="p.3", measure="Categorical / ordinal bands",
    why="Control: a matching variable (codebook §3.1). MEASURE: single vs multisport and the specific activities, i.e. categories rather than one dummy.")
p.v(33, quote="Participating and Nonparticipating VSCs Compared According to Club Size and Geographical Catchment", loc="p.4")
p.v(34, quote="the geographical catchment area, understood as the local area for which the VSC", loc="p.4",
    definition="The local area for which the VSC provided sports activities (village/small town/parish; residential area or school district; larger neighbourhood; entire municipality or several municipalities)",
    why="DEFINITION from the matching criteria and Table 1. The current 'Four categories' is the measure, not a definition.")
p.v(35, quote="the regional branches of DGI were instructed to match the nonparticipating VSCs to the participating VSCs according to readiness to change", loc="p.4", status="Remove", basis="Inferred",
    why="Readiness to change was never measured: consultants were only asked to match on it, and the authors say it could not be checked. Suggest removing it as a variable (it is covered as a limitation). Keep it if you want matching criteria listed even when unmeasured.")

# Limitations
p.lim("Lim", 1, quote="our design could have benefitted from questionnaires having been sent to both participating and", loc="p.11")
p.lim("Lim", 2, quote="the VSCs cannot be randomly assigned", loc="p.11")
p.lim("Lim", 3, quote="it proved more difficult to precisely match the VSCs according to the two other criteria", loc="p.4", basis="Inferred",
      why="Stated in the methods rather than the limitations section; the authors add that 'this uncertainty should be considered when interpreting the results' (p.4).")
p.lim("Lim", 4, quote="statistically significant results cannot generally be interpreted as significant", loc="p.7")
p.lim("Lim", 5, quote="It is a limitation of our study that these aspects were not fully covered by the general statements", loc="p.11")
p.lim("Lim", 6, quote="Thus, the lack of inclusion of financial capacity is a limitation of our study.", loc="p.5")
p.lim("Lim", 7, quote="As only four VSCs reported that they did so, we decided to exclude", loc="p.5", basis="Inferred",
      why="A methods decision rather than a stated limitation; keep or remove as you prefer.")
p.lim("Lim", 8, quote="the VSCs were mainly asked for an increase in the number of cooperation arrangements, not for the level of engagement", loc="p.11")
p.lim_new("Lim", "Participating VSCs were not representative of VSCs in general: large multisport clubs were overrepresented and they were probably more ready to change than nonapplicants",
          quote="the VSCs that applied were not representative of the population of VSCs", loc="p.3", basis="Inferred",
          why="Selection into the programme is described in the study context and bears on generalising the results, but the authors don't list it in the limitations section.")
p.lim("FR", 1, quote="Ideally, survey studies are needed prior to the initiation of a club development initiative, immediately after, and", loc="p.11")
p.lim("FR", 2, quote="study both participating and nonparticipating VSCs long term", loc="p.11")
p.lim("FR", 3, quote="to conduct more interviews with core volunteers in VSCs to better understand how and under what", loc="p.11")
p.lim("FR", 4, quote="to operationalize our concepts further and utilize them in survey studies", loc="p.11")
p.lim("FR", 5, quote="the omission of financial capacity in our study is a limitation for future studies to", loc="p.11")
p.lim("FR", 6, quote="future studies are likely to benefit from locating the study of OC in a", loc="p.11")
p.save()
