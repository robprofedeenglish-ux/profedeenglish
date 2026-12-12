# Exercise content for the prepositions pack. Answers are stored with each item,
# then item order is shuffled and checked in build.py.

EX1 = [  # (sentence with ___, correct, [distractors])
    ("My sister lives ___ her boyfriend in Valencia.", "with", ["to", "by"]),
    ("We went to Seville ___ train because it was cheaper.", "by", ["with", "for"]),
    ("I've worked at this school ___ six years.", "for", ["from", "since"]),
    ("I bought this little present ___ you.", "for", ["to", "by"]),
    ("Paula is ___ Argentina, but she lives in Spain now.", "from", ["of", "by"]),
    ("Can you explain the rules ___ the new students?", "to", ["with", "by"]),
    ("The film is ___ a family who lose everything.", "about", ["of", "with"]),
    ("I cut the bread ___ a big knife.", "with", ["by", "for"]),
    ("Can you send me the document ___ email?", "by", ["with", "for"]),
    ("What time do you usually get ___ work?", "to", ["at", "by"]),
    ("I'm really worried ___ my exam on Friday.", "about", ["for", "with"]),
    ("Thanks ___ your help yesterday!", "for", ["to", "by"]),
    ("That song was written ___ Freddie Mercury.", "by", ["from", "of"]),
    ("We drove ___ Madrid to Toledo in just over an hour.", "from", ["of", "by"]),
]

EX2 = [  # verb + preposition, word box
    ("I've been waiting ___ the bus for twenty minutes.", "for"),
    ("Can I borrow ten euros ___ you?", "from"),
    ("I completely agree ___ you.", "with"),
    ("Who does this phone belong ___?", "to"),
    ("Stop complaining ___ the weather!", "about"),
    ("She apologised ___ being late again.", "for"),
    ("My dad suffers ___ terrible headaches.", "from"),
    ("I don't know how to deal ___ this problem.", "with"),
    ("Please reply ___ my email as soon as you can.", "to"),
    ("What are you worrying ___ now?", "about"),
    ("I improved my listening ___ watching series in English.", "by"),
    ("We've applied ___ a mortgage.", "for"),
    ("Have you heard ___ the new rules at work?", "about"),
    ("Can you help me ___ my homework?", "with"),
    ("I always listen ___ podcasts on the train.", "to"),
    ("This house was built ___ my grandfather in 1960.", "by"),
]

EX3 = [  # adjective + preposition, no box
    ("Spain is famous ___ its food.", "for"),
    ("Your phone is very similar ___ mine.", "to"),
    ("I'm not satisfied ___ the service at all.", "with"),
    ("Are you nervous ___ the interview?", "about"),
    ("Who's responsible ___ the marketing team?", "for"),
    ("Smoking is bad ___ your health.", "for"),
    ("My cousin is married ___ a Scottish man.", "to"),
    ("Your answer is different ___ mine.", "from"),
    ("She's always very kind ___ animals.", "to"),
    ("We were shocked ___ the news.", "by"),
    ("Are you serious ___ moving to Australia?", "about"),
    ("The village is quite far ___ the coast.", "from"),
    ("My brother is allergic ___ nuts.", "to"),
    ("Are you familiar ___ this software?", "with"),
    ("Are you ready ___ the exam?", "for"),
    ("She was inspired ___ her grandmother's story.", "by"),
    ("He was absent ___ class all week.", "from"),
    ("I'm really excited ___ the trip!", "about"),
]

EX4 = [  # (sentence, is_correct, correction)
    ("It depends of the price.", False, "It depends <b>on</b> the price."),
    ("She's married with a doctor.", False, "She's married <b>to</b> a doctor."),
    ("I went to the chemist's for buy some paracetamol.", False, "I went to the chemist's <b>to buy</b> some paracetamol."),
    ("Can you explain me this word?", False, "Can you explain this word <b>to me</b>?"),
    ("I've lived in Tomelloso for two years.", True, ""),
    ("I'm looking forward to see you.", False, "I'm looking forward to <b>seeing</b> you."),
    ("We discussed about the problem.", False, "We discussed the problem. (no preposition)"),
    ("Please send me the report by Friday.", True, ""),
    ("Listen me, please!", False, "Listen <b>to</b> me, please!"),
    ("I dreamt with you last night.", False, "I dreamt <b>about</b> you last night."),
    ("He arrived to the airport very late.", False, "He arrived <b>at</b> the airport very late."),
    ("I'm working here since three years.", False, "I've been working here <b>for</b> three years."),
    ("I lent my car to my sister.", True, ""),
    ("We were waiting you for an hour.", False, "We were waiting <b>for</b> you for an hour."),
    ("I came by foot.", False, "I came <b>on</b> foot."),
    ("Thank you for helping me.", True, ""),
]

EX5 = [  # preposition or X
    ("We need to discuss ___ the budget.", "X"),
    ("Can you explain ___ me how this works?", "to"),
    ("She married ___ her childhood friend.", "X"),
    ("I'll call ___ you tonight.", "X"),
    ("They entered ___ the room very quietly.", "X"),
    ("I'm listening ___ you, I promise.", "to"),
    ("Have you replied ___ his message yet?", "to"),
    ("We reached ___ the top after three hours.", "X"),
    ("She asked ___ the bill.", "for"),
    ("He emailed ___ me yesterday.", "X"),
    ("I'm still waiting ___ the results.", "for"),
    ("Don't worry ___ it.", "about"),
    ("He said ___ me that he was leaving.", "to"),
    ("He told ___ me that he was leaving.", "X"),
]

EX6 = [  # pairs: (a_sentence, a_ans, b_sentence, b_ans)
    ("I completely agree ___ you.", "with", "The boss finally agreed ___ our plan.", "to"),
    ("My dad is really good ___ kids; they love him.", "with", "Walking every day is good ___ you.", "for"),
    ("I'm still angry ___ my brother.", "with", "I'm still angry ___ what he said.", "about"),
    ("You need to apologise ___ your sister.", "to", "You need to apologise ___ what you did.", "for"),
    ("She's responsible ___ the whole project.", "for", "She's responsible ___ the director, who checks all her work.", "to"),
    ("We flew to Paris ___ plane.", "by", "We went to Paris ___ the weekend.", "for"),
    ("She lent the money ___ me.", "to", "I borrowed the money ___ her.", "from"),
    ("This letter is ___ my grandmother; she sent it from Scotland.", "from", "This poem is ___ Lorca; he wrote it in 1928.", "by"),
    ("The price of petrol went up ___ ten cents.", "by", "The price went up ___ €1.50 to €1.60 a litre.", "from"),
]

EX7_TEXT = [
    "Hi Lucía,",
    "Sorry [for] taking so long to reply [to] your message! Things have been crazy since I moved here [from] Tomelloso. "
    "I came [by] train in the end, which took ages but was much cheaper than flying. I'm sharing a flat [with] two girls "
    "from Glasgow, and they've been really kind [to] me, although I still struggle [with] their accent.",
    "Work is going well. I'm responsible [for] the company's social media now, and last week a video I made was shared "
    "[by] over two thousand people. I've been here [for] three months and I'm slowly getting used [to] the weather, "
    "believe it or not. The only thing I'm worried [about] is the rent, which went up [by] fifty pounds in October.",
    "Anyway, I'm really looking forward [to] seeing you at Christmas. Let me know [about] your plans for the spring, "
    "and say hi [to] everyone [from] me!",
    "Big hug,<br>Marta",
]

EX8 = [  # (first, KEY, second with ___, answer)
    ("I can't tolerate his attitude any more.", "PUT", "I can't ___ his attitude any more.", "put up with"),
    ("She had a brilliant idea for the new campaign.", "CAME", "She ___ a brilliant idea for the new campaign.", "came up with"),
    ("I'm excited about seeing you next week.", "FORWARD", "I'm ___ you next week.", "looking forward to seeing"),
    ("I have a good relationship with my colleagues.", "ON", "I ___ my colleagues.", "get on (well) with"),
    ("What does “NHS” mean?", "STAND", "What does “NHS” ___?", "stand for"),
    ("I missed two classes, so I have to work hard to reach the same level as everyone else.", "CATCH",
     "I missed two classes, so I have to work hard to ___ everyone else.", "catch up with"),
    ("My best friend always supported me, even when things were difficult.", "STOOD",
     "My best friend always ___ me, even when things were difficult.", "stood by"),
    ("He cheated in the exam and nobody punished him.", "AWAY", "He ___ cheating in the exam.", "got away with"),
    ("Driving on the left was strange at first, but now it's normal for me.", "USED",
     "I've ___ on the left.", "got used to driving"),
    ("It's hard to survive on such a small salary.", "BY", "It's hard to ___ on such a small salary.", "get by"),
]

# Ex9 dialogue: (speaker, text with {n:opt1/opt2}) ; correct answers listed separately
EX9 = [
    ("Manager", "Laura, have you got a minute? I wanted to talk to you (of / about) the Bristol project."),
    ("Laura", "Of course. Is there a problem (with / to) it?"),
    ("Manager", "Not at all. Actually, the client was really impressed (by / for) your presentation."),
    ("Laura", "Oh, that's great to hear! I've been working on it (since / for) three weeks."),
    ("Manager", "It shows. They've asked us to send the final version (until / by) Friday. Is that OK?"),
    ("Laura", "That's fine. I just need to get some figures (from / of) the finance team."),
    ("Manager", "Perfect. I'd also like you to explain the new timeline (with / to) the rest of the team on Monday."),
    ("Laura", "No problem. Should I send them the slides (by / with) email first?"),
    ("Manager", "Yes, please. Oh, and thanks (for / to) staying late last night."),
    ("Laura", "Don't worry (for / about) it. I'm just glad the client is satisfied (of / with) our work."),
    ("Manager", "They are. In fact, they want to talk (to / for) us about a second project."),
]
EX9_ANS = ["about", "with", "by", "for", "by", "from", "to", "by", "for", "about", "with", "to"]
