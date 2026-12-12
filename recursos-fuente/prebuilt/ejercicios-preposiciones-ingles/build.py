import random, re, sys, os
SITE = os.environ.get("SITE") == "1"
sys.path.insert(0, "/home/claude")
from content import *

F = "file:///home/claude/fonts/node_modules/@fontsource"

# ---------- answer-order checks ----------
def runs_ok(seq, maxrun=2):
    r = 1
    for i in range(1, len(seq)):
        r = r + 1 if seq[i] == seq[i - 1] else 1
        if r > maxrun:
            return False
    return True

def no_rotation(seq, limit=0.34):
    for p in range(2, 7):
        pairs = len(seq) - p
        if pairs <= 3:
            continue
        same = sum(seq[i] == seq[i + p] for i in range(pairs))
        if same / pairs > limit:
            return False
    return True

def no_local_cycle(seq):
    # no stretch that repeats with a short period, e.g. b c b c b or for by to for by
    for p in (2, 3, 4):
        L = p + 3
        for i in range(len(seq) - L + 1):
            w = seq[i:i + L]
            if all(w[j] == w[j + p] for j in range(L - p)):
                return False
    return True

def good(seq, maxrun=2):
    return runs_ok(seq, maxrun) and no_rotation(seq) and no_local_cycle(seq)

def shuffle_until(items, key, seed, maxrun=2, extra=lambda x: True, rot=True):
    rng = random.Random(seed)
    for _ in range(20000):
        it = items[:]
        rng.shuffle(it)
        seq=[key(x) for x in it]
        if (good(seq, maxrun) if rot else runs_ok(seq, maxrun)) and extra(it):
            return it
    raise SystemExit("no good shuffle for seed %s" % seed)

# Ex1: shuffle items, then options, so the letters are balanced too
ex1 = shuffle_until(EX1, lambda x: x[1], 11)
rng = random.Random(5)
for _ in range(20000):
    opts = []
    for s, c, d in ex1:
        o = [c] + d
        rng.shuffle(o)
        opts.append(o)
    letters = ["abc"[o.index(c)] for o, (s, c, d) in zip(opts, ex1)]
    counts = [letters.count(l) for l in "abc"]
    if runs_ok(letters, 2) and no_local_cycle(letters) and max(counts) - min(counts) <= 1 and no_rotation(letters, 0.45):
        break
ex1_letters = letters

ex2 = shuffle_until(EX2, lambda x: x[1], 21, extra=lambda it: it[0][1] != ex1[0][1])
ex3 = shuffle_until(EX3, lambda x: x[1], 31, extra=lambda it: it[0][1] not in (ex2[0][1],))
ex4 = shuffle_until(EX4, lambda x: x[1], 41, maxrun=3, rot=False, extra=lambda it: it[0][1] is False and it[-1][1] is False and not it[1][1] is True)
# keep the said/told pair apart so it does not give itself away
def apart(it):
    i = [x[0] for x in it].index("He said ___ me that he was leaving.")
    j = [x[0] for x in it].index("He told ___ me that he was leaving.")
    return abs(i - j) > 3
ex5 = shuffle_until(EX5, lambda x: x[1], 52, extra=apart)

rng6 = random.Random(61)
for _ in range(20000):
    pairs = EX6[:]
    rng6.shuffle(pairs)
    pairs = [p if rng6.random() < 0.5 else (p[2], p[3], p[0], p[1]) for p in pairs]
    seq = [x for p in pairs for x in (p[1], p[3])]
    if good(seq):
        break
ex6 = pairs

rng8 = random.Random(81)
ex8 = EX8[:]
rng8.shuffle(ex8)

ex7_answers = re.findall(r"\[(\w+)\]", " ".join(EX7_TEXT))

# ---------- report ----------
def show(name, seq):
    print(f"{name}: {', '.join(seq)}")
show("Ex1", [x[1] for x in ex1]); show("Ex1 letters", ex1_letters)
show("Ex2", [x[1] for x in ex2]); show("Ex3", [x[1] for x in ex3])
show("Ex4", ["ok" if x[1] else "wrong" for x in ex4]); show("Ex5", [x[1] for x in ex5])
show("Ex6", [x for p in ex6 for x in (p[1], p[3])]); show("Ex7", ex7_answers)

# ---------- HTML helpers ----------
def gap(s):
    return s.replace("___", '<span class="gap"></span>')

def qlist(items, cls="q"):
    return "".join(f'<li>{gap(t)}</li>' for t in items)

WAVE = '''<svg class="wave" viewBox="0 0 600 24" preserveAspectRatio="none"><path d="M0 14 Q 25 2 50 14 T 100 14 T 150 14 T 200 14 T 250 14 T 300 14 T 350 14 T 400 14 T 450 14 T 500 14 T 550 14 T 600 14 V24 H0Z" fill="#F4EFE5"/></svg>'''

def band(kicker, title, sub="", big=False):
    return f'''<div class="band {'big' if big else ''}"><div class="sun"></div>
<div class="kicker">{kicker}</div><h1>{title}</h1>{f'<div class="sub">{sub}</div>' if sub else ''}{WAVE}</div>'''

def level(n):
    names = {1: ("Paddling", "A2 to B1", "lv1"), 2: ("Swimming", "B1 to B2", "lv2"), 3: ("Deep water", "B2 to C1", "lv3")}
    nm, cefr, c = names[n]
    dots = "".join(f'<i class="{"on" if k < n else ""}"></i>' for k in range(3))
    return f'<span class="level {c}"><span class="dots">{dots}</span>{nm} <em>{cefr}</em></span>'

def ex_head(num, title, lv, instr):
    return f'''<div class="exhead"><div class="exnum">{num}</div><div class="extitle"><h3>{title}</h3>{level(lv)}</div></div>
<p class="instr">{instr}</p>'''

# ---------- GUIDE ----------
def prep_block(color, word, core, uses, partners, trap):
    uses_html = "".join(f"<li><b>{u}</b> {e}</li>" for u, e in uses)
    partners_html = "".join(f"<span class='chip'>{p}</span>" for p in partners)
    trap_html = "".join(f"<div class='tr'><span class='x'>✗</span> {w}<span class='arrow'>→</span><span class='ok'>✓</span> {r}</div>" for w, r in trap)
    return f'''<section class="block {color} prep">
<div class="prephead"><span class="word">{word}</span><span class="core">{core}</span></div>
<div class="cols"><div><div class="lbl">Use it for</div><ul class="uses">{uses_html}</ul></div>
<div><div class="lbl">Learn these partners</div><div class="chips">{partners_html}</div>
<div class="trap"><div class="lbl">Spanish speaker trap</div>{trap_html}</div></div></div></section>'''

guide = []
guide.append(prep_block("coral", "from", "the starting point: where something begins or comes from",
    [("Origin:", "<i>I'm <u>from</u> Tomelloso. I got a message <u>from</u> my boss.</i>"),
     ("Start of a period or distance:", "<i><u>from</u> 9 <u>to</u> 5, <u>from</u> Monday <u>to</u> Friday, 10 km <u>from</u> the coast</i>"),
     ("Cause or source:", "<i>She suffers <u>from</u> migraines. The delay resulted <u>from</u> a strike.</i>"),
     ("Separation or protection:", "<i>Sun cream protects you <u>from</u> the sun. I borrowed it <u>from</u> Ana.</i>")],
    ["suffer from", "recover from", "borrow from", "benefit from", "protect from", "prevent someone from + -ing", "escape from", "different from", "far from", "absent from", "apart from"],
    [("I work here <i>from</i> three years", "<b>for</b> three years"), ("I borrowed <i>to</i> her", "borrowed <b>from</b> her")]))

guide.append(prep_block("sea", "for", "purpose, benefit, duration and exchange",
    [("Who receives or benefits:", "<i>This is <u>for</u> you. Fruit is good <u>for</u> you.</i>"),
     ("Purpose with a noun:", "<i>Let's go out <u>for</u> dinner. What's this button <u>for</u>?</i>"),
     ("A length of time:", "<i>I lived there <u>for</u> two years. (but <u>since</u> 2019)</i>"),
     ("Price, exchange and reason:", "<i>I got it <u>for</u> €20. Thanks <u>for</u> waiting. Sorry <u>for</u> the delay.</i>")],
    ["wait for", "look for", "ask for", "pay for", "apply for", "apologise for", "blame someone for", "thank someone for", "famous for", "responsible for", "ready for", "late for"],
    [("I went <i>for buy</i> bread", "<b>to buy</b> bread (purpose + verb = to)"), ("I'm waiting you", "waiting <b>for</b> you")]))

guide.append(prep_block("sun", "with", "together, having something, or using a tool",
    [("Together:", "<i>I live <u>with</u> my sister. Come <u>with</u> me!</i>"),
     ("Having or wearing:", "<i>the girl <u>with</u> red hair, a room <u>with</u> a view</i>"),
     ("A tool in your hand:", "<i>Cut it <u>with</u> scissors. I paint <u>with</u> a small brush.</i>"),
     ("Feelings about a person:", "<i>I'm angry <u>with</u> him. She's pleased <u>with</u> her results.</i>")],
    ["agree with", "deal with", "cope with", "help someone with", "share with", "argue with someone", "get on with", "satisfied with", "familiar with", "good with kids/money", "in love with"],
    [("married <i>with</i> Juan", "married <b>to</b> Juan, <b>or</b> I married Juan"), ("I dreamt <i>with</i> you", "dreamt <b>about</b> you")]))

guide.append(prep_block("light", "to", "movement towards someone or something, and the person who receives",
    [("Destination:", "<i>I'm going <u>to</u> Madrid. (but go home, arrive <u>at/in</u>)</i>"),
     ("The person who receives:", "<i>Give it <u>to</u> me. Explain it <u>to</u> me. Talk <u>to</u> her.</i>"),
     ("Comparison and connection:", "<i>similar <u>to</u>, married <u>to</u>, the answer <u>to</u> the question</i>"),
     ("How you treat someone:", "<i>She's kind <u>to</u> everyone. Don't be rude <u>to</u> the waiter.</i>")],
    ["listen to", "talk to", "explain something to", "reply to", "belong to", "lend to", "happen to", "similar to", "allergic to", "used to + -ing", "look forward to + -ing"],
    [("Explain me", "Explain <b>to</b> me"), ("arrive <i>to</i> the station", "arrive <b>at</b> the station")]))

guide.append(prep_block("coral", "about", "the topic: what something is about, and roughly how much",
    [("Topic:", "<i>a book <u>about</u> sharks, talk <u>about</u> work, a question <u>about</u> the test</i>"),
     ("Feelings with a reason:", "<i>worried <u>about</u>, excited <u>about</u>, nervous <u>about</u>, serious <u>about</u></i>"),
     ("Approximately:", "<i>There were <u>about</u> 30 people. See you at <u>about</u> 8.</i>"),
     ("Something that will happen now:", "<i>The film is <u>about to</u> start. (= va a empezar ya)</i>")],
    ["talk about", "think about", "know about", "hear about", "learn about", "complain about", "worry about", "care about", "angry about something"],
    [("We discussed <i>about</i> it", "We discussed it (no preposition)"), ("I'm thinking <i>in</i> you", "thinking <b>about</b> you")]))

guide.append(prep_block("sea", "by", "who did it, how you did it, and deadlines",
    [("Who did it (passive):", "<i>a painting <u>by</u> Picasso, written <u>by</u> my teacher</i>"),
     ("How: transport, contact, method:", "<i><u>by</u> car, <u>by</u> email, pay <u>by</u> card, learn <u>by</u> practising</i>"),
     ("A deadline (not later than):", "<i>Send it <u>by</u> Friday. (until Friday = all the time up to Friday)</i>"),
     ("Next to, and how much something changes:", "<i>sit <u>by</u> the window, prices rose <u>by</u> 10%</i>")],
    ["by mistake", "by accident", "by chance", "by heart", "by hand", "by yourself", "little by little", "one by one", "shocked by", "inspired by", "a film by"],
    [("I came <i>by</i> foot", "I came <b>on</b> foot"), ("I cut it <i>by</i> a knife", "cut it <b>with</b> a knife")]))

spanish_map = [
    ("para + verb", "to", "I came here <u>to</u> learn."),
    ("para + noun / person", "for", "This is <u>for</u> you. A course <u>for</u> beginners."),
    ("por (who did it)", "by", "Written <u>by</u> Cervantes."),
    ("por (transport, email, phone)", "by", "<u>by</u> train, <u>by</u> phone"),
    ("por (price, reason, thanks)", "for", "<u>for</u> €10, famous <u>for</u>, thanks <u>for</u>"),
    ("de (origin)", "from", "I'm <u>from</u> Ciudad Real."),
    ("de / sobre (topic)", "about", "Talk <u>about</u> it. A film <u>about</u> love."),
    ("desde hace", "for", "I've lived here <u>for</u> two years."),
    ("con", "with", "<u>with</u> my friends, but married <u>to</u>, dream <u>about</u>, count <u>on</u>"),
    ("a (a person)", "to", "Give it <u>to</u> Ana, but call Ana, visit Ana (nothing)"),
]
map_rows = "".join(f"<tr><td class='es'>{a}</td><td class='en'>{b}</td><td>{c}</td></tr>" for a, b, c in spanish_map)

pairs = [
    ("agree <b>with</b> a person", "agree <b>to</b> a plan or a request"),
    ("angry <b>with</b> a person", "angry <b>about</b> a situation"),
    ("good <b>with</b> kids, money, your hands", "good <b>for</b> you (healthy, useful)"),
    ("apologise <b>to</b> a person", "apologise <b>for</b> what you did"),
    ("responsible <b>for</b> a task", "responsible <b>to</b> your boss"),
    ("cut it <b>with</b> a knife (a tool)", "made <b>by</b> hand, <b>by</b> machine (a method)"),
    ("lend something <b>to</b> someone", "borrow something <b>from</b> someone"),
    ("a letter <b>from</b> my nan (sender)", "a poem <b>by</b> Lorca (author)"),
    ("dream <b>about</b> something (asleep)", "dream <b>of</b> something (an ambition)"),
    ("think <b>about</b> (consider)", "think <b>of</b> (an idea, an opinion)"),
]
pair_rows = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in pairs)

# ---------- EXERCISES ----------
ex1_html = "".join(
    f'<li>{gap(s)}<div class="opts">' + "".join(f'<span><b>{"abc"[k]}</b> {o}</span>' for k, o in enumerate(opts[i])) + "</div></li>"
    for i, (s, c, d) in enumerate(ex1))

BOX = '<div class="wordbox"><span>from</span><span>for</span><span>with</span><span>to</span><span>about</span><span>by</span></div>'

ex4_html = "".join(f'<li><div class="row"><span>{s}</span><span class="line"></span></div></li>' for s, ok, c in ex4)
ex5_html = qlist([x[0] for x in ex5])
ex6_html = "".join(f'<li><div>a&nbsp; {gap(a)}</div><div>b&nbsp; {gap(b)}</div></li>' for a, aa, b, bb in ex6)

n = [0]
def num_gap(m):
    n[0] += 1
    return f'<span class="gap num"><sup>{n[0]}</sup></span>'
GAPRE = re.compile(r"\[(\w+)\]")
ex7_html = "".join("<p>" + GAPRE.sub(num_gap, para) + "</p>" for para in EX7_TEXT)

ex8_html = "".join(
    f'<li><div class="row2"><div>{a}</div><div class="kw">{k}</div><div>{gap(b)}</div></div></li>' for a, k, b, ans in ex8)

OPTRE = re.compile(r"\((\w+) / (\w+)\)")
m9 = [0]
def opt9(m):
    m9[0] += 1
    return f'<span class="choice"><sup>{m9[0]}</sup>{m.group(1)} / {m.group(2)}</span>'
rng9 = random.Random(91)
for _ in range(20000):
    flips = [rng9.random() < 0.5 for _ in EX9_ANS]
    pos = []
    k = 0
    for sp, t in EX9:
        for o in OPTRE.findall(t):
            first = o[0] == EX9_ANS[k]
            pos.append(1 if first != flips[k] else 2); k += 1
    if runs_ok(pos, 2) and not any(all(pos[i+j]!=pos[i+j+1] for j in range(4)) for i in range(len(pos)-4)) and pos.count(1) in (6,):
        break
fk = iter(flips)
def opt9(m):
    m9[0] += 1
    a, b = (m.group(2), m.group(1)) if next(fk) else (m.group(1), m.group(2))
    return f'<span class="choice"><sup>{m9[0]}</sup>{a} / {b}</span>'
ex9_html = "".join(f'<div class="line9"><span class="sp">{sp}</span><span>{OPTRE.sub(opt9, t)}</span></div>' for sp, t in EX9)
_opts9 = OPTRE.findall(" ".join(t for sp, t in EX9))
assert len(_opts9) == len(EX9_ANS) and all(a in o for a, o in zip(EX9_ANS, _opts9)), "ex9 mismatch"
print("Ex9:", ", ".join(EX9_ANS), "| position:", "".join(map(str, pos)))

CTA = """<section class="cta"><div><h3>Deja de bloquearte en 90 días</h3>
<p>Esta guía te ayuda a entender las preposiciones, pero soltarte a hablar llega cuando las usas con gente de verdad. En Real English With Rob hablas cada semana con nativos y conmigo.</p></div>
<a class="ctabtn" href="https://www.skool.com/realenglishwithrob/about?utm_source=pdf&amp;utm_medium=recurso&amp;utm_campaign=seo&amp;utm_content=ejercicios-preposiciones-ingles">Empieza tus 90 días</a></section>"""

FORUM1 = ("If you're in the community and an answer surprises you, post it in the forum and I'll explain it." if SITE else "If an answer surprises you, post it in the forum and I'll explain it.")

# ---------- ANSWER KEY ----------
def key_list(answers):
    return "".join(f"<li>{a}</li>" for a in answers)

k1 = key_list([f"{l} &nbsp;{c}" for l, (s, c, d) in zip(ex1_letters, ex1)])
k2 = key_list([x[1] for x in ex2])
k3 = key_list([x[1] + (" <span class='note'>(or <i>to</i>)</span>" if "different" in x[0] else "") for x in ex3])
k4 = key_list([("✓ Correct" if ok else c) for s, ok, c in ex4])
k5 = key_list([("X <span class='note'>(nothing)</span>" if x[1] == "X" else x[1]) for x in ex5])
k6 = key_list([f"a {aa}, &nbsp;b {bb}" for a, aa, b, bb in ex6])
k7 = key_list(ex7_answers)
k8 = key_list([ans for a, k, b, ans in ex8])
k9 = key_list(EX9_ANS)

html = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: Shrikhand; src: url({F}/shrikhand/files/shrikhand-latin-400-normal.woff2); }}
''' + "".join(f"@font-face {{ font-family: 'DM Sans'; font-weight:{w}; src: url({F}/dm-sans/files/dm-sans-latin-{w}-normal.woff2); }}\n" for w in (400, 500, 600, 700, 800)) + \
"".join(f"@font-face {{ font-family: 'DM Sans'; font-weight:{w}; font-style:italic; src: url({F}/dm-sans/files/dm-sans-latin-{w}-italic.woff2); }}\n" for w in (400, 500, 700)) + open("/home/claude/style.css").read() + f'''
</style></head><body>

{band("REAL ENGLISH WITH ROB", "Prepositions", "<span>from</span> · <span>for</span> · <span>with</span> · <span>to</span> · <span>about</span> · <span>by</span>", big=True)}

<section class="block sun intro">
<div class="bt"><span class="n">1</span>Why these six feel harder than at, in and on</div>
<p>At, in and on mostly follow rules about time and place, so you can usually work them out. From, for, with, to, about and by are different, because most of the time the word that comes <b>before</b> them decides which one you need, and the Spanish version often points you the wrong way (<i>depender <b>de</b></i> but <i>depend <b>on</b></i>, <i>casada <b>con</b></i> but <i>married <b>to</b></i>). That's why the best strategy isn't translating but learning each word together with its partner, as one chunk.</p>
</section>

<section class="block sea rules">
<div class="bt"><span class="n">2</span>Three rules that solve most problems</div>
<ol>
<li><b>Learn the chunk, not the word.</b> Don't write <i>worried</i> in your notebook, write <i>worried about something</i>.</li>
<li><b>After a preposition, a verb takes -ing.</b> <i>Thanks for help<u>ing</u>. She's good at cook<u>ing</u>. I improved by practis<u>ing</u>.</i> This includes the <i>to</i> in <i>look forward to</i>, <i>be used to</i> and <i>get used to</i>, so we say <i>I'm looking forward to see<u>ing</u> you</i>.</li>
<li><b>Purpose: to + verb, for + noun.</b> <i>I went to the shop <u>to buy</u> bread</i> or <i>I went <u>for</u> some bread</i>, but never <i>for buy</i> or <i>for to buy</i>.</li>
</ol>
</section>

<section class="block light howto">
<div class="bt"><span class="n">3</span>How to use this pack</div>
<p>Read the quick guide first, then do the exercises in order, because they get harder as you go. Each one has a level so you know what to expect:</p>
<div class="legend">{level(1)} {level(2)} {level(3)}</div>
<p>Do them in pencil without looking at the guide, check the answers at the end and go back to the guide for anything you got wrong. {FORUM1}</p>
</section>

<section class="block sun maptable">
<div class="bt"><span class="n">!</span>Thinking in Spanish? Use this map</div>
<table class="map"><tr><th>Spanish</th><th>English</th><th>Example</th></tr>{map_rows}</table>
</section>
<h2 class="sec pb">The quick guide</h2>
{''.join(guide[:3])}
<section class="block light timebox">
<div class="bt"><span class="n">!</span>Time at a glance: for, from, to and by</div>
<table class="pairtab">
<tr><td><b>for</b> + how long</td><td><i>I've lived here <u>for</u> six months.</i></td></tr>
<tr><td><b>from</b> ... <b>to</b> + start and end</td><td><i>The shop is open <u>from</u> 9 <u>to</u> 5.</i></td></tr>
<tr><td><b>by</b> + a deadline (at the latest)</td><td><i>Send it <u>by</u> Friday.</i></td></tr>
<tr><td>careful: <b>since</b> + the starting point</td><td><i>I've lived here <u>since</u> May</i> (not <i>from May</i> or <i>for May</i>)</td></tr>
<tr><td>careful: <b>until</b> + something that continues</td><td><i>I'll wait <u>until</u> Friday</i> (not <i>by Friday</i>)</td></tr>
</table></section>
<div class='pb'></div>{''.join(guide[3:])}



<section class="block coral pairs">
<div class="bt"><span class="n">!</span>Same word, different partner: learn these as pairs</div>
<table class="pairtab">{pair_rows}</table>
</section>

<div class="pb"></div>{band("PRACTICE", "Let's practise", "Nine exercises, from easy to tricky")}

<section class="ex">{ex_head(1, "Choose the right one", 1, "Circle a, b or c.")}<ol class="qs two">{ex1_html}</ol></section>

<section class="ex">{ex_head(2, "Verbs and their partners", 1, "Complete each sentence with a word from the box. You will need every word more than once.")}{BOX}<ol class="qs">{qlist([x[0] for x in ex2])}</ol></section>

<section class="ex">{ex_head(3, "Adjectives and their partners", 2, "Complete with <b>from, for, with, to, about</b> or <b>by</b>. There's no box this time.")}<ol class="qs">{qlist([x[0] for x in ex3])}</ol></section>

<section class="ex">{ex_head(4, "Spot the mistake", 2, "Some of these sentences are correct and some have a preposition mistake that Spanish speakers often make. Tick the correct ones and rewrite the others.")}<ol class="qs spot">{ex4_html}</ol></section>

<section class="ex">{ex_head(5, "Preposition or nothing?", 2, "Write the missing preposition, or write <b>X</b> if the sentence doesn't need one. Careful, because Spanish often has a preposition where English has nothing.")}<ol class="qs">{ex5_html}</ol></section>

<section class="ex">{ex_head(6, "Same word, different partner", 3, "Complete both sentences in each pair. The word before the gap is the same, but the preposition isn't.")}<ol class="qs pairs6">{ex6_html}</ol></section>

<section class="ex">{ex_head(7, "An email from Edinburgh", 3, "Marta, a Spanish student who has moved to Scotland, writes to her friend. Complete the gaps with <b>from, for, with, to, about</b> or <b>by</b>.")}<div class="letter">{ex7_html}</div></section>

<section class="ex">{ex_head(8, "Say it another way", 3, "Complete the second sentence so it means the same as the first, using the word in capitals. Don't change the word, and use between two and five words in total.")}<ol class="qs trans">{ex8_html}</ol></section>

<section class="ex">{ex_head(9, "Mixed review: a chat at work", 2, "Laura is talking to her manager. Circle the correct option each time.")}<div class="letter dialogue">{ex9_html}</div></section>

<section class="block sea yourturn">
<div class="bt"><span class="n">★</span>Your turn</div>
<p>Write six true sentences about your own life, one for each preposition, using a chunk from the guide (for example <i>I've been learning English <u>for</u> ages</i> or <i>I'm a bit nervous <u>about</u> speaking on the phone</i>). {"If you're in the community, post them in the forum and I'll correct them for you." if SITE else "Post them in the forum thread and I'll correct them for you."}</p>
<div class="write"><div><b>from</b><span></span></div><div><b>for</b><span></span></div><div><b>with</b><span></span></div><div><b>to</b><span></span></div><div><b>about</b><span></span></div><div><b>by</b><span></span></div></div>
</section>

{CTA if SITE else ""}
<div class="pb"></div>{band("ANSWER KEY", "Answers", "Check your work, then go back to the guide for anything you missed")}
<div class="keys">
<div class="k"><h4>1 &nbsp;Choose the right one</h4><ol class="c2">{k1}</ol></div>
<div class="k"><h4>2 &nbsp;Verbs and partners</h4><ol class="c2">{k2}</ol></div>
<div class="k"><h4>3 &nbsp;Adjectives and partners</h4><ol class="c2">{k3}</ol></div>
<div class="k"><h4>5 &nbsp;Preposition or nothing?</h4><ol class="c2">{k5}</ol></div>
<div class="k"><h4>6 &nbsp;Same word, different partner</h4><ol>{k6}</ol></div>
<div class="k"><h4>7 &nbsp;An email from Edinburgh</h4><ol class="c2">{k7}</ol></div>
<div class="k"><h4>9 &nbsp;Mixed review</h4><ol class="c2">{k9}</ol></div>
<div class="k span2"><h4>8 &nbsp;Say it another way</h4><ol class="c2">{k8}</ol></div>
<div class="k wide"><h4>4 &nbsp;Spot the mistake</h4><ol class="c2">{k4}</ol></div>
</div>
</body></html>'''

open("/home/claude/prepositions-site.html" if SITE else "/home/claude/prepositions.html", "w").write(html)
print("written")
