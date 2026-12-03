"""One-Line Office Joke Laugh-Off entry.

Build notes -- candidates drafted and scored against the five judge
criteria, in order: (1) one-line office joke centred on a meeting, a
manager, a deadline, a cubicle or a commute; (2) earns a real laugh on
first read, the kind a colleague repeats by the coffee machine;
(3) fresh twist, not a recycled printer / meeting / Monday punchline;
(4) one tight line, every word works, no setup throat-clearing and no
explained punchline; (5) lands for anyone who has sat in an open-plan
office this year, without being spelled out.

Candidate A (starting point, supplied in the brief):
    "Our standup is fifteen minutes now, because they took the chairs
    away; the updates still take an hour."
    (1) strong, meeting at the centre. (2) decent laugh, the chairs
    gag lands. (3) WEAK: the core premise -- a standup that runs long
    -- is the single most recycled meeting joke there is; only the
    chairs twist is fresh. (4) tight enough. (5) strong.
    Verdict: solid, but criterion 3 is its ceiling.

Candidate B:
    "My manager scheduled a meeting to discuss why we have too many
    meetings, then rescheduled it twice."
    (1) strong. (2) mild smile at best. (3) FAIL: the
    meeting-about-meetings joke is a decade old. (4) tight.
    Verdict: reject, recycled.

Candidate C:
    "The office moved to hot-desking, so now I spend my commute
    looking for the chair I left my jacket on."
    (1) commute and cubicle both present. (2) weak, more wry than
    funny. (3) middling. (4) the first clause is setup throat-clearing.
    Verdict: reject, low laugh.

Candidate D:
    "Our deadline moved up so often HR listed it as a recurring
    meeting."
    (1) strong, deadline at the centre. (2) good chuckle.
    (3) decent twist, deadline-as-calendar-event is not a standard
    punchline. (4) tight. (5) strong.
    Verdict: good, keep as a fallback.

Candidate E:
    "I asked my manager for a raise and he gave me a standing desk,
    so now I earn more upright."
    (1) manager at the centre. (2) pun-level smile, not a laugh.
    (3) the standing-desk pun is not fresh. (4) tight.
    Verdict: reject, pun not laugh.

Candidate F:
    "My manager calls it an open-door policy, but his calendar is
    booked until March."
    (1) strong, manager at the centre. (2) good, relatable sting.
    (3) middling: open-door-policy jokes are common, the calendar
    twist only partly saves it. (4) tight. (5) strong.
    Verdict: decent, behind D.

Candidate G:
    "The deadline was Friday, then Monday, then 'as soon as
    possible', which is office for never."
    (1) strong, deadline at the centre. (2) good laugh, the slide
    from Friday to never is felt. (3) good twist, ASAP-means-never is
    not a standard punchline. (4) WEAK: the tail explains the joke
    ("which is office for never") instead of letting it land; also a
    list structure, slightly loose. (5) strong.
    Verdict: good idea, flawed build.

Candidate H (new, built to beat A):
    "My manager said the deadline is flexible, then flexed it into
    yesterday."
    (1) strong, manager AND deadline both at the centre. (2) strong:
    "flexed it into yesterday" is a snappy reversal, the laugh comes
    from the word doing double duty and the direction going backwards
    in time. (3) strong: "flexible deadline" wordplay that bends the
    wrong way is not a punchline a practised reader has met.
    (4) very tight, 71 characters, every word works. (5) strong.
    Verdict: beats A on criteria 2, 3 and 4. New leader.

Decision: H wins over A. A stays as the fallback. H will be revised
once more before finalising (see REVISION note below).

REVISION 1 -- H as written says "flexed it into yesterday". The verb
"flexed" already carries the joke, but "into yesterday" reads
slightly off; "back to yesterday" makes the backwards-in-time move
explicit and lands harder, and the word "so" tightens the cause and
effect. Revised line:
    "My manager said the deadline was flexible, so he flexed it back
    to yesterday."
76 characters. Scoring again: (1) manager + deadline, strong.
(2) stronger laugh, the reversal is now unmistakable. (3) still
fresh. (4) tighter, "so" earns its place. (5) unchanged, strong.
One more revision pass to follow: check whether "yesterday morning"
beats "yesterday" for specificity.

REVISION 2 -- two tweaks weighed. (a) "yesterday morning" instead of
"yesterday": rejected, the extra word is garnish, "yesterday" alone
is already impossible and funnier for being bare; criterion 4 says
every word must work. (b) "called the deadline flexible, then
flexed it back to yesterday" instead of "said the deadline was
flexible, so he flexed it back to yesterday": ACCEPTED. "Called"
drops the slack word "was", "then" gives the reversal a clean beat,
and the line shortens from 77 to 74 characters with nothing lost.
Final line:
    "My manager called the deadline flexible, then flexed it back to
    yesterday."
(1) manager + deadline at the centre. (2) the reversal lands on the
first read and repeats well at the coffee machine. (3) the
flexible-deadline wordplay bending backwards in time is not a
punchline a practised reader has met. (4) 74 characters, no setup,
no explanation. (5) every office worker has met the moving deadline.
"""

JOKE = (
    "My manager called the deadline flexible, then flexed it back to "
    "yesterday."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Check the competition gate: 1-200 chars, exactly one line,
    no leading or trailing whitespace, not only whitespace."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not (1 <= len(text) <= 200):
        raise ValueError(
            "entry must be 1-200 characters, got %d" % len(text)
        )
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    return True


def main():
    validate(JOKE)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    print("Wrote %d characters to %s" % (len(JOKE), OUTPUT_PATH))


if __name__ == "__main__":
    main()
