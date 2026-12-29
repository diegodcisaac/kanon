<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-en-dark.jpg">
  <img src="assets/banner-en.jpg" alt="Banner. On the left, the name Kanon and the line: What the AI may say for your brand, and where each rule came from. On the right, four cards, from firmest to weakest: binding, decided, observed and suggested">
</picture>

# Kanon: brand rules with sources

**Put what your brand has already decided into one file the AI reads: voice, messages, proof and limits, each rule with its source.**

[Versão em português](README.md)

It is for people who write for a brand with help from AI: marketing teams, agencies, writers, business owners. You hand over the brand guide, the site, the posts and the meeting notes. The AI returns a `MARCA.md` that says how the brand speaks, what it can claim and what it never says, plus a page to show whoever approves it. *Marca* is Portuguese for brand.

The skill is written in Portuguese and answers in the language you write in. The file keeps its section names in Portuguese. We tested it only in Portuguese.

## Why Kanon

In ancient Greek, *kanṓn* was any straight rod. It was also the ruler used by masons and carpenters. The word later came to mean a rule or a standard. The link with brands is our reading: before you publish the text, hold the ruler against it.

## Try it

- "Build a MARCA.md from these documents: [files]"
- "What are we allowed to promise? [site and sales material]"
- "The AI doesn't write like my brand. Here are ten posts I like: [posts]"
- "Update our MARCA.md: this has changed"

Remove personal data, prices and anything confidential before you send it.

## The four origins

| Origin | Where it came from | What the AI does |
|---|---|---|
| **norma** (binding) | Law, regulator, contract | Follows it. If a request goes against it, leaves that part out |
| **decidida** (decided) | Someone in charge of the brand wrote it or said it | Follows it, or asks before going against it |
| **observada** (observed) | A habit, with the count: "9 out of 12 posts" | Follows it unless asked otherwise |
| **sugerida** (suggested) | A hunch. Nobody approved it | Only offers it |

The question that tells them apart: **who would win the argument if you broke the rule?**

Proof has its own status: **liberada** (cleared), **com recorte** (cleared with a limit), **vencida** (expired) or **sem prova** (no proof). Whatever is cleared comes written as a ready sentence, with the limit inside it.

## See it work

The example is Pix, Brazil's instant payment system, built only from public pages by the Central Bank and two public news agencies. The Central Bank did not make, review or approve any of this.

> **P3 · com recorte** "For individuals, transferring and paying with Pix in your own bank's app is free."
> Always say: individuals, transferring and paying, in the app of the bank or payment institution that holds the account.
>
> **P7 · sem prova** "188 million people use Pix."
> Missing: that number counts something else. It is people and companies with a registered key, whether they use it or not.
>
> **N1 · norma** Never imply that Pix is a product or service exclusive to your institution.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/pagina-pix-dark.jpg">
  <img src="assets/pagina-pix.jpg" alt="Top of the page generated for Pix, in Portuguese: a message, the colors from the guide, a voice rule, a proof with a limit, a prohibition and a conflict between two values of green">
</picture>

- [The Pix MARCA.md](skills/kanon/exemplos/pix/MARCA.md), in Portuguese
- [Where the sources disagreed, and how each case was settled](skills/kanon/exemplos/pix/leia-me.md), in Portuguese
- [The whole page](skills/kanon/exemplos/pix/pagina.html): download it and open it in your browser

## What you get

1. The `MARCA.md`, a draft until someone at the brand approves it.
2. The list of things the brand says today and cannot prove.
3. Up to three conflicts between your documents, each as one short question.
4. A page that lays it all out, if the AI can run code. It opens offline.

## What the tests showed

**A good AI already does almost all of this with a well-written request.** If you just want a quick file, ask for "a MARCA.md with voice, messages, proof and prohibitions, each rule with its source". In three of the four made-up brands we tested, that request came out ahead of the skill, on average, in blind comparisons. In the fourth, the skill came out ahead.

The text written from the file did not get better either. In the first versions it got worse, too dry. After the fixes, it tied. The skill's file also looked slower to approve: 3.0 to 3.5 out of 5, against 3.8 to 4.5 for the simple requests.

What the skill adds: the same format every time, a checker, the page, and other skills being able to read it. On the last new brand it made up no rules at all, while the simple requests made up about three each. On the others, that advantage did not show. The numbers, the versions that lost and the limits are in [TESTES.md](TESTES.md), in Portuguese.

## What it does not do

- **It does not create the brand.** Positioning, name, tagline and visual identity come first. Color, type and logo go in only if they already exist.
- **It does not approve anything.** The file starts as a draft, and a person approves it.
- **It does not guarantee the source is right.** It shows where it read each thing. Open it before an expensive decision.
- **It does not give legal advice.**

## Installation

### In the Claude app, no terminal

1. On this page, click **Code**, then **Download ZIP**, and unzip the file.
2. Open the `skills` folder and zip the `kanon` folder inside it.
3. In Claude, open **Plugins**, click **Add** and **Upload plugin**, and send the file. If your menu shows **Customize**, go to Skills, click **+**, **Create skill** and **Upload a skill**.
4. Start a conversation and attach your brand documents.

Code execution must be turned on in settings. If the menu looks different, see the [official help](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

### In Claude Code

```
/plugin marketplace add diegodcisaac/kanon
/plugin install kanon@kanon
```

### In other agents, with a terminal

```bash
npx skills add diegodcisaac/kanon -g
```

Requires [Node.js](https://nodejs.org) 22.20 or newer. `-g` installs it for all your projects.

## Check and draw it yourself

Both programs use plain Python, 3.9 or newer, with nothing to install:

```bash
python3 skills/kanon/scripts/conferir.py MARCA.md
python3 skills/kanon/scripts/pagina.py MARCA.md
```

The first finds rules without a source, expired proof and repeated codes. The second builds the page. The full format is in [formato.md](skills/kanon/references/formato.md), in Portuguese.

## When to use something else

| You want to | Use |
|---|---|
| Gather your brand's writing rules, with sources | This one |
| Choose the brand's themes and what it thinks about them | [Ethos](https://github.com/diegodcisaac/ethos) |
| Know whether a number holds up | [Básanos](https://github.com/diegodcisaac/basanos) |
| A broader standard, with strategy and visuals | [BRAND.md](https://github.com/caiopizzol/brand.md) |
| A whole brand system, with production protocols | [Brand OS](https://github.com/Aletorresco/brand-os) |
| The look of a site or app, for the AI | [DESIGN.md](https://github.com/google-labs-code/design.md) |

Already have a BRAND.md? The skill [reads it and converts it](skills/kanon/references/brand-md.md).

## Credits

The idea came from [awesome-design-md](https://github.com/VoltAgent/awesome-design-md), which documents the look of websites in files the AI reads. The visual page was inspired by the [TypeUI](https://github.com/bergside/typeui) brand kit. Putting a source on each rule, and giving each kind of source a different weight, already existed. The people who did it first are in [CREDITOS.md](CREDITOS.md).

Found a mistake? [Open an issue](https://github.com/diegodcisaac/kanon/issues). Changes are in the [version history](CHANGELOG.md).

## Author

<img src="assets/chocolat.png" align="right" width="120" alt="Chocolat, a brown bear with a small white flower by her ear">

Made by [Diego Isaac](https://diegoisaac.com.br), a brand strategist exploring AI, with help from Chocolat, the personal AI assistant in the banner.

## License

[MIT](LICENSE). The Pix brand belongs to the Central Bank of Brazil and appears here only as an example.
