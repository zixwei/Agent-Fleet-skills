# Hooks: rules, check and examples

A hook is the one line that shows the prospect this message was written for them. It cites one fact the prospect can check, links it to the message's angle, and stops there.

## What counts as a verifiable fact

A fact the prospect can confirm in under a minute, from a public source or from their own words.

| Good fact | Source | Not a fact |
|---|---|---|
| Opened a 6th site in March | their news page, local press | "you are growing fast" |
| 3 recent Google reviews mention waiting time | the Google Maps listing | "your customers complain" |
| Hiring 2 SDRs | the job post | "you must be scaling sales" |
| Linen shirts sold out in two weeks | the shop's banner or product page | "your sales are booming" |
| Said on a podcast that onboarding takes 3 weeks | the episode link and minute | "onboarding is a pain for you" |

Each fact is stored with its `source` (a link, or "the prospect told us" with the date) and its date. A fact older than 6 months is flagged as stale: still usable, but the hook says when ("in March").

## Angle to fact

| Message angle | Fact that fits |
|---|---|
| `trigger` | a recent change: new site, funding, hire, launch, move, new regulation |
| `pain` | a public symptom: reviews, job post wording, forum post, slow site |
| `outcome` | a stated goal: a job post, an interview, a press release |
| `proof` | a peer the prospect knows, only when that customer agreed to be named |
| `alternative` | the tool or way they use today, visible on their site or job post |
| `risk` | a dated obligation: inspection, regulation, contract renewal |

## The check, in code

The agent runs `checkHook` on every hook and `checkTouch` on every touch template before keeping it. It returns the first failed rule, or `pass`. The check is code: the AI writes the hook, the code decides if it stays.

```js
const DEFAULT_BANNED = [
  "revolutionary", "game-changer", "best-in-class", "seamless", "leverage",
  "synergy", "cutting-edge", "disrupt", "unlock", "supercharge", "quick question",
];
// Number words (EN and FR) mapped to digits, so "five" and "5" compare the same.
const NUMBER_WORDS = {
  one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, nine: 9, ten: 10,
  eleven: 11, twelve: 12, thirteen: 13, fourteen: 14, fifteen: 15, sixteen: 16,
  seventeen: 17, eighteen: 18, nineteen: 19, twenty: 20,
  un: 1, une: 1, deux: 2, trois: 3, quatre: 4, cinq: 5, sept: 7, huit: 8, neuf: 9, dix: 10,
  onze: 11, douze: 12, treize: 13, quatorze: 14, quinze: 15, seize: 16,
  "dix-sept": 17, "dix-huit": 18, "dix-neuf": 19, vingt: 20,
};
const norm = (s) => (s ?? "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
// Number tokens of a text, as a Set of strings: "2", "12", "4.2", "five" -> "5".
// Exact token match: "2" is not found in "12" or "2026".
function numbers(text) {
  const out = new Set();
  for (const n of norm(text).match(/\d+(?:[.,]\d+)?/g) ?? []) out.add(n.replace(",", "."));
  for (const w of norm(text).match(/[a-z]+(?:-[a-z]+)?/g) ?? []) {
    // "one", "un" and "une" are also articles and pronouns ("one spreadsheet",
    // "un devis"): as words they are not checked; the digit 1 still is.
    if (w in NUMBER_WORDS && NUMBER_WORDS[w] !== 1) out.add(String(NUMBER_WORDS[w]));
  }
  return out;
}
// Shared rules: banned words, invented numbers, invented capitalised names.
// `allowed` is every text the line may legitimately draw numbers and names from.
function checkLine(line, allowed, knownNames, bannedWords) {
  const text = norm(line);
  for (const w of [...DEFAULT_BANNED, ...bannedWords]) {
    if (text.includes(norm(w))) return `banned_word:${w}`;
  }
  const allowedNumbers = numbers(allowed.join(" "));
  for (const n of numbers(line)) {
    if (!allowedNumbers.has(n)) return `invented_number:${n}`;
  }
  // Every capitalised word not at a sentence start must appear in an allowed text
  // or in knownNames (exact word match).
  const known = new Set(
    norm([...allowed, ...knownNames].join(" ")).split(/[^\p{L}\p{N}'-]+/u).filter(Boolean),
  );
  const words = line.trim().split(/\s+/).filter(Boolean);
  for (let i = 0; i < words.length; i++) {
    const clean = words[i].replace(/[^\p{L}\p{N}'-]/gu, "");
    const sentenceStart = i === 0 || /[.!?:]$/.test(words[i - 1]) || /^\n/.test(words[i]);
    if (clean && !sentenceStart && /^\p{Lu}/u.test(clean) && !known.has(norm(clean))) {
      return `invented_name:${clean}`;
    }
  }
  return "pass";
}

// The hook line. Returns "pass" or the name of the first failed rule.
// knownNames: optional names the user confirmed (persona.vocabulary, the user's tools,
// platforms such as Google or Shopify). Unknown never counts as a pass.
function checkHook(hook, { fact, factSource, prospectName, company, bannedWords = [], knownNames = [] }) {
  if (!fact || !factSource) return "no_sourced_fact";
  if (hook.trim().split(/\s+/).filter(Boolean).length >= 25) return "too_long";
  return checkLine(hook, [fact, prospectName, company], knownNames, bannedWords);
}

// A full touch (email body, LinkedIn message, phone or visit script).
// maxWords per step, from sequence.md: 90 (first email), 60 (follow-up), 30 (break-up).
// Allowed sources: the hook's fact, the message body and CTA, the cited proof_point.proof,
// the sender identity and the legal footer.
function checkTouch(touch, {
  maxWords, fact = "", prospectName = "", company = "", messageBody = "", cta = "",
  proof = "", sender = "", footer = "", bannedWords = [], knownNames = [],
}) {
  // The footer is not counted in the length.
  const countable = footer ? touch.replace(footer, "") : touch;
  if (countable.trim().split(/\s+/).filter(Boolean).length > maxWords) return "too_long";
  return checkLine(touch, [fact, prospectName, company, messageBody, cta, proof, sender, footer],
    knownNames, bannedWords);
}
```

Numbers are compared as exact tokens: the hook "Your 2 new reviews" fails when the fact says "12 Google reviews ... 2026", and "Five of your reviews" fails when the fact says "3 reviews".

Platform names (Google, Shopify, LinkedIn) count as invented unless they are in the fact or in `knownNames`. When recording a fact, write the platform name into the fact text ("Google Ads point to the homepage", not "ads point to homepage"), or pass it in `knownNames` once the user confirms it.

Show the rule that failed in the hook table so the user sees why a hook was rewritten.

Limits of the check: it catches invented numbers and names, not a wrong reading of a true fact. The user's approval of a sample of 10 hooks covers that.

## Rewrite rules

1. A failed hook is rewritten at most twice, against the rule that failed.
2. After the second failure, use the message's own `hook` (from `messaging-framework`), set `personalised = false`, and list the prospect under "facts to collect".
3. Never soften a fact to make it pass ("about 6 sites"): use the exact fact or drop it.

## Examples across business types

- **B2B SaaS** (scheduling tool, ops director, `trigger`): fact "opened 6th site, Lyon, March 2026, news page". Hook: "Saw the Lyon opening in March: a 6th site is usually when the weekly schedule stops fitting in one spreadsheet." (20 words, pass.)
- **Local services** (water treatment, clinic manager, `risk`): fact "annual legionella inspection due in June, from the manager's call". Hook: "You mentioned the June legionella inspection: here is the 3-step check we run beforehand." Fails `invented_number:3` (the 3 is not in the fact). Rewrite: "You mentioned the June legionella inspection: here is the check we run the month before." (pass)
- **Agency** (SEO agency, founder, `pain`): fact "job post for a second SEO lead says the team doubled in 2026". Hook: "Your post for a second SEO lead says the team doubled this year." (pass)
- **Ecommerce** (packaging supplier, founder, `outcome`): fact "linen shirts sold out in two weeks, banner on the shop". Hook: "Your linen shirts sold out in two weeks: restocks are where packaging delays usually bite." (pass)
