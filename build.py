"""Builds the Ink & Quill (INQEDU) site into ./site.

Run:  python3 build.py
Edit the page text below, or add a guide to GUIDES, then run again.
The header and footer are defined once here so every page stays in step.
"""
import re
from pathlib import Path

from subjects import GROUPS, SUBJECTS

OUT = Path(__file__).parent / "site"
BRAND = "Ink &amp; Quill"

from urllib.parse import quote

WHATSAPP = "6588665396"
WHATSAPP_DISPLAY = "+65 8866 5396"
EMAIL = "admin@inqedu.com"


def whatsapp_link(subject=None):
    """wa.me link that opens WhatsApp with an enquiry message ready to send."""
    if subject:
        plain = subject.replace("&amp;", "&")
        text = (f"Hi Ink & Quill! I'd like to find out more about your IB {plain} classes.\n\n"
                "Student's name:\nSchool and year of study:\nLevel (SL or HL):")
    else:
        text = ("Hi Ink & Quill! I'd like to find out more about your IB classes.\n\n"
                "Student's name:\nSchool and year of study:\nSubject(s) and level (SL or HL):")
    return f"https://wa.me/{WHATSAPP}?text={quote(text)}"


# The Guides page is hidden while it is being reworked. Its layout and the three
# guides are kept below; set SHOW_GUIDES = True and rebuild to bring it back.
SHOW_GUIDES = False

NAV = [("Home", "index.html"), ("Classes", "classes.html"), ("Tutor", "tutor.html")] + ([("Guides", "guides.html")] if SHOW_GUIDES else []) + [("Contact", "contact.html")]


SITE = "https://www.inqedu.com"
BUILT_PAGES = []   # every page path, for sitemap.xml


def clean_url(path):
    """The address Cloudflare serves a page at: /, /classes, /classes/economics (no .html)."""
    if path == "index.html":
        return SITE + "/"
    return SITE + "/" + path[:-len(".html")]


ORG_JSON_LD = """<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "EducationalOrganization",
      "@id": "https://www.inqedu.com/#organization",
      "name": "Ink & Quill",
      "alternateName": ["Ink and Quill", "INQEDU", "Ink & Quill IB Tuition"],
      "url": "https://www.inqedu.com/",
      "logo": "https://www.inqedu.com/assets/logo.png",
      "image": "https://www.inqedu.com/assets/logo.png",
      "description": "IB Diploma tuition in Singapore for English A Language and Literature, Literature, Business Management, Economics, Geography, Psychology and Mathematics, at Standard and Higher Level.",
      "email": "admin@inqedu.com",
      "telephone": "+65 8866 5396",
      "areaServed": {"@type": "Country", "name": "Singapore"}
    },
    {
      "@type": "WebSite",
      "@id": "https://www.inqedu.com/#website",
      "name": "Ink & Quill",
      "alternateName": ["Ink and Quill", "INQEDU"],
      "url": "https://www.inqedu.com/",
      "publisher": {"@id": "https://www.inqedu.com/#organization"}
    }
  ]
}
</script>"""


def asset_version(rel):
    """Short fingerprint of a file, added to its link so browsers fetch the new copy after a change."""
    import hashlib
    return hashlib.md5((OUT / rel).read_bytes()).hexdigest()[:8]


def page(path, title, description, body, current, root=""):
    guides_link = f'          <li><a href="{root}guides.html">Guides and blog</a></li>\n' if SHOW_GUIDES else ""
    links = "".join(
        f'<a href="{root}{href}"{" aria-current=\"page\"" if href == current else ""}>{name}</a>'
        for name, href in NAV
    )
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{clean_url(path)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Ink &amp; Quill">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{clean_url(path)}">
<meta property="og:image" content="{SITE}/assets/logo.png">
<meta name="twitter:card" content="summary">
<link rel="icon" href="{root}assets/favicon.png">
<link rel="apple-touch-icon" href="{root}assets/favicon.png">{ORG_JSON_LD if path == "index.html" else ""}
<link rel="stylesheet" href="{root}css/styles.css?v={asset_version('css/styles.css')}">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{root}index.html" aria-label="Ink and Quill home">
      <img src="{root}assets/emblem.png" alt="" width="196" height="240">
      <span class="brand-name">{BRAND}</span>
    </a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
    <nav class="nav" id="site-nav" aria-label="Main">
      {links}
      <a class="btn" href="{root}contact.html">Enquire</a>
    </nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="top">
      <div>
        <img class="logo" src="{root}assets/logo.png" alt="Ink and Quill" width="820" height="392">
        <p class="measure">IB Diploma tuition in eight subjects, at Standard and Higher Level.</p>
      </div>
      <div>
        <p class="label">Explore</p>
        <ul>
          <li><a href="{root}classes.html">Subjects and classes</a></li>
          <li><a href="{root}tutor.html">Our tutor</a></li>
{guides_link}          <li><a href="{root}contact.html#faq">Questions and answers</a></li>
          <li><a href="{root}contact.html">Contact</a></li>
        </ul>
      </div>
      <div>
        <p class="label">Get in touch</p>
        <ul>
          <li><a href="{root}contact.html">Send an enquiry</a></li>
          <li><a href="mailto:admin@inqedu.com">admin@inqedu.com</a></li>
          <li><a href="{whatsapp_link()}">WhatsApp {WHATSAPP_DISPLAY}</a></li>
        </ul>
      </div>
    </div>
    <div class="bottom">
      <span>&copy; 2026 Ink &amp; Quill (INQEDU)</span>
      <span>Singapore</span>
    </div>
  </div>
</footer>
<script src="{root}js/main.js?v={asset_version('js/main.js')}"></script>
</body>
</html>
"""
    BUILT_PAGES.append(path)
    target = OUT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html, encoding="utf-8")


def cta(root=""):
    return f"""<section class="cta">
  <div class="wrap">
    <div>
      <span class="label">Enquiries</span>
      <h2>Curious what a lesson is like?</h2>
      <p>Tell us which subjects you take and where you feel stuck. We will reply with class times and the next step.</p>
    </div>
    <a class="btn btn--light" href="{root}contact.html">Send an enquiry</a>
  </div>
</section>"""


# ---------------------------------------------------------------- Guides
GUIDES = [
    {
        "slug": "paper-1-unseen-text",
        "kind": "Guide",
        "minutes": 4,
        "title": "Paper 1: a method for the unseen text",
        "summary": "What to do in the first ten minutes with a text you have never seen, so the essay has an argument before you start writing.",
        "body": """
<p>Paper 1 gives you a text you have never read and a guiding question. Standard Level students write on one text. Higher Level students write on two. Most weak scripts fail in the same way: they walk through the text from top to bottom and name techniques as they pass. A strong script decides what the text is doing first, then proves it.</p>
<h2>1. Read for the situation before the style</h2>
<p>On the first read, leave your pen down. Ask four plain questions. Who is speaking? To whom? About what? What does the writer want the reader to think, feel or do by the end? If you cannot answer the last one in a sentence, read again. Everything else in your essay hangs on it.</p>
<h2>2. Find the turn</h2>
<p>Almost every passage shifts somewhere. The tone hardens, the focus narrows, the speaker changes their mind, an advertisement moves from problem to product. Mark that point. It usually gives you your structure: what the text does before the turn, what it does after, and why the change matters.</p>
<h2>3. Choose three or four features that carry the meaning</h2>
<p>You are not paid per technique. Pick the features that do the most work for the purpose you identified in step one. For a non-literary text this may include layout, image and typography as well as language. For each one, be ready to say what it is, where it appears, and what it makes the reader think.</p>
<h2>4. Write a thesis that answers the guiding question</h2>
<p>The guiding question is there to help you. Use its key words. A workable thesis has two parts: what the text achieves, and the main ways it achieves it.</p>
<blockquote>The writer presents the city as a place that has already claimed its people, using repetition and a speaker who can only observe.</blockquote>
<h2>5. Plan paragraphs around ideas</h2>
<p>Each paragraph should argue one point about the text's meaning. Avoid paragraphs titled by device, such as a paragraph on imagery followed by a paragraph on tone. Organise by what the text is doing, and bring in whichever features prove it.</p>
<h2>A note on time</h2>
<p>Ten minutes of planning feels expensive in the exam room. It is the cheapest marks you will earn. An essay with a clear line of argument and three well-developed points will outscore a longer one that describes.</p>
""",
    },
    {
        "slug": "individual-oral-global-issue",
        "kind": "Guide",
        "minutes": 4,
        "title": "Choosing a global issue for your Individual Oral",
        "summary": "A good global issue is narrow enough to argue and visible in the actual words of both your texts. Here is how to test yours.",
        "body": """
<p>The Individual Oral asks you to examine how two of the works you have studied present a global issue of your choice. You speak for ten minutes and then answer questions from your teacher for five. The choice of issue decides how well those ten minutes go, and most students choose one that is far too wide.</p>
<h2>Too wide, too narrow, about right</h2>
<p>"Gender inequality" is a topic. You could speak about it for an hour without saying anything about your texts. A global issue needs to be specific enough that your two texts take a position on it.</p>
<ul>
<li><strong>Too wide:</strong> gender inequality.</li>
<li><strong>About right:</strong> how domestic expectations limit women's ability to speak for themselves.</li>
<li><strong>Too narrow:</strong> the treatment of one character in one scene.</li>
</ul>
<h2>Three tests</h2>
<ol>
<li><strong>Is it significant and felt in many places?</strong> The issue should matter beyond one country or one decade, and show up in everyday life.</li>
<li><strong>Can you point to it in the language?</strong> Open each extract. If you cannot underline the lines where the issue is present, the link is in your head and not in the text.</li>
<li><strong>Do the two texts treat it differently?</strong> The oral is more interesting, and easier to structure, when the texts approach the issue from different angles or through different forms.</li>
</ol>
<h2>Choose the extracts for what they let you analyse</h2>
<p>Your extracts should be rich in choices you can discuss: imagery, structure, voice, or visual features in a non-literary text. A passage that states the issue outright often gives you less to say than one that shows it indirectly.</p>
<h2>Give both texts equal weight</h2>
<p>Split your time evenly. For each text, move between the extract and the wider work, so the examiner can see you know the whole and not only the lines in front of you.</p>
<h2>Practise aloud</h2>
<p>An oral is a spoken argument. Record yourself, listen back, and note where you describe instead of analyse. Do this at least twice before the real thing. Your notes should be prompts, never a script.</p>
""",
    },
    {
        "slug": "technique-to-analysis",
        "kind": "Guide",
        "minutes": 3,
        "title": "From spotting techniques to analysing them",
        "summary": "Naming a metaphor earns very little. This is the three-step habit that turns an observation into analysis.",
        "body": """
<p>Teachers write "analyse, don't describe" in the margin more than any other comment. It is hard to act on because description and analysis can look similar. The difference is what the sentence does after it names the feature.</p>
<h2>What description looks like</h2>
<blockquote>Blake uses repetition in the word "charter'd" to emphasise it.</blockquote>
<p>This is true and it says almost nothing. Every repetition emphasises. The sentence could be written about any repeated word in any text.</p>
<h2>The three steps</h2>
<ol>
<li><strong>Choice.</strong> What exactly did the writer choose? Quote the smallest piece that carries the effect.</li>
<li><strong>Effect.</strong> What does that choice make a reader notice, picture or feel? Be specific to these words.</li>
<li><strong>Meaning.</strong> How does that effect serve the larger idea of the text, and your argument about it?</li>
</ol>
<h2>What analysis looks like</h2>
<blockquote>Blake applies "charter'd" first to a street and then to the Thames. A street can be owned, but a river is a natural thing, so the second use is unsettling. The repetition suggests that in this London even nature has been mapped and claimed, which prepares us for a poem where people, too, are marked and held.</blockquote>
<p>The feature is the same. The second version explains why this word matters in this poem, and ties it to an argument.</p>
<h2>A quick self-check</h2>
<p>After every sentence that names a technique, ask "so what?" If your next sentence answers that question, you are analysing. If it moves on to another technique, go back.</p>
""",
    },
]


def guide_cards(root=""):
    cards = []
    for g in GUIDES:
        cards.append(f"""<a class="card card-link post-card" href="{root}guides/{g['slug']}.html">
        <p class="meta"><span>{g['kind']}</span><span>{g['minutes']} min read</span></p>
        <h3>{g['title']}</h3>
        <p>{g['summary']}</p>
      </a>""")
    return "\n      ".join(cards)




# ---------------------------------------------------------------- Schools
# "Trusted by students from" strip on the homepage.
# To show a logo, put the file in site/assets/schools/ named after the slug,
# e.g. site/assets/schools/acs-independent.png (.svg, .png, .jpg or .webp).
# Schools without a logo file show their name as text.
SCHOOLS = [
    ("acs-independent", "Anglo-Chinese School", "Independent"),
    ("acs-international", "Anglo-Chinese School", "International"),
    ("sji", "St. Joseph&rsquo;s Institution", ""),
    ("sji-international", "St. Joseph&rsquo;s Institution", "International"),
    ("sota", "School of the Arts", "Singapore"),
    ("singapore-sports-school", "Singapore Sports School", ""),
    ("hwa-chong-international", "Hwa Chong International School", ""),
]


# Short name shown under each logo, so every box reads the same way
LOGO_CAPTIONS = {
    "acs-independent": "Anglo-Chinese School (Independent)",
    "acs-international": "Anglo-Chinese School (International)",
    "sji": "St. Joseph&rsquo;s Institution",
    "sji-international": "St. Joseph&rsquo;s Institution International",
    "sota": "School of the Arts, Singapore",
    "singapore-sports-school": "Singapore Sports School",
    "hwa-chong-international": "Hwa Chong International",
}


def schools_html():
    def items(hidden):
        out = ""
        for slug, name, sub in SCHOOLS:
            full = name + (" " + sub if sub else "")
            logo = next((f for ext in ("svg", "png", "webp", "jpg")
                         for f in [OUT / "assets" / "schools" / f"{slug}.{ext}"] if f.exists()), None)
            alt = "" if hidden else full
            if logo:
                inner = (f'<span class="logo-box logo-{slug}"><img src="assets/schools/{logo.name}" alt="{alt}" loading="lazy"></span>'
                         f'<span class="school-sub">{LOGO_CAPTIONS.get(slug, full)}</span>')
            else:
                inner = f'<span class="school-name">{name}</span>' + (f'<span class="school-sub">{sub}</span>' if sub else "")
            out += f'\n            <li{" aria-hidden=\"true\"" if hidden else ""}>{inner}</li>'
        return out
    # The list is written twice so the belt can loop without a gap; the copy is hidden from screen readers.
    return f"""      <div class="schools">
        <p class="label">Trusted by students from</p>
        <div class="belt">
          <ul class="belt-track" aria-label="Schools our students come from">{items(False)}{items(True)}
          </ul>
        </div>
      </div>"""



# ----------------------------------------------------------- Testimonials
# (name, school, quote, result) - result is optional, e.g. "Grade 4 &rarr; 6"
TESTIMONIALS = [
    ("Krishna", "St. Joseph&rsquo;s Institution",
     "I&rsquo;d definitely recommend joining the langlit class! I find the teaching style specific and friendly towards weaker students. I used to attend another tuition centre and I found Lucas to be much more effective! The paper 1 notes and cheatsheets provided were super helpful leading up to IB and I managed to jump from grade 4 to 6! Lucas always taught us a formulaic way of approaching paper 1 and 2 using a combination of different categories of techniques. I found that helpful for those who were not naturally good at langlit like me. His marking and feedback was specific and he understood my individual strengths and weaknesses, from which he tailored feedback accordingly. He is also very encouraging!",
     ""),
    ("Darius", "St. Joseph&rsquo;s Institution",
     "Lucas was super effective as a tutor, in my opinion! Lucas had been tutoring me since the end of year 5, before which I always struggled with langlit always got grade 4s. With Lucas, my final IB grade improved to a 6.",
     ""),
    ("Sofia", "St. Joseph&rsquo;s Institution",
     "Lucas gives really good personalised feedback on my practice essays, from which I managed to learn what I can improve on my next practice essay!",
     ""),
    ("Natasha", "St. Joseph&rsquo;s Institution",
     "Lucas was super helpful, especially with paper 1, where he had concise notes about the intricacies and analytical techniques required. For paper 2, his techniques on question analysis and paragraph prepping were very helpful in constructing general ideas before applying them in the final IB exam.",
     ""),
    ("Zhi Yang", "St. Joseph&rsquo;s Institution",
     "Lucas is a dedicated and helpful teacher who always goes above and beyond to help any student, despite his heavy IB workload. He creates original notes which are comprehensive, yet concise. His feedback was relevant and helped me correct many mistakes in my writing.",
     ""),
    ("A.C.", "St. Joseph&rsquo;s Institution",
     "Lucas is a really passionate and hardworking tutor. Despite juggling IB in addition to tutoring, he still provided curated notes and marked his students&rsquo; work weekly. His teaching was very clear and detailed which made writing Langlit essays much more enjoyable.",
     ""),
]


def testimonials_html():
    cards = ""
    for name, school, quote, result in TESTIMONIALS:
        tag = f'<span class="result">{result}</span>' if result else ""
        cards += f"""
        <figure class="testimonial">
          <span class="t-sheen" aria-hidden="true"></span>
          {tag}
          <blockquote>{quote}</blockquote>
          <span class="t-rule" aria-hidden="true"></span>
          <figcaption><span class="t-who"><strong>{name}</strong><span>{school}</span></span><span class="t-stars" role="img" aria-label="5 stars"><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 1.6l2.47 5.3 5.8.68-4.29 3.95 1.15 5.72L10 14.38l-5.13 2.87 1.15-5.72L1.73 7.58l5.8-.68z"/></svg><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 1.6l2.47 5.3 5.8.68-4.29 3.95 1.15 5.72L10 14.38l-5.13 2.87 1.15-5.72L1.73 7.58l5.8-.68z"/></svg><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 1.6l2.47 5.3 5.8.68-4.29 3.95 1.15 5.72L10 14.38l-5.13 2.87 1.15-5.72L1.73 7.58l5.8-.68z"/></svg><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 1.6l2.47 5.3 5.8.68-4.29 3.95 1.15 5.72L10 14.38l-5.13 2.87 1.15-5.72L1.73 7.58l5.8-.68z"/></svg><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 1.6l2.47 5.3 5.8.68-4.29 3.95 1.15 5.72L10 14.38l-5.13 2.87 1.15-5.72L1.73 7.58l5.8-.68z"/></svg></span></figcaption>
        </figure>"""
    return f"""<section class="band band--linen">
  <div class="wrap">
    <div>
      <div class="band-head">
        <h2>What our students say</h2>
      </div>
      <div class="testimonials">{cards}
      </div>
    </div>
  </div>
</section>"""


# --------------------------------------------------------------- Subjects
def group_subjects(gid):
    return [x for x in SUBJECTS if x["group"] == gid]


def pills():
    return '<div class="levels"><span class="pill">SL</span><span class="pill">HL</span></div>'


def home_subjects():
    cols = []
    for gid, num, gname in GROUPS:
        items = "".join(
            f'<li><a href="classes/{x["slug"]}.html">{x["name"]}</a><span>SL &middot; HL</span></li>'
            for x in group_subjects(gid))
        cols.append(f'<div><p class="group-label"><span>{num}</span>{gname}</p><ul class="also">{items}</ul></div>')
    return f"""<section class="band" id="our-subjects">
  <div class="wrap">
    <div>
      <div class="band-head">
        <h2>Our subjects</h2>
        <p class="measure">Eight IB Diploma subjects, each taught at Standard and Higher Level. Choose a subject to see what we cover, how it is assessed and when classes run.</p>
        <div class="actions"><a class="btn btn--arrow" href="classes.html">All subjects and classes <span aria-hidden="true">&rarr;</span></a></div>
      </div>
      <div class="groups">{"".join(cols)}</div>
    </div>
  </div>
</section>"""


# Short subject names for the boarding-pass stubs, like an airline destination
STUB_NAMES = {
    "english-language-literature": "Lang Lit",
    "english-literature": "Literature",
    "business-management": "Business",
    "economics": "Economics",
    "geography": "Geography",
    "psychology": "Psychology",
    "maths-analysis-approaches": "Maths AA",
    "maths-applications-interpretation": "Maths AI",
}


def subject_cards(root=""):
    out = []
    for gid, num, gname in GROUPS:
        gno = num.replace("Group ", "")
        # each subject gets a lettered code within its group: 1A, 1B, 3A ...
        code = {x["slug"]: f"{gno}{chr(65 + i)}" for i, x in enumerate(group_subjects(gid))}
        cards = "".join(f"""
        <div class="subject-card pass pass--{gid}">
          <span class="pass-main">
            <span class="pass-band"><img src="{root}assets/emblem.png" alt="" width="196" height="240"><span class="pass-brand">Ink &amp; Quill</span><span class="pass-kind">Boarding pass</span></span>
            <span class="pass-body">
              <span class="pass-barcode" aria-hidden="true"></span>
              <span class="pass-content">
                <span class="pass-label">Subject</span>
                <h3>{x['name']}</h3>
                <span class="pass-fields">
                  <span><span class="pass-label">Group</span><b>{code[x["slug"]]}</b></span>
                  <span><span class="pass-label">Level</span><b>SL / HL</b></span>
                  <span><span class="pass-label">Class</span><b>Weekly</b></span>
                  <span><span class="pass-label">Duration</span><b>2 hrs</b></span>
                  <span><span class="pass-label">Format</span><b>Small group</b></span>
                </span>
                <span class="pass-desc">{x['short']}</span>
              </span>
            </span>
          </span>
          <a class="pass-stub" href="{root}classes/{x['slug']}.html" aria-label="View {x['name']}">
            <span class="pass-band"><span class="pass-kind">IB Diploma</span></span>
            <span class="pass-stub-body">
              <span><span class="pass-label">Subject</span><b class="pass-stub-subject">{STUB_NAMES.get(x['slug'], x['name'])}</b></span>
              <span><span class="pass-label">Group</span><b class="pass-stub-group">{code[x["slug"]]}</b></span>
              <span class="more">View subject</span>
            </span>
          </a>
        </div>""" for x in group_subjects(gid))
        out.append(f"""<div class="group">
      <p class="group-label"><span>{num}</span>{gname}</p>
      <div class="grid-3">{cards}
      </div>
    </div>""")
    return "\n    ".join(out)


def subject_code(x):
    """The lettered code used on the boarding passes, e.g. 1A for Lang Lit."""
    gno = next(g[1] for g in GROUPS if g[0] == x["group"]).replace("Group ", "")
    order = [s["slug"] for s in group_subjects(x["group"])]
    return f"{gno}{chr(65 + order.index(x['slug']))}"


def status_tone(status):
    t = status.lower()
    if "full" in t:
        return "full"
    if "few" in t or "last" in t or "left" in t:
        return "few"
    if "open" in t or "available" in t:
        return "open"
    return "info"


# ------------------------------------------------------------------ Tutor
# One entry per tutor. Add another dict to show a second profile below the first.
TUTORS = [
    {
        "name": "Lucas",
        "role": "Co-founder, Head Tutor",
        "photo": "assets/photos/tutor-lucas.jpg",
        "photo_alt": "Lucas crouching beside an alpaca on a sunny field",
        "qualifications": [
            "44/45 IB, A for TOK &amp; EE, average score of 84%",
            "3 years of teaching experience, over 60 students taught",
            "Offered MOE Teaching Scholar",
            "Medical Student pursuing M.B.B.S",
            "Author of Literature Ten-year-series (MOE Authorised, Publishing in 2027)",
        ],
        "about": [
            "Lucas is an exceptional tutor that believes in the potential of every student. As someone who hated literature many moons ago, he relates to the pertinent struggle and perceived inaccessibility of this harrowing subject. Lucas teaches by making literature less daunting, showing how it exists in everyday life. He also simplifies essay structures, streamlining the writing process for exams. Many of his students eventually realise that they already have an innate ability to analyse texts, thereby allowing them to appreciate and understand literature on a deeper level.",
        ],
        "quote": "Most teachers teach subjects, I teach students. Beyond working towards a 7, I make sure my students leave with a newfound love for literature and a robust foundation built through confidence.",
    },
]


def tutor_anchor(name):
    return "tutor-" + re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def tutor_link(label, root="../"):
    """Link a tutor's name on the class board to their profile, when one exists."""
    for t in TUTORS:
        if re.search(r"\b" + re.escape(t["name"]) + r"\b", label, re.I):
            return f'<a class="fids-link" href="{root}tutor.html#{tutor_anchor(t["name"])}">{label}</a>'
    return label


# Class codes on the flight information boards, like a flight number (LL-01).
# Subjects not listed here fall back to their boarding-pass code (1B-01 ...).
BOARD_CODES = {
    "english-language-literature": "LL",
    "english-literature": "LT",
}


def slots_html(x, root="../"):
    code = subject_code(x)
    gname = next(g[1] for g in GROUPS if g[0] == x["group"])
    rows = ""
    # board order: Monday first, then by start time; each class keeps the
    # number it was given by its position in subjects.py (LL-01, LL-02 ...)
    week = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]
    ordered = sorted(enumerate(x["slots"], 1),
                     key=lambda ns: (week.index(ns[1].get("day", "")[:3].lower()) if ns[1].get("day", "")[:3].lower() in week else 7,
                                     ns[1].get("start", "")))
    for n, sl in ordered:
        start = sl.get("start", "").replace(":", "")
        end = sl.get("end", "").replace(":", "")
        klass = " &middot; ".join(v for v in (sl.get("level", ""), sl.get("year", "")) if v)
        day = sl.get("day", "")[:3]
        rows += f"""
              <tr>
                <td class="fids-time"><span class="sr-only">{sl.get('day', '')}, </span>{start}<span class="sr-only"> to {end}</span></td>
                <td class="fids-class"><img src="{root}assets/emblem.png" alt="" width="196" height="240">{klass}</td>
                <td class="fids-group">{sl.get('group', '')}</td>
                <td class="fids-tutor">{tutor_link(sl.get('tutor', ''), root)}</td>
                <td class="fids-code">{BOARD_CODES.get(x["slug"], code)}-{n:02d}</td>
                <td class="fids-day" aria-hidden="true">{day}</td>
                <td class="fids-status"><span class="fids-tag fids-tag--{status_tone(sl.get('status', ''))}">{sl.get('status', '')}</span></td>
              </tr>"""
    # a few empty board rows, as on a real departures screen
    blanks = "".join('\n              <tr class="fids-blank" aria-hidden="true"><td></td><td></td><td></td><td></td><td></td><td class="fids-day"></td><td></td></tr>'
                     for _ in range(max(0, 4 - len(x["slots"]))))
    return f"""<div class="fids{"" if x["slots"] else " fids--empty"}" role="region" aria-label="Class schedule for {x['name']}">
          <div class="fids-top">
            <span class="fids-icon" aria-hidden="true"><svg viewBox="0 0 40 40"><path d="M27 21.5v-2l-6.5-4.2V10.5a1.5 1.5 0 0 0-3 0v4.8L11 19.5v2l6.5-2v4.6l-1.8 1.3V27l3.3-.9 3.3.9v-1.6l-1.8-1.3v-4.6z" transform="rotate(-45 19 19) translate(0 1)"/><circle cx="30.5" cy="30.5" r="5.5" fill="#111"/><path d="M30.5 28v.2M30.5 29.6v3.4" stroke="#F5C400" stroke-width="1.6" stroke-linecap="round"/></svg></span>
            <span class="fids-title">Class Information</span>
            <span class="fids-langs" aria-hidden="true"><span lang="zh">课程资讯</span><span lang="ms">Maklumat Kelas</span></span>
          </div>
          <div class="fids-panel">
            <div class="fids-panel-head"><span>{gname}</span><span class="fids-dep">Weekly Classes <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2.5 19h19v2h-19zM22.1 9.5c-.2-.8-1-1.3-1.8-1.1L15 9.8 8.1 3.4 6.2 3.9l4.1 7.2-5 1.3-2-1.6-1.4.4 1.8 3.2.8 1.3 1.6-.4 5.3-1.4 4.4-1.2 5.3-1.4c.8-.2 1.3-1.1 1.1-1.9z"/></svg></span></div>
            <table class="fids-table">
              <caption class="sr-only">{x['name']} weekly classes{"" if x["slots"] else ": no class times posted yet"}</caption>
              <thead><tr><th scope="col">Time</th><th scope="col">Class</th><th scope="col">Group</th><th scope="col">Tutor</th><th scope="col">Code</th><th scope="col"><span class="sr-only">Day</span></th><th scope="col">Remarks</th></tr></thead>
              <tbody>{rows}{blanks}
              </tbody>
            </table>
            <div class="fids-foot"><span data-fids-date>&nbsp;</span><span data-fids-clock>&nbsp;</span></div>
          </div>
        </div>"""


def subject_page(x):
    group = next(g for g in GROUPS if g[0] == x["group"])
    cover = "".join(f"<li>{c}</li>" for c in x["cover"])
    rows = "".join(
        f'<tr><th scope="row">{c}</th><td>{w}</td><td>{sl}</td><td>{hl}</td></tr>'
        for c, w, sl, hl in x["assessment"])
    return f"""<section class="page-head page-head--subject">
  <div class="wrap">
    <a class="back-btn" href="../classes.html"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M7 3 2 8l5 5M2.5 8H14"/></svg>Back to classes</a>
    <p class="label"><a href="../classes.html">Classes</a> &nbsp;/&nbsp; {group[1]}: {group[2]}</p>
    <h1>{x['name']}</h1>
    {pills()}
    <p class="lede">{x['intro']}</p>
    <div class="actions"><a class="btn" href="{whatsapp_link(x['name'])}">Enquire on WhatsApp</a></div>
    <div class="head-slots" id="slots">
      {slots_html(x)}
    </div>
  </div>
</section>

<section class="band band--linen">
  <div class="wrap cols">
    <p class="label">What we cover</p>
    <div>
      <ul class="checklist">{cover}</ul>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap cols">
    <p class="label">Assessment</p>
    <div>
      <div class="band-head">
        <h2>How {x['name']} is assessed</h2>
      </div>
      <div class="table-wrap">
        <table>
          <thead><tr><th scope="col">Component</th><th scope="col">What it is</th><th scope="col">Standard Level</th><th scope="col">Higher Level</th></tr></thead>
          <tbody>{rows}</tbody>
        </table>
      </div>
      <p class="small" style="margin-top: 1.2rem;">{x['note']}</p>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <a class="more" href="../classes.html">All subjects</a>
  </div>
</section>"""


# ------------------------------------------------------------------ Hero close readings
# The homepage card shows one reading at a time and moves to the next every
# 15 seconds (site/js/main.js). Each reading has up to three numbered marks;
# the note with the same number explains them.
# Mapanje's poem is under copyright: keep that quotation to its two lines.
# The others are public domain.
READINGS = [
    {
        "label": "IB Paper 1, November 2026",
        "verse": [
            'She <mark data-n="1">hated</mark> anything <mark data-n="2">caged</mark>, fish particularly,',
            'Fish <mark data-n="2">caged</mark> in glass boxes, ponds, whatever;',
        ],
        "notes": [
            ("Emphatic diction:", "the woman&rsquo;s intense aversion to confinement, reflecting her deep appreciation for freedom."),
            ("Repetition", "of &ldquo;caged&rdquo;."),
        ],
        "source": "Jack Mapanje, &ldquo;The Seashells of Bridlington North Beach&rdquo;, lines 1&ndash;2",
    },
    {
        # Continuation of the reading above. The poem is under copyright, so
        # lines 3-4 are described in our own words, not quoted.
        "label": "IB Paper 1, November 2026, continued",
        "summary": 'In the next two lines, she links tanks and ponds to <mark data-n="3">human captivity</mark>. Then the poem turns, and <mark data-n="4">open space</mark> comes into sight.',
        "first_note": 3,
        "notes": [
            ("Physical confinement", "= human oppression and deprivation of freedom."),
            ("Juxtaposition:", "restrictive captivity vs boundless freedom, represented by the sea."),
        ],
        "source": "Jack Mapanje, &ldquo;The Seashells of Bridlington North Beach&rdquo;, lines 3&ndash;4, in our own words",
    },
    {
        "label": "Poetry",
        "verse": [
            '<mark data-n="1">&ldquo;Hope&rdquo;</mark> is the <mark data-n="2">thing with feathers</mark> &mdash;',
            'That <mark data-n="3">perches</mark> in the soul &mdash;',
        ],
        "notes": [
            ("&ldquo;Hope&rdquo;, in quotation marks.", "Dickinson holds the word up to be looked at, as if she is about to define it."),
            ("thing with feathers.", "She never says &ldquo;bird&rdquo;. The plain word &ldquo;thing&rdquo; leaves us to complete the metaphor ourselves."),
            ("perches.", "A light word. Hope does not nest or settle here; it rests, and could fly off at any moment."),
        ],
        "source": "Emily Dickinson, &ldquo;&lsquo;Hope&rsquo; is the thing with feathers&rdquo;, lines 1&ndash;2",
    },
    {
        "label": "Drama",
        "verse": [
            '<mark data-n="1">Tomorrow, and tomorrow, and tomorrow</mark>,',
            '<mark data-n="2">Creeps</mark> in this <mark data-n="3">petty pace</mark> from day to day',
        ],
        "notes": [
            ("tomorrow, three times.", "Macbeth has just heard that his wife is dead. The repetition drags, so the future stretches out with nothing in it."),
            ("creeps.", "Not &ldquo;passes&rdquo; or &ldquo;runs&rdquo;. Time moves like something small and slow, close to the ground."),
            ("petty pace.", "The repeated <em>p</em> sounds mimic small, plodding steps. Each day now feels trivial to him."),
        ],
        "source": "William Shakespeare, <cite>Macbeth</cite>, Act 5, Scene 5",
    },
    {
        "label": "Speech",
        "prose": 'But, <mark data-n="1">in a larger sense</mark>, <mark data-n="2">we can not</mark> dedicate &mdash; <mark data-n="2">we can not</mark> consecrate &mdash; <mark data-n="2">we can not</mark> hallow &mdash; <mark data-n="3">this ground</mark>.',
        "notes": [
            ("in a larger sense.", "Lincoln turns from the ceremony in front of him to what it means, and the speech lifts with him."),
            ("we can not, three times.", "The repetition beats like a drum, and each verb is holier than the last: dedicate, consecrate, hallow."),
            ("this ground.", "The sentence ends on the battlefield itself, the ground his audience is standing on."),
        ],
        "source": "Abraham Lincoln, the Gettysburg Address, 1863",
    },
]


def reading_body(r, focusable=True):
    if "verse" in r:
        text = '<blockquote class="poem">\n' + "\n".join(
            f'            <span class="line">{line}</span>' for line in r["verse"]) + "\n          </blockquote>"
    elif "summary" in r:
        text = f'<div class="poem poem--prose poem--summary"><p>{r["summary"]}</p></div>'
    else:
        text = f'<blockquote class="poem poem--prose"><p>{r["prose"]}</p></blockquote>'
    tab = ' tabindex="0"' if focusable else ""
    first = r.get("first_note", 1)
    start = f' start="{first}" style="counter-reset: note {first - 1}"' if first > 1 else ""
    notes = "\n".join(
        f'            <li data-n="{n}"{tab}><span><strong>{t}</strong> {body}</span></li>'
        for n, (t, body) in enumerate(r["notes"], first))
    return f'''
          <span class="label">A close reading &middot; {r["label"]}</span>
          {text}
          <ol class="notes"{start}>
{notes}
          </ol>
          <p class="source">{r["source"]}</p>
        '''


def reading_card():
    items = []
    for i, r in enumerate(READINGS):
        state = ' is-current"' if i == 0 else '" aria-hidden="true"'
        items.append(f'        <div class="reading-item{state}>{reading_body(r)}</div>')
    # Two sheets behind the card, laid out like the card itself and showing the
    # next two readings (main.js keeps them in step as the card changes).
    sheets = "".join(
        f'      <div class="sheet sheet--{k}" aria-hidden="true" inert><div class="sheet-page">{reading_body(READINGS[k % len(READINGS)], False)}</div></div>\n'
        for k in (1, 2))
    return ('    <div class="reading-stack">\n' + sheets +
            '      <figure class="reading" aria-label="Annotated passages, changing every 15 seconds">\n'
            '        <button class="reading-pause" type="button" aria-pressed="false" aria-label="Pause the readings">'
            '<svg class="icon-pause" viewBox="0 0 16 16" aria-hidden="true"><rect x="3.5" y="2.5" width="3" height="11" rx="0.6"/><rect x="9.5" y="2.5" width="3" height="11" rx="0.6"/></svg>'
            '<svg class="icon-play" viewBox="0 0 16 16" aria-hidden="true"><path d="M4.5 2.6v10.8a.6.6 0 0 0 .9.5l8.4-5.4a.6.6 0 0 0 0-1L5.4 2.1a.6.6 0 0 0-.9.5z"/></svg>'
            '</button>'
            '<button class="reading-pause reading-next" type="button" aria-label="Next reading" title="Next">'
            '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 2.7v10.6a.6.6 0 0 0 .95.5l7.2-5.3a.6.6 0 0 0 0-1L3.95 2.2A.6.6 0 0 0 3 2.7z"/><rect x="11.6" y="2.3" width="2" height="11.4" rx="0.6"/></svg>'
            '</button>\n'
            '        <div class="reading-items">\n' + "\n".join(items) + "\n"
            '        </div>\n      </figure>\n    </div>')

# ------------------------------------------------------------------ Home
home = f"""<section class="hero">
  <div class="wrap">
    <div class="hero-copy">
      <p class="label">IB Tuition Specialists</p>
      <h1>Read like a writer.<br> <em>Write like a critic.</em></h1>
      <div class="actions">
        <a class="btn btn--large btn--arrow" href="classes.html">Our Classes <span aria-hidden="true">&rarr;</span></a>
      </div>
    </div>
{reading_card()}
  </div>
</section>

<section class="band band--linen story" id="our-story">
  <div class="wrap">
    <div class="band-head">
      <h2>Our story</h2>
      <p class="measure">Ink &amp; Quill began with one subject, and one question: why do so many capable students struggle to score in it?</p>
    </div>
    <div class="story-carousel" aria-roledescription="carousel" aria-label="Our story in four steps">
      <div class="story-viewport">
        <ol class="story-track">
        <li class="story-slide is-current" aria-roledescription="slide" aria-label="01 of 04: The problem">
          <div class="story-card">
          <div class="story-visual"><svg class="dot-grid" viewBox="0 0 200 134" role="img" aria-label="A grid of 100 dots with fewer than seven filled in"><defs><linearGradient id="half-fill"><stop offset="50%" stop-color="#36302A"/><stop offset="50%" stop-color="#36302A" stop-opacity="0"/></linearGradient></defs><circle cx="37" cy="9" r="4.2" class="on" style="--i:0"/><circle cx="51" cy="9" r="4.2" class="on" style="--i:1"/><circle cx="65" cy="9" r="4.2" class="on" style="--i:2"/><circle cx="79" cy="9" r="4.2" class="on" style="--i:3"/><circle cx="93" cy="9" r="4.2" class="on" style="--i:4"/><circle cx="107" cy="9" r="4.2" class="on" style="--i:5"/><circle cx="121" cy="9" r="4.2" class="half" style="--i:6"/><circle cx="135" cy="9" r="4.2" style="--i:7"/><circle cx="149" cy="9" r="4.2" style="--i:8"/><circle cx="163" cy="9" r="4.2" style="--i:9"/><circle cx="37" cy="22" r="4.2" style="--i:10"/><circle cx="51" cy="22" r="4.2" style="--i:11"/><circle cx="65" cy="22" r="4.2" style="--i:12"/><circle cx="79" cy="22" r="4.2" style="--i:13"/><circle cx="93" cy="22" r="4.2" style="--i:14"/><circle cx="107" cy="22" r="4.2" style="--i:15"/><circle cx="121" cy="22" r="4.2" style="--i:16"/><circle cx="135" cy="22" r="4.2" style="--i:17"/><circle cx="149" cy="22" r="4.2" style="--i:18"/><circle cx="163" cy="22" r="4.2" style="--i:19"/><circle cx="37" cy="35" r="4.2" style="--i:20"/><circle cx="51" cy="35" r="4.2" style="--i:21"/><circle cx="65" cy="35" r="4.2" style="--i:22"/><circle cx="79" cy="35" r="4.2" style="--i:23"/><circle cx="93" cy="35" r="4.2" style="--i:24"/><circle cx="107" cy="35" r="4.2" style="--i:25"/><circle cx="121" cy="35" r="4.2" style="--i:26"/><circle cx="135" cy="35" r="4.2" style="--i:27"/><circle cx="149" cy="35" r="4.2" style="--i:28"/><circle cx="163" cy="35" r="4.2" style="--i:29"/><circle cx="37" cy="48" r="4.2" style="--i:30"/><circle cx="51" cy="48" r="4.2" style="--i:31"/><circle cx="65" cy="48" r="4.2" style="--i:32"/><circle cx="79" cy="48" r="4.2" style="--i:33"/><circle cx="93" cy="48" r="4.2" style="--i:34"/><circle cx="107" cy="48" r="4.2" style="--i:35"/><circle cx="121" cy="48" r="4.2" style="--i:36"/><circle cx="135" cy="48" r="4.2" style="--i:37"/><circle cx="149" cy="48" r="4.2" style="--i:38"/><circle cx="163" cy="48" r="4.2" style="--i:39"/><circle cx="37" cy="61" r="4.2" style="--i:40"/><circle cx="51" cy="61" r="4.2" style="--i:41"/><circle cx="65" cy="61" r="4.2" style="--i:42"/><circle cx="79" cy="61" r="4.2" style="--i:43"/><circle cx="93" cy="61" r="4.2" style="--i:44"/><circle cx="107" cy="61" r="4.2" style="--i:45"/><circle cx="121" cy="61" r="4.2" style="--i:46"/><circle cx="135" cy="61" r="4.2" style="--i:47"/><circle cx="149" cy="61" r="4.2" style="--i:48"/><circle cx="163" cy="61" r="4.2" style="--i:49"/><circle cx="37" cy="74" r="4.2" style="--i:50"/><circle cx="51" cy="74" r="4.2" style="--i:51"/><circle cx="65" cy="74" r="4.2" style="--i:52"/><circle cx="79" cy="74" r="4.2" style="--i:53"/><circle cx="93" cy="74" r="4.2" style="--i:54"/><circle cx="107" cy="74" r="4.2" style="--i:55"/><circle cx="121" cy="74" r="4.2" style="--i:56"/><circle cx="135" cy="74" r="4.2" style="--i:57"/><circle cx="149" cy="74" r="4.2" style="--i:58"/><circle cx="163" cy="74" r="4.2" style="--i:59"/><circle cx="37" cy="87" r="4.2" style="--i:60"/><circle cx="51" cy="87" r="4.2" style="--i:61"/><circle cx="65" cy="87" r="4.2" style="--i:62"/><circle cx="79" cy="87" r="4.2" style="--i:63"/><circle cx="93" cy="87" r="4.2" style="--i:64"/><circle cx="107" cy="87" r="4.2" style="--i:65"/><circle cx="121" cy="87" r="4.2" style="--i:66"/><circle cx="135" cy="87" r="4.2" style="--i:67"/><circle cx="149" cy="87" r="4.2" style="--i:68"/><circle cx="163" cy="87" r="4.2" style="--i:69"/><circle cx="37" cy="100" r="4.2" style="--i:70"/><circle cx="51" cy="100" r="4.2" style="--i:71"/><circle cx="65" cy="100" r="4.2" style="--i:72"/><circle cx="79" cy="100" r="4.2" style="--i:73"/><circle cx="93" cy="100" r="4.2" style="--i:74"/><circle cx="107" cy="100" r="4.2" style="--i:75"/><circle cx="121" cy="100" r="4.2" style="--i:76"/><circle cx="135" cy="100" r="4.2" style="--i:77"/><circle cx="149" cy="100" r="4.2" style="--i:78"/><circle cx="163" cy="100" r="4.2" style="--i:79"/><circle cx="37" cy="113" r="4.2" style="--i:80"/><circle cx="51" cy="113" r="4.2" style="--i:81"/><circle cx="65" cy="113" r="4.2" style="--i:82"/><circle cx="79" cy="113" r="4.2" style="--i:83"/><circle cx="93" cy="113" r="4.2" style="--i:84"/><circle cx="107" cy="113" r="4.2" style="--i:85"/><circle cx="121" cy="113" r="4.2" style="--i:86"/><circle cx="135" cy="113" r="4.2" style="--i:87"/><circle cx="149" cy="113" r="4.2" style="--i:88"/><circle cx="163" cy="113" r="4.2" style="--i:89"/><circle cx="37" cy="126" r="4.2" style="--i:90"/><circle cx="51" cy="126" r="4.2" style="--i:91"/><circle cx="65" cy="126" r="4.2" style="--i:92"/><circle cx="79" cy="126" r="4.2" style="--i:93"/><circle cx="93" cy="126" r="4.2" style="--i:94"/><circle cx="107" cy="126" r="4.2" style="--i:95"/><circle cx="121" cy="126" r="4.2" style="--i:96"/><circle cx="135" cy="126" r="4.2" style="--i:97"/><circle cx="149" cy="126" r="4.2" style="--i:98"/><circle cx="163" cy="126" r="4.2" style="--i:99"/></svg></div>
          <div class="story-body">
          <p class="story-step"><span>01</span> The problem</p>
        <p class="story-stat">&lt;7%</p>
        <p>Our head tutor, Lucas, saw how many students struggled to score in IB Language &amp; Literature. Fewer than 7% of students achieve a 7, at SL or HL.</p>
          </div>
          </div>
        </li>
        <li class="story-slide" aria-roledescription="slide" aria-label="02 of 04: The gap" aria-hidden="true">
          <div class="story-card">
          <div class="story-visual"><svg viewBox="0 0 200 134" aria-hidden="true">
          <g fill="none" stroke="#574C3F" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round">
            <rect x="44" y="12" width="112" height="112" rx="2"/>
            <path d="M44 48h112M44 86h112"/>
            <g stroke="#B9A590" stroke-dasharray="3 3" stroke-width="1.1"><rect x="54" y="20" width="10" height="28"/><rect x="66" y="24" width="9" height="24"/><rect x="77" y="20" width="11" height="28"/><rect x="104" y="58" width="10" height="28"/><rect x="116" y="56" width="9" height="30"/><rect x="128" y="60" width="10" height="26"/><rect x="92" y="94" width="10" height="30"/><rect x="104" y="98" width="9" height="26"/><rect x="138" y="94" width="10" height="30"/></g>
          </g>
          <g fill="#B9A590" stroke="#574C3F" stroke-width="1.4" stroke-linejoin="round">
            <rect x="56" y="94" width="11" height="30" rx="1"/><rect x="69" y="98" width="9" height="26" rx="1"/>
            <path d="M60 86 L78 62 L86 68 L68 86 Z"/>
          </g>
          <path d="M59 103h5M59 107h5M71 106h4" fill="none" stroke="#574C3F" stroke-width="1" stroke-linecap="round"/>
        </svg></div>
          <div class="story-body">
          <p class="story-step"><span>02</span> The gap</p>
        <h3>Few places to turn</h3>
        <p>Students lacked good resources and people to reach out to. In the small world of IB tuition, few centres offered a tailored approach where students could grow both their skill and their love for the subject.</p>
          </div>
          </div>
        </li>
        <li class="story-slide" aria-roledescription="slide" aria-label="03 of 04: The insight" aria-hidden="true">
          <div class="story-card">
          <div class="story-visual"><svg viewBox="0 0 200 134" aria-hidden="true">
          <g fill="none" stroke="#B9A590" stroke-width="1.3" stroke-linecap="round" stroke-dasharray="2 4"><path d="M100 54 V30M86 56 L72 36M114 56 L128 36M76 62 L56 52M124 62 L144 52"/></g>
          <g fill="#F6F3EC" stroke="#574C3F" stroke-width="1.4" stroke-linejoin="round">
            <path d="M100 74 C86 64 66 62 46 68 V116 C66 110 86 112 100 122 Z"/>
            <path d="M100 74 C114 64 134 62 154 68 V116 C134 110 114 112 100 122 Z"/>
          </g>
          <path d="M100 74 V122" stroke="#574C3F" stroke-width="1.4"/>
          <g fill="none" stroke="#B9A590" stroke-width="1.1" stroke-linecap="round"><path d="M56 80 C70 76 82 77 92 82M56 89 C70 85 82 86 92 91M56 98 C70 94 82 95 92 100M108 82 C118 77 130 76 144 80M108 91 C118 86 130 85 144 89M108 100 C118 95 130 94 144 98"/></g>
          <g fill="#B9A590" stroke="#574C3F" stroke-width="1.3" stroke-linejoin="round">
            <path d="M34 14 h34 a5 5 0 0 1 5 5 v14 a5 5 0 0 1 -5 5 h-20 l-8 7 v-7 h-6 a5 5 0 0 1 -5 -5 v-14 a5 5 0 0 1 5 -5 z"/>
          </g>
          <path d="M41 22h24M41 28h16" fill="none" stroke="#574C3F" stroke-width="1.2" stroke-linecap="round"/>
          <g fill="none" stroke="#574C3F" stroke-width="1.3"><circle cx="150" cy="26" r="14" fill="#B9A590"/><ellipse cx="150" cy="26" rx="6" ry="14"/><path d="M136 26h28M139 18h22M139 34h22"/></g>
          <g fill="#574C3F"><circle cx="100" cy="24" r="2"/><circle cx="64" cy="32" r="1.4" fill="#B9A590"/></g>
        </svg></div>
          <div class="story-body">
          <p class="story-step"><span>03</span> The insight</p>
        <h3>Humanities must be experienced</h3>
        <p>Lucas found that Language &amp; Literature, like the other humanities, cannot be learned from textbooks alone. His lessons draw on real-life contexts, so students see why what they learn matters.</p>
          </div>
          </div>
        </li>
        <li class="story-slide" aria-roledescription="slide" aria-label="04 of 04: The centre" aria-hidden="true">
          <div class="story-card">
          <div class="story-visual"><img src="assets/emblem.png" alt="" width="196" height="240" loading="lazy"></div>
          <div class="story-body">
          <p class="story-step"><span>04</span> The centre</p>
        <h3>Ink &amp; Quill</h3>
        <p>We started the centre to share this way of teaching and learning, in the hope that more students fall in love with the humanities.</p>
          </div>
          </div>
        </li>
        </ol>
        <button class="story-arrow story-arrow--prev" type="button" aria-label="Previous step" hidden><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M10 3 5 8l5 5"/></svg></button>
        <button class="story-arrow story-arrow--next" type="button" aria-label="Next step"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M6 3l5 5-5 5"/></svg></button>
      </div>
    </div>
    <div class="pedagogy">
      <p class="label">Our pedagogy</p>
      <p class="pedagogy-line">Most teachers teach subjects.<br><em>We teach students.</em></p>
      <p class="pedagogy-text">Our lessons go beyond teaching the subject. We build a connection between the student, the teacher and the subject, and that connection is what creates a passion for the subject and the drive to do well.</p>
      <ul class="pedagogy-points">
        <li><h3>Relatable and engaging</h3><p>Lessons begin from what students already know, so the subject feels approachable.</p></li>
        <li><h3>Grounded in real life</h3><p>Every text and idea is tied to real-world contexts, so the learning feels relevant.</p></li>
        <li><h3>Built on connection</h3><p>Student, teacher and subject come together, turning lessons into an experience rather than a syllabus.</p></li>
      </ul>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div>
      <div class="band-head">
        <h2>Where the discussion happens</h2>
        <p class="measure">Every class is built around conversation: reading closely, testing ideas against each other, and arguing them out together.</p>
      </div>
      <div class="gallery">
        <figure class="gallery-main"><img src="assets/photos/class-main.jpg" alt="Two students giving a thumbs up in the classroom beside a screen showing a classmate joining from outdoors, with an inset of the whole class around the table" width="1224" height="816"></figure>
        <figure><img src="assets/photos/class-1.jpg" alt="Students around a table during a class, with tablets, a whiteboard of notes and one person standing with a book" width="1280" height="960" loading="lazy"></figure>
        <figure><img src="assets/photos/class-2.jpg" alt="A class group smiling for a photo, with one student joining by video call on a laptop" width="1280" height="960" loading="lazy"></figure>
        <figure><img src="assets/photos/class-3.jpg" alt="Three people from a class smiling in the classroom" width="1280" height="960" loading="lazy"></figure>
      </div>
{schools_html()}
    </div>
  </div>
</section>

{testimonials_html()}

{home_subjects()}

{cta()}"""

page("index.html", "Ink &amp; Quill | IB Tuition Specialists in Singapore",
     "IB Diploma tuition in English A Language and Literature, Literature, Business Management, Economics, Geography, Psychology and Mathematics, at SL and HL.",
     home, "index.html")

# --------------------------------------------------------------- Classes
classes = f"""<section class="page-head page-head--photo">
  <div class="wrap">
    <p class="label">Classes</p>
    <h1>IB Diploma subjects</h1>
    <ul class="class-features">
      <li class="class-feature">
        <div class="class-feature-art"><svg viewBox="0 0 120 120" aria-hidden="true">
            <rect x="14" y="20" width="92" height="92" rx="5" fill="#F6F3EC" stroke="#574C3F" stroke-width="1.6"/>
            <path d="M14 33 V25 a5 5 0 0 1 5 -5 h82 a5 5 0 0 1 5 5 V33 Z" fill="#B9A590" stroke="#574C3F" stroke-width="1.6" stroke-linejoin="round"/>
            <rect x="88.5" y="34.5" width="11" height="75" rx="2" fill="#B9A590" fill-opacity="0.28"/>
            <text x="22" y="43" text-anchor="middle" font-family="Georgia, serif" font-size="7.5" fill="#574C3F" font-weight="400">S</text><text x="34" y="43" text-anchor="middle" font-family="Georgia, serif" font-size="7.5" fill="#574C3F" font-weight="400">M</text><text x="46" y="43" text-anchor="middle" font-family="Georgia, serif" font-size="7.5" fill="#574C3F" font-weight="400">T</text><text x="58" y="43" text-anchor="middle" font-family="Georgia, serif" font-size="7.5" fill="#574C3F" font-weight="400">W</text><text x="70" y="43" text-anchor="middle" font-family="Georgia, serif" font-size="7.5" fill="#574C3F" font-weight="400">T</text><text x="82" y="43" text-anchor="middle" font-family="Georgia, serif" font-size="7.5" fill="#574C3F" font-weight="400">F</text><text x="94" y="43" text-anchor="middle" font-family="Georgia, serif" font-size="7.5" fill="#36302A" font-weight="700">S</text>
            <path d="M16 47.5h88" stroke="#B9A590" stroke-width="0.8"/>
            <circle cx="58" cy="56" r="1.5" fill="#B9A590"/><circle cx="70" cy="56" r="1.5" fill="#B9A590"/><circle cx="82" cy="56" r="1.5" fill="#B9A590"/><rect x="88.5" y="50.5" width="11" height="11" rx="2" fill="#B9A590"/><circle cx="94" cy="56" r="2.1" fill="#36302A"/><circle cx="22" cy="68" r="1.5" fill="#B9A590"/><circle cx="34" cy="68" r="1.5" fill="#B9A590"/><circle cx="46" cy="68" r="1.5" fill="#B9A590"/><circle cx="58" cy="68" r="1.5" fill="#B9A590"/><circle cx="70" cy="68" r="1.5" fill="#B9A590"/><circle cx="82" cy="68" r="1.5" fill="#B9A590"/><rect x="88.5" y="62.5" width="11" height="11" rx="2" fill="#B9A590"/><circle cx="94" cy="68" r="2.1" fill="#36302A"/><circle cx="22" cy="80" r="1.5" fill="#B9A590"/><circle cx="34" cy="80" r="1.5" fill="#B9A590"/><circle cx="46" cy="80" r="1.5" fill="#B9A590"/><circle cx="58" cy="80" r="1.5" fill="#B9A590"/><circle cx="70" cy="80" r="1.5" fill="#B9A590"/><circle cx="82" cy="80" r="1.5" fill="#B9A590"/><rect x="88.5" y="74.5" width="11" height="11" rx="2" fill="#B9A590"/><circle cx="94" cy="80" r="2.1" fill="#36302A"/><circle cx="22" cy="92" r="1.5" fill="#B9A590"/><circle cx="34" cy="92" r="1.5" fill="#B9A590"/><circle cx="46" cy="92" r="1.5" fill="#B9A590"/><circle cx="58" cy="92" r="1.5" fill="#B9A590"/><circle cx="70" cy="92" r="1.5" fill="#B9A590"/><circle cx="82" cy="92" r="1.5" fill="#B9A590"/><rect x="88.5" y="86.5" width="11" height="11" rx="2" fill="#B9A590"/><circle cx="94" cy="92" r="2.1" fill="#36302A"/><circle cx="22" cy="104" r="1.5" fill="#B9A590"/><circle cx="34" cy="104" r="1.5" fill="#B9A590"/><circle cx="46" cy="104" r="1.5" fill="#B9A590"/><circle cx="58" cy="104" r="1.5" fill="#B9A590"/><circle cx="70" cy="104" r="1.5" fill="#B9A590"/><circle cx="82" cy="104" r="1.5" fill="#B9A590"/>
            <g fill="#F6F3EC" stroke="#574C3F" stroke-width="1.6" stroke-linecap="round"><path d="M38 14v12M82 14v12"/></g>
          </svg></div>
        <p>Weekly 2-Hour Classes</p>
      </li>
      <li class="class-feature">
        <div class="class-feature-art"><svg viewBox="0 0 120 120" aria-hidden="true">
            <g fill="#ECE4DA" stroke="#574C3F" stroke-width="1.4">
              <circle cx="60" cy="18" r="9"/><circle cx="99" cy="44" r="9"/><circle cx="88" cy="91" r="9"/><circle cx="32" cy="91" r="9"/><circle cx="21" cy="44" r="9"/>
            </g>
            <circle cx="60" cy="60" r="30" fill="#F6F3EC" stroke="#574C3F" stroke-width="1.6"/>
            <circle cx="60" cy="60" r="25" fill="none" stroke="#B9A590" stroke-width="0.8"/>
            <g fill="#F6F3EC" stroke="#574C3F" stroke-width="1.2" stroke-linejoin="round">
              <path d="M60 56 C54 52 47 52 42 54 V68 C47 66 54 66 60 70 Z"/><path d="M60 56 C66 52 73 52 78 54 V68 C73 66 66 66 60 70 Z"/>
            </g>
            <path d="M46 58.5c4-1.2 7-1 10 .8M46 62.5c4-1.2 7-1 10 .8M64 59.3c3-1.8 6-2 10-.8M64 63.3c3-1.8 6-2 10-.8" fill="none" stroke="#B9A590" stroke-width="0.9" stroke-linecap="round"/>
          </svg></div>
        <p>Small Group Classes</p>
      </li>
      <li class="class-feature">
        <div class="class-feature-art"><svg viewBox="0 0 120 120" aria-hidden="true">
            <path d="M18 34 h52 a8 8 0 0 1 8 8 v24 a8 8 0 0 1 -8 8 h-30 l-12 11 v-11 h-10 a8 8 0 0 1 -8 -8 v-24 a8 8 0 0 1 8 -8 z" fill="#F6F3EC" stroke="#574C3F" stroke-width="1.6" stroke-linejoin="round"/>
            <path d="M24 48h40M24 57h28" stroke="#B9A590" stroke-width="1.6" stroke-linecap="round"/>
            <path d="M58 56 h44 a8 8 0 0 1 8 8 v20 a8 8 0 0 1 -8 8 h-6 v10 l-11 -10 h-27 a8 8 0 0 1 -8 -8 v-20 a8 8 0 0 1 8 -8 z" fill="#B9A590" stroke="#574C3F" stroke-width="1.6" stroke-linejoin="round"/>
            <g fill="#36302A"><circle cx="70" cy="74" r="2.6"/><circle cx="80" cy="74" r="2.6"/><circle cx="90" cy="74" r="2.6"/></g>
            <g stroke="#574C3F" stroke-width="1.6" stroke-linecap="round"><path d="M96 16v10M91 21h10M104 30l4 4M88 30l-4 4"/></g>
            <circle cx="96" cy="38" r="1.6" fill="#B9A590"/>
          </svg></div>
        <p>Interactive &amp; Engaging</p>
      </li>
    </ul>
  </div>
</section>

<section class="band band--linen">
  <div class="wrap subject-groups">
    {subject_cards()}
  </div>
</section>

<section class="band">
  <div class="wrap cols">
    <p class="label">Joining</p>
    <div class="stack">
      <h2>Class times and fees</h2>
      <p class="measure">Each subject page lists its class slots. For fees, or a time that is not listed, send us an enquiry with your subjects, levels and year of study.</p>
      <div class="actions" style="margin-top: 0.6rem;"><a class="btn" href="contact.html">Send an enquiry</a></div>
    </div>
  </div>
</section>"""

page("classes.html", "Subjects and Classes at Ink &amp; Quill",
     "IB Diploma classes in English A Language and Literature, Literature, Business Management, Economics, Geography, Psychology and Mathematics, at Standard and Higher Level.",
     classes, "classes.html")

for x in SUBJECTS:
    plain = x["name"].replace("&amp;", "and")
    page(f"classes/{x['slug']}.html", f"IB {x['name']} | Ink &amp; Quill",
         f"IB {plain} tuition at Ink and Quill: what we cover, how it is assessed, and class slots.",
         subject_page(x), "classes.html", root="../")

# ---------------------------------------------------------------- Guides
guides = f"""<section class="page-head">
  <div class="wrap">
    <p class="label">Guides and blog</p>
    <h1>Read better. <em>Write better.</em></h1>
    <p class="lede">Practical guides to IB English from our tutors. They are free to read and written to be used the night before a deadline.</p>
  </div>
</section>

<section class="band band--linen">
  <div class="wrap">
    <div class="grid-3">
      {guide_cards()}
    </div>
  </div>
</section>

{cta()}"""

if SHOW_GUIDES:
    page("guides.html", "Ink &amp; Quill Guides and Blog",
         "Free guides to IB English Language and Literature and Literature: Paper 1, Paper 2, the Individual Oral and the HL Essay.",
         guides, "guides.html")

    for g in GUIDES:
        article = f"""<article class="article">
      <header>
        <p class="meta"><span>{g['kind']}</span><span>{g['minutes']} min read</span></p>
        <h1>{g['title']}</h1>
        <p class="lede">{g['summary']}</p>
      </header>
      <div class="prose">{g['body']}</div>
      <footer>
        <a class="more" href="../guides.html">All guides</a>
        <a class="btn" href="../contact.html">Ask about classes</a>
      </footer>
    </article>"""
        page(f"guides/{g['slug']}.html", f"{g['title']} | Ink &amp; Quill", g["summary"], article, "guides.html", root="../")

else:
    # remove any guide pages left from an earlier build
    import shutil
    (OUT / "guides.html").unlink(missing_ok=True)
    shutil.rmtree(OUT / "guides", ignore_errors=True)



def tutor_profiles():
    out = []
    for t in TUTORS:
        quals = "".join(f"<li>{q}</li>" for q in t["qualifications"])
        about = "".join(f"<p>{para}</p>" for para in t["about"])
        quote = f"""
        <blockquote class="tutor-quote">
          <p>&ldquo;{t['quote']}&rdquo;</p>
          <cite>{t['name']}</cite>
        </blockquote>""" if t.get("quote") else ""
        out.append(f"""<article class="tutor" id="{tutor_anchor(t['name'])}">
      <div class="tutor-top">
        <figure class="tutor-photo"><img src="{t['photo']}" alt="{t['photo_alt']}" width="1000" height="1000"></figure>
        <div class="tutor-side">
          <header class="tutor-head">
            <h2>{t['name']}</h2>
            <p class="tutor-role">{t['role']}</p>
          </header>
          <div class="tutor-quals">
            <p class="label">Qualifications</p>
            <ul>{quals}</ul>
          </div>
        </div>
      </div>
      <div class="tutor-about">{about}</div>{quote}
    </article>""")
    return "\n    ".join(out)


tutor_page = f"""<section class="page-head page-head--dark">
  <div class="wrap">
    <h1>Tutor Profile</h1>
    <p class="lede">Get to know the people behind Ink &amp; Quill. Here you can read about each tutor&rsquo;s background, qualifications and approach to teaching, so you know exactly who you will be learning from before your first lesson.</p>
  </div>
</section>

<section class="tutor-page">
  <div class="wrap">
    {tutor_profiles()}
  </div>
</section>

{cta()}"""

page("tutor.html", "Our Tutor | Ink &amp; Quill",
     "Meet Lucas, co-founder and head tutor at Ink and Quill: 44/45 IB, three years of teaching experience and over 60 students taught.",
     tutor_page, "tutor.html")

# -------------------------------------------------------------------- FAQ
FAQS = [
    ("Subjects and courses", [
        ("Which subjects do you teach?",
         '<p>We teach eight IB Diploma subjects: English A: Language &amp; Literature, English A: Literature, Business Management, Economics, Geography, Psychology, Mathematics: Analysis &amp; Approaches, and Mathematics: Applications &amp; Interpretation. You can see what we cover in each on the <a href="classes.html">classes page</a>.</p>'),
        ("Do you teach Standard Level and Higher Level?",
         "<p>Yes. Every subject is taught at both Standard Level (SL) and Higher Level (HL). HL students also prepare for the extra components their course requires, such as Paper 3 or the HL Essay.</p>"),
        ("What is the difference between English A: Language &amp; Literature and English A: Literature?",
         "<p>Both courses study literary works and share the same assessment structure. Language &amp; Literature also studies non-literary texts, such as advertisements, speeches, articles and cartoons. Literature focuses only on literary works: poetry, prose, drama and works in translation.</p>"),
        ("What is the difference between Maths: Analysis &amp; Approaches and Applications &amp; Interpretation?",
         "<p>Analysis &amp; Approaches puts more weight on algebra, calculus and proof, and Paper 1 is taken without a calculator. Applications &amp; Interpretation puts more weight on statistics, modelling and using technology to solve problems in context.</p><p>Some university courses, particularly in mathematics, engineering and the physical sciences, ask for Analysis &amp; Approaches at HL. Check the entry requirements of the courses you are interested in before you choose.</p>"),
        ("My school is teaching a new syllabus. Do your classes follow it?",
         "<p>Yes. We teach the course that your exam session follows. The IB is revising several subjects. Psychology, for example, has a new course first examined in May 2027. Tell us your exam year when you message us and we will make sure your classes match it.</p>"),
        ("Do you help with internal assessments and coursework?",
         "<p>Yes. We guide students through each subject's internally assessed work: the Individual Oral and HL Essay in English, the Business Management research project, the Economics portfolio, the Geography fieldwork investigation, the Psychology research proposal and the mathematical exploration. We help you plan, structure and improve your work. The work you submit must be your own.</p>"),
    ]),
    ("Our classes", [
        ("What are your classes like?",
         "<p>Our classes are interactive and built around discussion. You do much of the talking: you test your ideas against other students', learn to defend them, and get feedback you can act on straight away. The aim is to understand how each subject builds an argument, so you can make that argument yourself in the exam.</p>"),
        ("Who teaches the classes?",
         "<p>Classes are led by experienced tutors who know the IB Diploma courses and their assessments well.</p>"),
        ("When do classes run?",
         '<p>Each subject page lists its class slots, with the level, day, time and format. If a subject does not show any slots yet, <a href="contact.html">message us</a> and we will tell you the current timetable.</p>'),
    ]),
    ("Joining", [
        ("How do I enquire or sign up?",
         '<p>The quickest way is WhatsApp. The button on our <a href="contact.html">contact page</a> opens a message ready to send. Fill in the student&rsquo;s name, school and year, and the subjects and levels, and we will reply with the next step. You can also email us at <a href="mailto:admin@inqedu.com">admin@inqedu.com</a>.</p>'),
        ("How much are the classes?",
         '<p>Fees depend on the subject and level. <a href="contact.html">Message us</a> with the subjects you are interested in and we will send you the current fees.</p>'),
        ("Can students join in the middle of the course?",
         "<p>Message us with the student&rsquo;s year of study and subjects. We will let you know which classes have places and how we can help you catch up on what has already been covered.</p>"),
    ]),
]


def faq_html():
    groups = []
    for heading, items in FAQS:
        qs = "".join(f"""
          <details class="faq">
            <summary>{q}</summary>
            <div class="faq-answer">{a}</div>
          </details>""" for q, a in items)
        groups.append(f"""<div class="cols">
      <p class="label">{heading}</p>
      <div class="faq-list">{qs}
      </div>
    </div>""")
    return f"""<section class="band" id="faq">
  <div class="wrap">
    <div class="band-head">
      <h2>Frequently asked questions</h2>
      <p class="measure">If your question is not answered here, message us on WhatsApp.</p>
    </div>
    <div class="faq-groups">
    {"""
    """.join(groups)}
    </div>
  </div>
</section>"""


# --------------------------------------------------------------- Contact
contact = f"""<section class="page-head">
  <div class="wrap">
    <p class="label">Contact</p>
    <h1>Message us <em>on WhatsApp</em></h1>
    <p class="lede">The quickest way to reach us is WhatsApp. Tap the button and a message opens, ready to send. Add a few details and we will reply with class times and the next step.</p>
  </div>
</section>

<section class="band band--linen">
  <div class="wrap contact">
    <div class="wa-card">
      <p class="label">WhatsApp</p>
      <p class="wa-number">{WHATSAPP_DISPLAY}</p>
      <div class="actions"><a class="btn" href="{whatsapp_link()}">Chat with us on WhatsApp</a></div>
      <div class="wa-preview">
        <p class="label">Your message will start like this</p>
        <blockquote>Hi Ink &amp; Quill! I&rsquo;d like to find out more about your IB classes.<br><br>Student&rsquo;s name:<br>School and year of study:<br>Subject(s) and level (SL or HL):</blockquote>
        <p class="small">You can edit it before you send it.</p>
      </div>
    </div>
    <aside class="stack">
      <h2 style="font-size: 1.5rem;">Prefer email?</h2>
      <dl class="details">
        <div><dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div>
      </dl>
    </aside>
  </div>
</section>

{faq_html()}"""

page("contact.html", "Contact Ink &amp; Quill",
     "Message Ink and Quill on WhatsApp or by email, and read answers to common questions about IB tuition.",
     contact, "contact.html")

# --------------------------------------------------------- Search engines
import re
import datetime
today = datetime.date.today().isoformat()
urls = "".join(f"  <url><loc>{clean_url(pth)}</loc><lastmod>{today}</lastmod></url>\n" for pth in BUILT_PAGES)
(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + '</urlset>\n', encoding="utf-8")
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")

print("Built", len(list(OUT.rglob("*.html"))), "pages into", OUT)
