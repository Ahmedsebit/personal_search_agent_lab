# E012 - Search rounds without a question

**Status:** DRAFT. Not frozen, not run. Values marked *proposed* need a decision first.
**Gates:** `e012-gates.yaml`  **Runner:** not built yet

E010 and E011 are prototypes in the companion repository, `search_agent_mini_projects`.
They are not lab experiments, so the lab goes from E009 to E012.

## Question

When a system has only a place, a date and a person's context, but no question, does
searching in rounds find more true, important and usable information than the same number
of searches done at once, as judged by local people?

1. After how many rounds do local judges see no more improvement?
2. Does the best number differ between a county, a business and a resident? (exploratory)
3. Can the system tell when to stop without a question to check against? (exploratory)

## Why it is not already answered

Rounds against parallel search, diminishing returns and stopping rules have all been studied,
but in the work found so far the system starts with a question or a set goal. Here there is
no answer to repeat and no fixed list of evidence to cover.

This claim rests on abstracts and excerpts. **Read these in full before freezing:**
arXiv 2609.37236 (needs nobody requested), 2606.13814 and 2608.02009 (stopping),
2609.22247 and 2609.35559 (parallel against sequential), 2605.25971 (anticipating needs).

## Input

A case is a place, a date and a context. No topic is given. A context answers six questions:
who are you, what are you trying to do, what can you decide, what limits you, what do you
already know, and what is the worst mistake?

Contexts (*proposed*): a county health team, a small food trader, and a parent aged about 38.

## Arms

| Total searches | Deep: in rounds | Wide: all at once |
| --- | --- | --- |
| 6 | 1 round | same run as deep |
| 12 | 2 rounds | 12 together |
| 18 | 3 rounds | 18 together |
| 24 | 4 rounds | 24 together |

- **Deep** is one run of four rounds. The top three findings are saved after every round.
- **Every round gets the same instruction:** "Given what we know so far, what are the most
  useful things we still don't know?" Fixed jobs per round would test the jobs, not the count.
- **Wide** writes all its questions before seeing any result.
- Model, search tool, context, ranking instruction and output format are the same in both.
- Both arms of a case start within the same hour, in random order.

That is 78 searches per case: 24 deep, plus 12, 18 and 24 wide.

## Trail

Each question records what prompted it: the context, or a named earlier finding. Each finding
records the question that found it, its source, the source's date, and why it was ranked there.
A finding without a trail is removed before judging.

## Cases

- **Pilot:** 2 counties x 3 contexts = 6 cases, at most 126 findings to judge. It tests the
  process and estimates variation. It cannot support a verdict.
- **Full study:** 10 place-date pairs x 3 contexts = 30 cases, at most 630 findings.
- Places and dates are chosen before the dates arrive, and not because something happened.
  Quiet days stay in. "Nothing important today" is an allowed answer.
- The pilot cases are not reused in the full study.

## Judging

Findings from all arms are merged, repeats are joined, and order and arm are hidden. Two people
who know the place and fit the context judge each one alone:

1. Is it true here, now?
2. Is it worth knowing for someone like you?
3. Could someone like you act on it?

A finding is **useful** when both judges say yes to all three. Judges also list important things
that every arm missed. An AI judge may be reported beside them but never decides a gate.

## Measures and gates

**Primary:** useful findings per list, from 0 to 3, deep minus wide at 18 searches. The three
contexts are averaged inside each place-date pair, because they share the same events. The
unit of analysis is therefore the pair (n = 10), not the finding.

| Gate | Hypothesis | Requirement |
| --- | --- | --- |
| **R-0** | Judges agree | Cohen's kappa >= 0.60 on "worth knowing" and on "could act" |
| **R-A** | Rounds beat all-at-once | Mean difference >= 0.5 (*proposed*), and exact sign-flip p < 0.05 |
| **R-B** | Rounds do not add errors | False or outdated findings per list: deep no more than 0.1 above wide (*proposed*) |
| R-C (descriptive) | Extra rounds stop paying | Smallest n where the next round adds < 0.25 useful findings (*proposed*) |
| R-D (exploratory) | Best n depends on context | Reported by context, no verdict |
| R-E (exploratory) | Stop when the top three stop changing | Replayed on the same runs, against fixed n |

**Verdict:**

- **NOT_EVALUABLE** if R-0 fails or fewer than 10 pairs are complete;
- **ROUNDS_HELP** if R-A and R-B pass;
- **WIDE_BETTER** if the same margin and test pass in the other direction;
- **NOT_ADOPTED_GUARDRAIL_FAILURE** if R-A passes and R-B fails;
- **NULL_RESULT** otherwise. This means no clear difference, not that the arms are equal.

**Prediction:** none on direction. Published results point both ways.

## Safety

- Nothing is sent to the public. Findings go to judges only.
- A finding that suggests danger to life is shown to the study lead at once, whatever the arm.
- Judges are never asked for their own health, money or family details.
- Check whether ethics review is needed before recruiting judges.

## Known limitations

- Ten pairs can only show a large difference. Use the pilot's variation to check the size of
  the full study before freezing it.
- Live search changes by the hour, so a run cannot be repeated exactly. Save every result page.
- Judges know what they have heard. Something true but unreported may be marked false.
- It measures whether findings are judged useful, not whether anyone's behaviour or health changes.
- Local place names do not make a study African. That depends on local judges and local sources.

## Before freezing

- [ ] Two judges per context confirmed in at least one county
- [ ] The six papers above read in full
- [ ] Every *proposed* value decided
- [ ] Model and search tool named, with versions
- [ ] Places and dates fixed
- [ ] Runner built and tested on a case outside the study
