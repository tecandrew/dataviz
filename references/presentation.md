# Presentation and delivery

Read this when the deliverable is a deck or a meeting rather than a notebook, dashboard, or
app. The chart is necessary; the framing around it is what makes it act.

## Contents

- [The first thirty seconds](#the-first-thirty-seconds)
- [Every slide has a job](#every-slide-has-a-job)
- [Seven alignment structures](#seven-alignment-structures)
- [Slide layouts](#slide-layouts)
- [Storyboarding worksheet](#storyboarding-worksheet)
- [Mixed technical rooms](#mixed-technical-rooms)
- [Handling pushback](#handling-pushback)
- [Recovering a lost audience](#recovering-a-lost-audience)

## The first thirty seconds

Decision-makers develop the ability to judge fast because they have to, and they apply it to
your deck. You have roughly thirty seconds to establish that your point matters.

The common failure is data-dumping without aligning the room first: straight into the weeds,
or an insight with no statement of what it solves. If the room does not know what problem
they are here to discuss, the insight cannot land. It is a diagnosis delivered before anyone
named the symptoms.

Frame the problem clearly and upfront. Slide 1 answers three questions:

1. What exactly are we here to solve?
2. What parts of the problem are in scope?
3. What should people be listening for?

Without that frame the audience either reverse-engineers your point while you talk, missing
half of it, or disengages. Not because they are lazy. Because their attention is fragmented
across other decisions with real consequences, and anything requiring decode effort loses.

A useful test: imagine six different stakeholders in the room (CMO, PM, marketing lead,
analyst, sales director, finance controller) reading only your first slide. If each walks
away with a different conclusion about what to do, the frame is missing.

## Every slide has a job

Every slide earns its place, and the audience should be able to tell what its job is within
seconds. Show the impact the work enables, not the work you did. Insight gets promoted;
effort does not.

Seven functional purposes. Match each slide to exactly one:

| Purpose | Job | Failure mode |
| --- | --- | --- |
| **Point** | Stakes out the single most important idea; where we are headed and why now | Multiple competing points |
| **Proof** | The one or two signals that move belief | Dumping the whole model; volume instead of precision |
| **Risk** | What could go wrong, with consequence and urgency | Fear without foresight, or vague hand-waving |
| **Decision** | The fork in the road: options, trade-offs, the ask | The audience has to ask what you want from them |
| **Context** | Just enough history to make the insight click | Over-explaining |
| **Progress** | What is done, what is next, where blockers are | Status theater with no accountability |
| **Impact** | What changed as a result of an action | Clean and dramatic is the standard; anything less is a Progress slide |

If a slide does not map to one of these, cut it.

## Seven alignment structures

Cognitive patterns for shaping how the audience processes and reaches alignment. Several
deliberately hold the conclusion back so the room participates in forming it, which is what
makes the decision stick.

**1. Problem → Question → Goal.** New analysis or investigation. Problem in business terms
(what is at stake, what is not working). The central analytical question, specific and framed
from a decision lens. The goal: the insight, decision, or alignment you are working toward.
Design: three horizontal blocks or a three-step arrow to show progression.

**2. Situation → Complication → Resolution.** Something was working, then shifted; you use
that to justify a recommendation or course correction. Baseline, then the friction or anomaly
that changed the picture, then the proposed path. Design: "Then → Now → What's next."

**3. Recap → What's New → Today's Focus.** Reconnecting the room to work in motion. Enough
recap to reorient without rehashing, what has changed since, and the purpose of today's
conversation. Design: three cards headed "Previously", "Since Then", "Now".

**4. Hypothesis → Test → (hold the result).** You tested a belief and the result needs
discussion rather than a verdict. State the assumption, the method or variation, then open
what you are unpacking together. Design: build the slide around the hypothesis so it is the
first thing read and the last thing remembered.

**5. Objective → Options → (hold trade-offs).** Structuring a choice. Objective first,
constraint-aware and business-first. Two or three genuinely distinct paths. Then open the
trade-off conversation. Design: objective as a question at the top, branching layout beneath.

**6. What → So What → (hold Now What).** You found something worth surfacing. The signal,
then the implication and what it affects or challenges, then leave the next move to the room.
Design: start bold with the What; Now What belongs to the room, not to your first slide.

**7. Vision → Evidence → (hold priorities).** Connecting long-term direction to present
focus. The strategic direction, what the data shows today, then let the room define the
priorities. Design: highlight the vision; it is the thing to align on first.

Each structure has a matching spoken script pattern: name what prompted the work, state the
central question, then preview the three things you will cover. Rehearsing that opening is
worth more than polishing the appendix.

## Slide layouts

Structure determines how the audience processes the content. The wrong layout makes them
work harder.

| Layout | When | Guidelines |
| --- | --- | --- |
| **Chart center** | One powerful insight deserving full attention | Generous white space, title frames the insight, nothing secondary competing |
| **Chart left + text right** | Complex analysis needing explanation | Roughly 60/40. Text carries methodology, assumptions, conclusions. Keep it scannable |
| **Chart left + annotations** | Walking through points or anomalies in sequence | Consistent A/B/C or 1/2/3 markers matching your verbal flow. Concise labels; detail happens verbally |
| **Dual chart comparison** | Before/after, A/B tests, competitive | Identical scales and formatting, equal visual weight, consistent colors |
| **Annotated center** | One central chart, several supporting highlights | Clear markers, labels outside the plot area where possible, each annotation short |

Deck design philosophy: less is more. One consistent design language, applied minimally. Data
visualization already brings plenty of detail, so the slide should stay simple. A single
design element anchored in a corner or along one edge gives cohesion without competing.

## Storyboarding worksheet

Plan the narrative before building a single chart. This structure also works well as an LLM
prompt scaffold when generating charts.

1. **Purpose & audience** — What question am I answering? Who is the audience (executives,
   middle managers, fellow analysts, general public)? Audience notes including sensitivities.
   Context, timeframe, stakes (low/medium/high), why now.
2. **Key message** — One sentence. This is the takeaway sentence from the main skill.
3. **Data & evidence** — What data, what caveats. Then the insight hierarchy: primary insight
   (one sentence), supporting proof points, context notes, and interesting-but-nonessential
   findings. That last bucket exists so you have somewhere to put the things you must not
   include.
4. **Narrative outline** — Four beats, each with an assigned chart type:
   - Context / hook: why this matters, set the baseline
   - Exploration / conflict: what the data shows, comparisons, anomalies
   - Insight / climax: the finding tied to the key question
   - Action / resolution: what should happen next
5. **Design plan** — Global notes: palette, fonts, layout family.
6. **Call to action** — What should the audience do with this?

## Mixed technical rooms

Cognitive load multiplies in a mixed audience. One unfamiliar term forces some listeners to
translate while others move ahead.

Lead with the point, layer the proof. Start with an outcome everyone values, then layer the
analysis that produced it. Deeper slides let specialists dig without losing anyone.

Sequence a story problem-first, not method-first:

```
1. Daily active users fell 20% last month              observation
2. That drop risks a $1.4M revenue hit this quarter    stakes
3. Query shows an iOS-17 onboarding bug blocks sign-ups  cause
4. The bug explains the entire 20% drop we measured    linkage
5. Ship a hot-fix for the onboarding flow within 24h   action
```

**Gauging audience fluency.** Read the signals rather than guessing. High technical fluency
looks like: using "confidence interval", "outlier", "lift" correctly and casually; naming
statistical methods unprompted; asking for metric definitions proactively; questioning your
assumptions ("did you control for seasonality?"); asking for the SQL or the join logic;
questioning sample size and variance; skimming the summary and jumping to chart 12; asking
for appendix slides before you mention them. The more of these you see, the more detail
you should have ready and the less you should simplify.

## Handling pushback

Executive pushback reveals priorities and decision criteria. They challenge analysis to
prevent costly mistakes, not to create discomfort. Interpret the pressure rather than
reacting to it, and answer the underlying concern rather than the surface question.

**Credibility pressure: "How do you know this is true?"** They are testing whether your
numbers, logic, and judgment hold up, and imagining defending your analysis to a board or a
regulator. Follow-up questions signal serious consideration. Defensive responses backfire,
because they want to understand your thinking process, not just your conclusion.

> Acknowledge: "That's a fair challenge."
> Validate: "The data comes from [source] and we cross-referenced it with [method]."
> Bound: "This covers [scope] and assumes [assumptions]. We've flagged [risks] for follow-up."

Specificity beats reassurance. "1,200 customer surveys last month plus 90 days of NPS from
the support system" lands where "our methodology follows industry standards" does not.

**Priority pressure: "Why does this matter right now?"** Means "why this instead of
everything else?" Focus on timing, not just size. "$2M, and we lose $50K monthly by delaying"
beats "$2M."

> Acknowledge timing is the crux → Connect: what delay costs vs what moving now gains →
> Frame: comparative advantage against the other options in time, resources, impact.

**Organizational pressure: "How does this affect our system?"** People, processes, team
dynamics, political friction, coordination overhead. Dismissing these as implementation
details signals you have not thought about the real world.

> Acknowledge → Surface the stakeholders mapped and the barriers identified →
> Address: who you are aligning, how changes are sequenced, how adoption gets monitored.

## Recovering a lost audience

Disengagement is feedback, not failure: the audience is telling you they do not see the
connection between your content and their priorities. Three causes, each with its own tells:

- **Content overload** — confused expressions, "go back a slide", questions about basic
  terms, silence when you ask for questions.
- **Relevance gap** — devices, side conversations, "that's interesting, but...", checking the
  time.
- **Pacing problems** — fidgeting, "can we skip to...", glazed eyes, glances at the agenda.

Recovery strategies:

1. **Reset question.** A specific question that requires engaging with what you just covered.
   "Does this pattern match what you're seeing in your region?" Generic "any questions?" is
   too easy to ignore.
2. **Relevance bridge.** "Let me connect this to [their priority]. This shows [insight],
   which means for your [goal], you should consider [action]."
3. **Simplification pivot.** "I'm covering a lot. Let me distill it: [one sentence]." Shows
   awareness and gives permission to admit being lost.
4. **Interactive moment.** Show of hands, 30 seconds to write down a concern, invite
   disagreement. Brief, with a clear purpose.
5. **Agenda reset.** "I have six more slides but I'm sensing we should spend more time here."
   Gives the room agency.

Build engagement in proactively rather than only recovering: one interactive moment every
7-10 minutes, poll results shared immediately and turned into discussion, slide-embedded
prompts so participation feels expected, anecdotes under 45 seconds at transition points.
Announce a tool before you need it so people have the toolbar ready.

What not to do: call out the disengagement directly (creates defensiveness), speed up to get
through the material (worsens comprehension), apologize excessively (undermines the content),
ignore it (it compounds), or blame the audience (engagement is the presenter's job).
