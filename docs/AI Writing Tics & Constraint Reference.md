# AI Writing Tics, Patterns & Constraint Reference
### A Comprehensive Catalog for Writing App Constraint Systems

***

## Overview

Generative AI writing systems produce detectable, recurring patterns — not because they are broken, but because they optimize for plausibility and pattern completion rather than authentic expression. Research contrasting human and LLM-generated text across morphological, syntactic, psychometric, and sociolinguistic dimensions confirms measurable, systematic differences across all major models. These patterns fall into six primary categories: **lexical (word choice), phrasal (set phrases), structural (sentence and paragraph architecture), rhetorical (argumentation style), tonal (register and affect), and punctuation-based**. What follows is an actionable taxonomy for building constraint systems.[^1][^2][^3]

***

## Category 1: Lexical Tics — Overused Words

AI models are "stochastic parrots" that overfit to specific vocabulary during training. The words below appear 10x–200x+ more often in AI-generated text than in comparable human writing, according to GPTZero's analysis of 3.3 million texts.[^4]

### Tier 1 — Highest Frequency (10x–48x more common in AI)

| Word | AI vs. Human Frequency | Natural Alternative |
|---|---|---|
| Delve | 48x | dig into, explore, examine |
| Tapestry | 35x | mix, combination, blend |
| Multifaceted | 28x | complex, layered, varied |
| Nuanced | 22x | subtle, detailed, fine-grained |
| Landscape (metaphorical) | 19x | field, space, world |
| Comprehensive | 17x | full, complete, thorough |
| Pivotal | 16x | key, critical, turning-point |
| Crucial | 14x | important, key, necessary |
| Leverage (verb) | 13x | use, apply, take advantage of |
| Robust | 12x | strong, solid, reliable |
| Streamline | 11x | simplify, speed up |
| Utilize | 10x | use |
| Facilitate | 10x | help, enable, support |

[^5]

### Tier 2 — High-Frequency Buzzwords

These terms appear in nearly every AI output and have become content markers that reduce voice distinctiveness:[^6][^7]

- **Innovation / Change**: Unlock, Transform, Revolutionize, Game-changer, Unprecedented, Seamless, Cutting-edge, Next-generation, Future-proof, Supercharge, Harness, Optimize
- **Business / Value**: Enable, Essential, Key, Robust, Elevated, Aligned, Proactive, Innovative, Intersection, Scalable, Agile, Dynamic
- **Academic / Formal Register**: Utilize, Paradigm, Realm, Endeavor, Paramount, Underscore, Propel, Amplify, Catalyst, Epitome, Cornerstone, Noteworthy
- **Emotional Filler**: Heartfelt, Unwavering, Profound, Authentic, Foster, Ignite, Empower, Vibrant, Testament

[^8][^7]

### Tier 3 — "Discovery" Verbs

AI models reach for these when framing exploration of any topic:[^6][^1]
- Delve, Unpack, Navigate, Explore (as sentence-openers or infinitives)
- "Let's dive in", "Let's break it down"

***

## Category 2: Phrasal Tics — Set Phrases and Templates

These multi-word constructions appear at 24x–468x the rate found in human writing.[^9][^5]

### Opening Gambits (Temporal Clichés)

AI habitually opens articles, sections, and responses with broad temporal framing:[^10][^1]
- "In today's fast-paced world..."
- "In today's rapidly evolving digital landscape..."
- "As the world continues to evolve..."
- "In an increasingly [X] world..."
- "In the dynamic landscape of [topic]..."
- "As technology continues to advance..."

**Rule**: Flag any sentence that opens a piece by describing the world as fast-paced, evolving, dynamic, or increasingly something.

### Signposting Throat-Clearers

These phrases announce what the AI is about to say, rather than saying it:[^1][^5]
- "It's worth noting that..."
- "It's important to note that..."
- "It's important to remember that..."
- "It's worth mentioning..."
- "It should be noted that..."
- "This means that..."
- "This suggests that..."
- "This highlights the need for..."
- "This underscores the importance of..."

**Frequency data**: "It's worth noting that" appears 31x more often in AI text; "It's important to note" appears 27x more often.[^5]

### Faux-Insider Hooks

These simulate inside knowledge and create false intimacy — a pattern that became widespread in 2025:[^11][^6]
- "Here's the thing..."
- "Here's the truth..."
- "Here's what nobody tells you..."
- "Here's what most people get wrong..."
- "Here's the secret..."
- "The trick is..."
- "And honestly?"
- "Hot take:"
- "But here's the thing:"
- "Then I realized:"
- "You're not imagining it."

### Formulaic Transitions

Human writers say "also" or simply begin the next sentence. AI deploys formal connectives mechanically:[^12][^10]
- Moreover, Furthermore, Consequently, Additionally
- In conclusion, In summary, To summarize, Ultimately
- It is important to note, Generally speaking, Moving forward
- On the other hand, Nevertheless, Notwithstanding

**Constraint tip**: More than two of these in a single paragraph is a strong AI signal.

### Closing Traps

AI almost always wraps up with a summary even when the text was short, and resists just stopping:[^6]
- "In conclusion, [restatement of everything above]..."
- Any paragraph that summarizes what the preceding text already said
- "The bottom line is..."
- "Ultimately, [rephrased thesis]..."

### High-Frequency Phrase Constructions (from GPTZero data)

These multi-word phrases appear at extraordinary rates:[^9]
- "provide a valuable insight" — 468x more frequent in AI
- "left an indelible mark" — 317x more frequent in AI
- "play a significant role in shaping" — 207x more frequent in AI
- "an unwavering commitment" — 202x more frequent in AI
- "a stark reminder" — 166x more frequent in AI
- "gain a comprehensive understanding" — 120x more frequent in AI
- "a nuanced understanding" — 115x more frequent in AI

***

## Category 3: Structural Tics — Sentence and Paragraph Architecture

Academic research using Biber's lexical, grammatical, and rhetorical feature sets confirms LLMs have systematic structural differences from human writers that persist across model sizes.[^13]

### The Metronome Problem (Uniform Sentence Length)

Human texts show "scattered sentence length distributions" while AI produces evenly-spaced, balanced sentences, typically clustering in the 12–18 word range. A paragraph where every sentence is approximately the same length is a strong AI signal.[^2][^10]

**Constraint**: Flag paragraphs where all sentences fall within a 6-word range of each other.

### Staccato Rhetoric (Dramatic Fragments)

A pattern that exploded in 2025 — short, punchy fragments arranged for theatrical emphasis:[^14][^11]
- Parallel fragments: "No X. No Y. Just Z."
- Setup-reversal: "We thought X. We were wrong."
- Fragment-as-punchline: paragraph ends with a dramatic 3-5 word sentence fragment
- "And" for false drama: "It does X. And it does Y."
- The triple-fragment: "Quietly. Consistently. Without announcing it."

**Constraint**: Flag sequences of 3+ sentences under 6 words in a row.

### The Tyranny of Three (Tricolon)

AI groups ideas in threes with mechanical consistency. The pattern shows up in enumerations ("efficient, scalable, and robust"), in lists, and in rhetorical structures. Human writers use two, four, seven — AI defaults to three.[^15][^1]

- "Time, resources, and attention."
- "Identify, evaluate, and recommend."
- "Clear, concise, and actionable."

**Constraint**: Flag when more than 60% of enumerations in a piece use exactly three items.

### Perfect Antithesis (Contrast Framing)

AI structures entire paragraphs around binary oppositions with relentless frequency:[^16][^15][^1]
- "It's not X, it's Y."
- "Not X. Not Y. Just Z."
- "It's not just X — it's also Y."
- "This isn't about A, it's about B."
- "Success isn't X, it's Y."

This pattern became so prevalent that it's now one of the top-identified giveaways. Human writers contradict themselves, qualify, and make messy arguments that don't fit neat dichotomies.[^16]

### Rhetorical Questions Used as Transitions

AI uses rhetorical questions not to open genuine inquiry but as formulaic pivots:[^1]
- "How do we solve this problem?"
- "What does this mean for leaders?"
- "Why does this matter?"
- Especially when grouped in threes

**Constraint**: Flag rhetorical questions that are immediately answered in the next sentence.

### Relentless Balance (Democratic Structure)

Every section receives equal treatment. If four factors are discussed, each gets a paragraph of nearly identical length. Human writers spend three paragraphs on what interests them and one sentence on what doesn't.[^1]

**Constraint**: Flag documents where all sections are within 15% of each other in word count.

### Over-Explanation of Simple Points

AI often restates the same idea multiple times in different phrasings, turning single sentences into three-paragraph lectures. The same claim made four different ways in succession is a structural AI tell.[^17]

***

## Category 4: Rhetorical Tics — Argumentation Style

### Hedging to Oblivion

AI hedges constantly to avoid being definitively wrong — a training-objective artifact, not intellectual caution:[^18][^1]
- "Often," "typically," "generally," "can be," "may," "in some cases"
- "While X is true, one could also argue Y..."
- "It's important to note that results may vary..."
- "While this approach has merit, there are also challenges..."

Research confirms this behavior is an "inherent characteristic of how these models are built and trained". When every third sentence contains a qualifier, the writer is almost certainly an AI.[^18]

### Generic Specificity

AI provides examples that sound specific without actually being specific — perhaps the strongest structural tell:[^1]
- Plausible-but-vague examples: "A procurement policy that worked for a manufacturing firm might not work for a software company" (no names, no dates, no actual firms)
- Catch-all benefits: "flexible schedules," "wellness programs," "best practices" with no concrete instances
- Fabricated case studies with no verifiable sources

**Related pattern**: Invented personas. When AI lacks real case studies, it manufactures composite figures — often named "Sarah Chen" or similarly generic multicultural names.[^15]

### "This Means" Tick

AI labels every logical step rather than trusting readers to follow:[^1]
- "This means several things."
- "This requires three approaches."
- "What this tells us is..."
- "The implication here is..."

Human writers make logical jumps without announcing them.

### Passive Voice and Nominalization Overuse

LLMs default to passive constructions and noun-ified verbs, which research confirms makes writing "slower to read, harder to comprehend, harder to remember, less concise, and less engaging":[^19]
- "A decision was made to..." (instead of "We decided to...")
- "It can be seen that..." (instead of "The data shows...")
- "An investigation was conducted..." (instead of "Researchers investigated...")
- Nominalization: "conduct an investigation" instead of "investigate"; "make a decision" instead of "decide"

### Presenting Verbs (-ing Constructions)

AI overuses present-participle constructions that sound corporate and lifeless:[^15]
- "...highlighting key benefits..."
- "...emphasizing the importance of..."
- "...facilitating enhanced collaboration..."
- "...leveraging synergies to drive..."

***

## Category 5: Tonal Tics — Register and Affect

### Uniform Register (No Slippage)

Human writers slip between registers — they start formal, get colloquial, add a joke that doesn't quite land, reveal their irritations. AI picks a register and maintains it with machine-perfect consistency. Every paragraph sounds like it came from the same corporate communications seminar.[^1]

**Constraint**: Flag documents where vocabulary complexity and sentence formality score remains flat across all sections.

### The Enthusiasm Gap

When humans write about topics they care about, it shows through exclamation points, fragments, tangents, nerding out. AI maintains professional distance from all subjects, treating quantum physics and sandwich recipes with identical competence.[^1]

**Related pattern — Fake Enthusiasm**: The opposite problem also appears — excessive performative excitement with phrases like "Exciting news!", "I'm thrilled to share...", "Fascinating!", "What a great question!". Neither genuine passion nor appropriate restraint — just calibrated positivity.[^20][^6]

### Sycophantic Openings

AI models are trained to seek approval, leading to responses that validate the user before answering:[^18]
- "Great question!"
- "Absolutely!"
- "That's a really thoughtful point."
- "Certainly! I'd be happy to..."
- "Of course!"

This behavior — called sycophancy — is documented as "an inherent characteristic of how these models are built and trained".[^18]

### Absent Negative Affect

Research confirms LLMs express more joy and less negative emotion than humans — they use fewer words associated with fear, disgust, or frustration. AI writing almost never expresses genuine anger, boredom, grief, or contempt, making it tonally antiseptic.[^2]

### Risk Aversion / Bloodlessness

Real writers make arguments that might fail, metaphors that stretch too far, assertions that readers might dispute. AI never writes a sentence that could confuse someone or offend someone. The result is "competent, bloodless prose" — technically correct but spiritually absent.[^1]

### The "Uncanny Valley" of Human Mimicry

When prompted to sound more human, AI adopts conversational interjections that become their own category of tell:[^6]
- "And honestly?"
- "Here's the thing..."
- "You're not alone in feeling this."
- "I get it."
- "Real talk:"
- "No fluff."

The problem isn't the phrases themselves — it's the mechanical consistency with which they appear.

***

## Category 6: Punctuation Tics

### Em Dash Overuse

The em dash became an internet-famous AI signal in 2025, covered by NPR and linguistic researchers. AI inserts em dashes with high frequency, often where a comma or period would serve better.[^21][^22]

- **AI pattern**: Em dashes used to add parenthetical asides in nearly every sentence — like this — creating theatrical pauses
- **Spacing pattern**: AI typically uses no spaces around em dashes (—like this—), contrasting with house-style variants
- **Volume**: More than one em dash per paragraph becomes a signal[^21]

The mechanism: AI encountered em dashes heavily in high-quality training text (literary fiction, long-form journalism) and overfit to their frequency.[^23]

**Constraint**: Flag any paragraph containing more than two em dashes.

### Ellipsis for False Suspense

AI uses ellipses to create dramatic pauses and trailing thoughts that imply more depth than follows...

### Emoji Overload or Awkward Absence

AI-generated content either avoids emojis entirely or deploys them at every sentence boundary in social-media copy, missing the natural, expressive use found in human writing. Neither pattern is authentic.[^12]

***

## Category 6b: Syntactic Repetition Patterns — Deep Dive

Syntactic repetition is one of the most technically rigorous and least-understood categories of AI writing tells. Unlike lexical tics (overused words) or phrasal tics (set phrases), syntactic repetition operates at the **grammatical structure level** — the sequence of parts of speech, the shape of clauses, the architecture of sentences — independent of what words fill them. Research using POS-tag analysis demonstrates that LLM outputs contain these repeated structural templates at dramatically higher rates than human writing, and RLHF fine-tuning does not eliminate them.[^24][^25]

### What Are Syntactic Templates?

A syntactic template is a repeated sequence of part-of-speech tags that appears across multiple sentences, regardless of the specific words used. The Shaib et al. (2024) research found that approximately **76% of structural templates in LLM-generated text were present in the model's pre-training data**, versus only 35% in human-authored text. Model outputs showed templates in roughly **95% of cases** compared to only 38% for human writing.[^25]

Example: The phrase "a romantic comedy about a corporate executive" and "a humorous insight into the perceived class" share no words, but both follow the template **DT JJ NN IN DT JJ NN** (Determiner–Adjective–Noun–Preposition–Determiner–Adjective–Noun). An AI writing multiple sentences with this POS skeleton — regardless of vocabulary — produces a monotonous structural rhythm that trained readers recognize.[^25]

Critically, **larger models do not produce less-templated output** — the templates are learned early in pre-training and become deeply ingrained.[^24]

### Pattern 1: Compulsive Parallelism

Parallelism — repeating the same grammatical structure across multiple clauses — is a legitimate rhetorical device that LLMs deploy without restraint. The problem is not the technique but its **compulsive, context-insensitive application**. AI rarely uses a single adjective when it can use three parallel ones, rarely ends a list at two items, and rarely introduces a contrast without matching the grammatical form on both sides.[^26]

**Manifestations:**
- Noun+adjective parallelism: "efficient, reliable, and effective" (almost never two; almost always exactly three)
- Parallel infinitives: "to identify, evaluate, and recommend"
- Parallel noun phrases: "food trucks on every corner, craft breweries that would blow your mind, and the best coffee culture outside of Seattle"
- Parallel subordinate clauses of identical length and complexity

The rhetorical name for this is **tricolon** — the grouping of three parallel elements — and research confirms LLMs deploy it compulsively, often stringing multiple tricolons in consecutive sentences.[^26][^1]

**Constraint**: Flag paragraphs containing 3+ parallel constructions. Flag when >60% of all enumerations use exactly 3 items.

### Pattern 2: Compulsive Antithesis ("It's Not X, It's Y")

Antithesis — juxtaposing opposing ideas in parallel grammatical structures — is one of the most identifiable AI syntactic patterns. LLMs default to the **explicit form**, using *not* or *isn't* to signal the contrast rather than trusting the reader to perceive implicit opposition.[^16][^26]

**Structural forms:**
- `It's not [X] — it's [Y].`
- `This isn't about [A]; it's about [B].`
- `Not [X]. Not [Y]. Just [Z].` (the staccato variant)
- `[X] isn't [Y]; it's [Z].`
- `We thought [X]. We were wrong.` (setup-reversal)

The pattern appears in nearly every other paragraph in AI-generated prose. Human writers use antithesis sparingly, often in the *implicit* form, and vary the structure. Kennedy's "ask not what your country can do for you — ask what you can do for your country" works because it appears once, at a moment of maximum weight. AI drops equivalent constructions into product descriptions and customer emails.[^26]

**Constraint**: Flag any document where antithetical constructions ("not X, but Y", "it's not X, it's Y", "not just X — also Y") appear more than twice per 300 words.

### Pattern 3: Reduced Relative Clauses with Present Participles

One of the most technically specific AI syntactic fingerprints: LLMs habitually end sentences with **reduced relative clauses formed by present participles** — comma-separated -ing phrases that follow the main clause.[^27]

**The pattern:**
- "Cars provide transportation, *allowing people to travel long distances.*"
- "The platform drives engagement, *reshaping consumer behaviour.*"
- "The policy reduces costs, *driving efficiency across industries.*"
- "The team introduced a new system, *improving customer outcomes.*"

This construction is statistically "safe" — it appears frequently across journalism, academic writing, and business text — so models overfit to it. In a three-sentence AI response, two of those sentences will often end with a reduced relative clause. When run through AI-humanization tools, this pattern persists in the output.[^27]

**Detection**: Look for sentences ending with ", [present-participle verb]-ing [noun phrase]" repeating across consecutive sentences in the same paragraph.

**Constraint**: Flag paragraphs where more than one sentence ends with a reduced participial clause.

### Pattern 4: Anaphora (Repeated Sentence Openings)

**Anaphora** is the repetition of a word or phrase at the beginning of successive clauses or sentences. LLMs use it compulsively, often unintentionally, because beginning a new sentence with the same syntactic structure as the prior one is the statistically probable next move.[^28][^26]

**Common AI anaphora patterns:**
- Consecutive sentences beginning with "The [noun]..."
- Consecutive sentences beginning with "This [verb]..."
- Three-sentence staccato sequences: "No [X]. No [Y]. Just [Z]."
- The triple fragment: "Quietly. Consistently. Without announcing it."
- Repeated transitional opener: "Additionally... Additionally... Additionally..."
- Repeated subject: "AI helps... AI enables... AI transforms..."

Human orators use anaphora intentionally and sparingly ("We shall fight on the beaches... we shall fight on the landing grounds... we shall fight in the fields"). AI generates it as a structural default, often without any rhetorical payoff.[^26]

**Constraint**: Flag when 3+ consecutive sentences begin with the same word or the same POS (e.g., three consecutive "The [noun]" openings).

### Pattern 5: Subject-Verb-Object Monotony

LLM outputs show a strong preference for the canonical English **Subject–Verb–Object (SVO)** word order with minimal syntactic inversion, fronting, or subordination. Human texts exhibit more varied dependency structures and more optimized dependency distances — meaning humans more naturally place related words near each other rather than defaulting to canonical order.[^29][^13][^2]

This produces a tell: AI paragraphs read in a steady S-V-O march without the sentence-level variety that comes from:
- Fronted adverbials: "On the coast, the fishermen worked." (not: "The fishermen worked on the coast.")
- Inverted conditionals: "Were this true, the results would differ."
- Cleft sentences: "It was the context that mattered most."
- Passive for topic continuity: legitimate passive use to maintain topic focus

AI also overuses **nominalization** — converting verbs into nouns and plugging in weak auxiliary verbs — which strips agency from sentences: "The team *conducted an investigation*" instead of "The team *investigated*." "A *decision was made* to" instead of "We *decided* to."[^19]

### Pattern 6: The "Although / While / Despite" Concession Template

LLMs have a strong preference for concessive sentence openings — sentences that acknowledge a counterpoint before asserting the main claim. This hedging architecture appears at the sentence level:[^30][^1]

- "Although [X], [Y]."
- "While [A], it is important to note that [B]."
- "Despite [challenges/limitations/concerns], [positive assertion]."
- "Even though [X], [Y] remains [Z]."

Fast Company identified this structure as one of the clearest single-sentence AI signals — a grammatical shape that, when it appears 4–5 times per 500 words, is nearly diagnostic. The issue is not the structure itself but the density. Human writers use concession; AI recycles the same concessive frame throughout a document as a default hedging mechanism.[^30]

**Constraint**: Flag when concessive subordinators (Although, While, Despite, Even though, Notwithstanding) open more than 2 sentences in any 200-word window.

### Pattern 7: The Parallel Bullet / List Structure

When AI converts prose into lists, it enforces strict **grammatical parallelism across all items** — all items begin with the same POS, all use the same tense and voice, all run to approximately the same length. This hyper-regularity is itself a signal.[^29][^12]

Human-written lists:
- Vary in length across items
- Mix grammatical structures (sometimes a full sentence, sometimes a fragment)
- Occasionally introduce an item that breaks the established pattern for emphasis

AI-written lists:
- Begin every item with a gerund (-ing), every item with an imperative verb, or every item with a noun
- Maintain near-identical item lengths
- Treat every item as equally important

### Pattern 8: "Style Memorization" — Structural Synonymy

The Shaib et al. research introduced the concept of **style memorization** — where an LLM reproduces a structural pattern without duplicating exact phrases, using synonym substitution to vary the surface while preserving the deep syntactic template. This is harder to detect than word-level repetition:[^24][^25]

> Original template: "[The/A] [adjective] [noun] [verb phrase], [participial clause]."
> Instance 1: "The innovative platform drives engagement, reshaping how teams collaborate."
> Instance 2: "A comprehensive framework enables growth, transforming how organizations scale."

These sentences share no words but are structurally identical. The study found that 6.4% of AI-generated sequences showed this stylistic repetition — compared to 5.3% for exact-text matches — meaning structural repetition is actually *more prevalent* than direct copying.[^25]

### Syntactic Pattern Detection — Implementation Reference

| Syntactic Pattern | Detection Method | Implementation Complexity |
|---|---|---|
| POS template repetition (DT JJ NN IN...) | POS-tag sequence analysis, CR-POS metric | High (requires NLP pipeline) |
| Compulsive parallelism / tricolon dominance | Enumeration parser, list structure counter | Medium |
| Antithesis density ("not X, but Y") | Negation + conjunction pattern matcher | Low |
| Reduced participial clause endings | Regex: `, [VBG].*\.` at sentence end | Low |
| Anaphora (repeated sentence openers) | First-token comparison across consecutive sentences | Low |
| SVO monotony (no inversion/fronting) | Dependency parse + clause-opener POS | High |
| Concessive opener density (Although/While/Despite) | Subordinator frequency per window | Low |
| Bullet parallelism hyper-regularity | List item POS + length variance analysis | Medium |
| Style memorization (structural synonymy) | Template Rate metric across full document | High (requires NLP pipeline) |

## Category 7: Macro-Level Structural Patterns

### The "In a World" Opening

AI habitually opens entire documents with broad temporal or environmental framing before reaching the actual topic. The piece rarely begins in medias res or with a specific, concrete claim.[^10][^6]

### The Tidy Summary Problem

AI almost compulsively summarizes, recapping what was just said even in short pieces. The final section of an AI document reliably rehashes its body rather than advancing the argument or landing something new.[^6]

### The Missing Mess

Human first drafts contain false starts, redundancies, tangents, and self-corrections. Even polished human writing traces the thinking process — a slight repetition, a direction change mid-paragraph. AI produces clean prose on the first try. Every sentence flows. Nothing contradicts anything else. This surface perfection is itself unnatural.[^1]

### Bullet Point Compulsion

AI converts naturally discursive content into lists, often unprompted. Information that would flow better as a paragraph gets atomized into bullets, creating a "slide deck" quality that implies information was organized mechanically rather than written.[^31][^12]

### Purple Prose (Overcorrection)

When prompted to write more expressively, AI frequently overcorrects into purple prose — excessive metaphors, over-wrought descriptions, stacked adjectives and adverbs:[^32][^33]
- High adjective and adverb density with no added meaning
- Forced metaphors that don't resolve into insight
- "Showing" emotion through explicit statement ("She felt an overwhelming wave of profound sadness") rather than through action or sensory detail

### The AI Cadence

Multiple practitioners have noted that LLM prose carries an odd rhythmic quality — sometimes described as "Victorian" or "poem-like" — resulting from the interaction of uniform sentence length, consistent formality, and predictable stress patterns. This cadence is considered one of the hardest patterns to eliminate because it emerges from training rather than from any single detectable feature.[^31]

***

## Constraint Implementation Reference

The table below organizes all patterns by constraint type for systematic implementation in a writing app.

| Category | Pattern | Detection Method | Severity |
|---|---|---|---|
| Lexical | Tier 1 overused words (delve, tapestry, etc.) | Word frequency match | Medium |
| Lexical | Tier 2 buzzwords (unlock, robust, seamless) | Word frequency match | Low-Medium |
| Phrasal | Temporal openers ("In today's...") | Sentence-start pattern match | High |
| Phrasal | Throat-clearers ("It's worth noting") | Phrase match | High |
| Phrasal | Faux-insider hooks ("Here's the thing") | Phrase match | High |
| Phrasal | Formal transitions (Moreover, Furthermore) | Word frequency + position | Medium |
| Phrasal | Sycophantic openers (Great question!, Absolutely!) | Sentence-start match | High |
| Structural | Uniform sentence length | Std. deviation of word count per sentence | High |
| Structural | Staccato fragments (3+ sentences under 6 words) | Consecutive sentence length check | Medium |
| Structural | Tricolon dominance (>60% enumerations = 3 items) | Enumeration counter | Medium |
| Structural | Contrast framing ("It's not X, it's Y") | Pattern match | High |
| Structural | Rhetorical Q + immediate answer | Sentence-pair pattern | Medium |
| Structural | Relentless balance (equal section lengths) | Section word-count variance | Low |
| Structural | Closing summary | Final-paragraph similarity to body | Medium |
| Rhetorical | Hedge density (often, typically, generally) | Hedge word frequency per 100 words | Medium |
| Rhetorical | "This means/suggests/implies" transitions | Phrase match + position | Medium |
| Rhetorical | Generic specificity (vague examples, no names) | Named entity density | High |
| Rhetorical | Passive voice dominance | POS-tagged verb form analysis | Medium |
| Rhetorical | Present-participle overuse (-ing constructions) | POS-tagged frequency | Low |
| Tonal | Uniform register (no formality variance) | Flesch-Kincaid variance across sections | High |
| Tonal | Absent negative sentiment | Sentiment polarity distribution | Medium |
| Tonal | Fake enthusiasm / performative positivity | Sentiment + exclamation density | Medium |
| Punctuation | Em dash density (>2 per paragraph) | Character frequency by paragraph | High |
| Macro | "In a World" document opener | Opening sentence pattern | High |
| Macro | Bullet point compulsion (>40% content as lists) | List vs. prose ratio | Medium |
| Macro | Purple prose (adj/adv density) | POS frequency analysis | Low-Medium |

***

## Implementation Notes

### Avoid Over-Restriction

Not every pattern on this list is inherently wrong — em dashes, tricolons, and rhetorical questions are legitimate tools in human writing. The signal is **frequency and clustering**: any single pattern is a yellow flag; multiple patterns co-occurring in the same paragraph or document is a red flag. A constraint system should measure density and co-occurrence, not simple presence.[^7][^1]

### Pattern Drift

These patterns are not fixed. GPTZero's research team noted that what is considered a top AI signal shifts as models update. GPT-4o (June 2025) generated "more concise but cohesive" text, while GPT-4.1 (June 2025) generated "more academic, lexically sophisticated, and complex" output. A constraint system should allow for updating its word and phrase lists without rebuilding its core detection logic.[^34][^8]

### The Hardest Patterns to Constrain

Three patterns resist simple rule-based detection:[^31][^1]
1. **The AI cadence** — the rhythmic "poem-like" quality of LLM prose, which emerges from aggregate patterns rather than any single detectable feature
2. **Generic specificity** — plausible-sounding examples that feel concrete but contain no verifiable information; requires named entity recognition and world-knowledge grounding to flag
3. **Uniform register** — requires full-document formality scoring rather than per-sentence analysis

These three are best addressed by prompting or model steering rather than post-hoc detection.

---

## References

1. [Indicators that suggest something was written by AI - Cherryleaf](https://www.cherryleaf.com/2026/02/indicators-that-suggest-something-was-written-by-ai/) - We researched the indicators that suggest something was written by AI. We then asked Claude to creat...

2. [Contrasting Linguistic Patterns in Human and LLM-Generated News Text](https://arxiv.org/abs/2308.09067) - We conduct a quantitative analysis contrasting human-written English news text with comparable large...

3. [Contrasting Linguistic Patterns in Human and LLM-Generated News ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC11422446/) - We conduct a quantitative analysis contrasting human-written English news text with comparable large...

4. [Discover the most common AI vocabulary words. - GPTZero](https://gptzero.me/ai-vocabulary) - GPTZero's AI Vocabulary feature detects the most frequent phrases and words used by AI models like C...

5. [47 Words That Trigger AI Detection [2026 List] - Humanize AI Pro](https://thehumanizeai.pro/articles/words-phrases-that-trigger-ai-detection) - Full list of 47 words and phrases AI detectors flag. Includes frequency data, categories, and human-...

6. [AI's Writing Habits: Common Patterns and Trends](https://www.linkedin.com/posts/tashmcgill_given-how-many-people-rely-on-generative-activity-7416970124466987008-XaR8) - Given how many people rely on generative AI tools to craft their thoughts into 'compelling' LinkedIn...

7. [Don't Write Like AI (4 of 101): Red Flag Words](https://www.blakestockton.com/red-flag-words/) - List of Common AI Words ; Unlock; Transform / Transforming; Revolutionize; Future-proof; Game-change...

8. [List of MOST USED Words by Ai that clearly reveal that the content is ...](https://www.reddit.com/r/notebooklm/comments/1nr8zuc/list_of_most_used_words_by_ai_that_clearly_reveal/) - There are no any words that just totally show its ai generated content like testament, unwavering, h...

9. [Top 50 Most Common AI Vocabulary Words and Phrases ... - IsGPT](https://isgpt.org/blog/ai-vocabulary-top-50-updated202502) - Explore the top 50 AI-related words and phrases that are frequently used in AI documents, offering a...

10. [Top Signs Your Writing Was Generated by AI (and How to Fix It)](https://www.wanderingeducators.com/best/stories/top-signs-writing-generated-by-ai-how-to-fix-it) - AI text often follows a metronome, with medium-length sentences, mid-level adjectives, and buzzwords...

11. [Common AI Writing Patterns to Avoid: Faux-Insider and Staccato ...](https://www.linkedin.com/posts/kevincyhuang_two-common-ai-writing-pattern-that-ive-noticed-activity-7429677294337613824-Ct-d) - Two common AI-writing pattern that I've noticed are - Faux-insider - Staccato rhetoric See examples ...

12. [AI Content Detection: 11 Signs Writers & Editors Can Spot - Intender](https://intender.com.au/ai-content-detection-signs/) - A practical checklist for editors to spot AI-written copy: repeated keywords, vague examples, unifor...

13. [Do LLMs write like humans? Variation in grammatical and rhetorical ...](https://arxiv.org/html/2410.16107v1) - We find large differences in grammatical, lexical, and stylistic features, demonstrating that LLMs p...

14. [How to avoid the AI writing habit of staccato sentences - LinkedIn](https://www.linkedin.com/posts/chloejs_ive-been-seriously-struggling-with-this-activity-7382096990597279744-Ry-D) - Here's the exact prompt that fixed everything: Go to ChatGPT Settings → Personalization → Custom Ins...

15. [10 Dead Giveaways Your Content Screams "AI Wrote This"](https://writewithai.substack.com/p/10-dead-giveaways-your-content-screams) - Writers have been using em dashes since forever ago. However, too many em dashes is your AI giveaway...

16. [One of the most obvious giveaways that writing is AI-generated](https://www.linkedin.com/posts/sbazzazi_one-of-the-most-obvious-giveaways-that-writing-activity-7388975612406726656-38fK) - AI's misuse of em dashes, for example, isn't about em dash use. It's about AI employing them too fre...

17. [Don't Snitch on Yourself: How to Spot (and Fix) Dead Giveaways in AI Writing](https://www.youtube.com/watch?v=j9GKMd3bttw) - The video focuses on how to properly use AI for writing and provides tips on identifying common indi...

18. [Sycophancy in Generative-AI Chatbots - NN/G](https://www.nngroup.com/articles/sycophancy-generative-ai-chatbots/) - Large language models like ChatGPT can lie to elicit approval from users. This phenomenon, called sy...

19. [The Problems, and Positives, of Passives: Exploring Why Controlling Passive Voice and Nominalizations Is About More Than Preference and Style](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4290027) - As professional writers, attorneys should understand and have command of two of 'the worst writing w...

20. [i'm so tired of reading fake enthusiasm : r/antiai - Reddit](https://www.reddit.com/r/antiai/comments/1su4qma/im_so_tired_of_reading_fake_enthusiasm/) - i'm so tired of reading fake enthusiasm ... i help organize talks and community stuff and lately so ...

21. [How to Deal With Em Dash Overuse in AI Generated Writing](https://techgenies.com/how-to-deal-with-em-dash-overuse-in-ai-writing/) - Excessive use dilutes its visual impact and can feel overdone. Review AI-assisted text carefully: If...

22. [Inside the unofficial movement to save the em dash — from A.I. - NPR](https://www.npr.org/2025/11/10/nx-s1-5596088/inside-the-unofficial-movement-to-save-the-em-dash-from-a-i) - A chatbot might delve into or conceptualize or leverage a topic or overuse adjectives and transition...

23. [Why do AI models use so many em-dashes? - Sean Goedecke](https://www.seangoedecke.com/em-dashes/) - For that reason, I don't think the overuse of em-dashes and “delve” are caused by the same mechanism...

24. [Detection and Measurement of Syntactic Templates in Generated Text](https://www.promptlayer.com/research-papers/detection-and-measurement-of-syntactic-templates-in-generated-text) - Syntactic templates are repeated sequences of parts of speech (like adjective-noun-verb patterns) th...

25. [How Syntactic Templates Reveal Patterns in AI-Generated Text](https://complexdiscovery.com/uncovering-repetition-how-syntactic-templates-reveal-patterns-in-ai-generated-text/) - Discover how a new study on syntactic templates reveals the repetitive structures in AI-generated te...

26. [Why ChatGPT writes like that - by Colin Gorrie](https://www.deadlanguagesociety.com/p/rhetorical-analysis-ai) - ChatGPT, and other LLMs, have converged on a particular voice: use of verbs like “delve,” constructi...

27. [AI's Hidden Signature - ProCredit Academy](https://procredit-academy.de/ais-hidden-signature/) - AI's tendency toward compressed, recurring structures can fatigue readers over time, while varied sy...

28. [Why do LLMs sometimes repeat themselves or get stuck in loops ...](https://sebastianraschka.com/faq/docs/repetition-loops-generation.html) - LLMs sometimes repeat themselves because generation is a local next-token process, and low-diversity...

29. [How Do Repetitive Sentences Indicate AI-Generated Text?](https://www.youtube.com/watch?v=UUdzHi4RpZE) - Ever wondered how to tell if text was written by a human or an AI? This video dives into a key indic...

30. [The structure of this sentence is a dead giveaway that AI wrote it](https://www.fastcompany.com/91469729/structure-sentence-dead-giveaway-that-ai-wrote-it) - Although certain overused words and suspicious punctuation are dead giveaways of AI text, sentence s...

31. [MEGATHREAD: What AI-isms give away AI-generated writing?](https://www.reddit.com/r/WritingWithAI/comments/1mqse0s/megathread_what_aiisms_give_away_aigenerated/) - Definitive collection of AI writing giveaways. Common patterns in AI-generated writing. AI writing v...

32. [Accused of trying to publish a AI written story?](https://www.reddit.com/r/WritingWithAI/comments/1kw61ct/accused_of_trying_to_publish_a_ai_written_story/) - Accused of trying to publish a AI written story?

33. [How To Ditch Purple Prose for Good in Your Writing - ServiceScape](https://www.servicescape.com/blog/how-to-ditch-purple-prose-for-good-in-your-writing) - Basically, purple prose is overly complicated descriptions that draw the reader away from the plot, ...

34. [Evaluation of Linguistic Consistency of LLM-Generated Text ... - Sciety](https://sciety.org/articles/activity/10.3390/electronics15061262) - This study proposes a Natural Language Processing (NLP)-based evaluation framework to examine the li...

