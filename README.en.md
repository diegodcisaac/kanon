<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-en-dark.jpg">
  <img src="assets/banner-en.jpg" alt="Banner. On the left, the name Kanon and the line: The brand’s language rules in a single file, with the source of each one. On the right, four cards, from firmest to weakest: binding, decided, observed and suggested">
</picture>

# Kanon: brand rules with sources

**Consolidate the brand's language rules in a single file, with voice, messages, proof, prohibitions and the source of each one, so that the AI writes within them.**

[Versão em português](README.md)

> **Language note.** The skill is written in Brazilian Portuguese and replies in the language you write in. The file keeps its section names in Portuguese. It was tested only in Portuguese. *Marca* is Portuguese for brand.

Kanon serves people who write for a brand with AI support: marketing teams, agencies, writers and business owners. Send the brand guide, the site, the posts and the meeting notes. The AI extracts the rules, records the origin of each one and delivers two documents: `MARCA.md`, which guides the next texts, and a visual page for approval.

Kanon is a skill, that is, a package of instructions that an AI agent follows to carry out a method.

## The four origins

The origin of a rule defines the authority it has.

| Origin | Where it comes from | What the AI does |
|---|---|---|
| **norma** (binding) | Law, regulator or contract | Complies. If the request goes against the rule, it does not write that part |
| **decidida** (decided) | The person responsible for the brand wrote or stated it | Complies, or asks before going against it |
| **observada** (observed) | A habit identified in the pieces, with the count: "9 out of 12 posts" | Follows it, unless asked otherwise |
| **sugerida** (suggested) | An inference by the AI or by whoever assembled the file, without approval | Only offers it |

One question settles doubtful cases: **if the rule were broken, who would be right in the argument?**

Proof has its own classification: **liberada** (cleared), **com recorte** (cleared with a limit), **vencida** (expired) or **sem prova** (no proof). Proof that is cleared or cleared with a limit comes written as an advertising line, with the limit included.

## Example

The example is Pix, Brazil's instant payment system, and uses only public pages from the Central Bank and two public news agencies. The Central Bank did not produce, review or approve this material.

> **P3 · com recorte** "For individuals, transferring and paying with Pix in your own bank's app is free."
> Always say: individuals, transferring and paying, in the app of the bank or payment institution that holds the account.
>
> **P7 · sem prova** "188 million people use Pix."
> Missing: that number counts something else. It is people and companies with a registered key, whether they use it or not.
>
> **N1 · norma** Never imply that Pix is a product or service exclusive to your institution.

The top of the page generated for approval, in Portuguese:

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/pagina-pix-dark.jpg">
  <img src="assets/pagina-pix.jpg" alt="Top of the page generated for Pix, in Portuguese: a message, the colors from the guide, a voice rule, a proof with a limit, a prohibition and a conflict between two values of green">
</picture>

- [The Pix MARCA.md](skills/kanon/exemplos/pix/MARCA.md), in Portuguese
- [Where the sources diverged and how each case was resolved](skills/kanon/exemplos/pix/leia-me.md), in Portuguese
- [The full page](skills/kanon/exemplos/pix/pagina.html): download the file and open it in your browser

## Deliverables

1. The `MARCA.md`, kept as a draft until someone from the brand approves it.
2. The list of claims the brand makes today and cannot prove.
3. Up to three conflicts between the documents, each one phrased as a short question.
4. A visual page with all the rules, when the AI can run code. The page opens offline.

## How to use it

Attach the documents and adapt one of these requests:

- "Build a MARCA.md from these documents: [files]"
- "What are we allowed to promise? [site and sales material]"
- "The AI doesn't write like my brand. Here are ten posts I like: [posts]"
- "Update our MARCA.md: this has changed"

Before you send the material, remove personal data, prices and confidential information.

## Test results

**A good AI model already does almost all of this with a well-written request.** If you need a quick file, ask for "a MARCA.md with voice, messages, proof and prohibitions, each rule with its source". In three of the four fictional brands in the tests, that request came out ahead of the skill, on average, in blind comparisons. In the fourth, the skill came out ahead.

The text written from the file did not improve either. In the first versions it was worse, too dry. After the corrections, it tied. The skill's file seemed slower to approve: a score of 3.0 to 3.5, out of 5, against 3.8 to 4.5 for the simple requests.

The skill adds a consistent format, a checker, the visual page and the ability for other skills to read the file. On the last new brand, it invented no rules, while the simple requests invented about three each. On the other brands, this advantage did not appear. The numbers, the versions that lost and the limits are in [TESTES.md](TESTES.md) (in Portuguese).

## Limits

- **Creating the brand is an earlier stage.** Positioning, name, tagline and visual identity must already exist. Colors, typography and logo enter the file only if they have been defined.
- **Approval belongs to a person.** The file starts as a draft.
- **The cited source may be wrong.** The skill shows where it read each item. Open the source before a high-cost decision.
- **The result is not legal advice.**

## Installation

### In the Claude app, without a terminal

1. On the [main page of the repository](https://github.com/diegodcisaac/kanon), click **Code**, then **Download ZIP**. Unzip the file.
2. Open the `skills` folder and compress the `kanon` folder inside it.
3. In Claude, open **Plugins**, click **Add**, then **Upload plugin**, and send the compressed file. If the menu shows **Customize**, go to Skills, click **+**, then **Create skill** and **Upload a skill**.
4. Start a conversation and attach the brand's documents.

Code execution must be enabled in the settings. If the menu differs, see the [official help](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

### In Claude Code

```
/plugin marketplace add diegodcisaac/kanon
/plugin install kanon@kanon
```

### In other agents, with a terminal

```bash
npx skills add diegodcisaac/kanon -g
```

Requires [Node.js](https://nodejs.org) 22.20 or later. The `-g` option installs the skill for all projects.

## Checking and page, without AI

The two programs require Python 3.9 or later, with no libraries to install:

```bash
python3 skills/kanon/scripts/conferir.py MARCA.md
python3 skills/kanon/scripts/pagina.py MARCA.md
```

The first flags rules without a source, expired proof and repeated codes. The second generates the page. [formato.md](skills/kanon/references/formato.md) (in Portuguese) describes the complete format.

## Related skills and standards

| Goal | Resource |
|---|---|
| Consolidate the brand's writing rules, with the source | Kanon |
| Define the brand's territories and its point of view in each one | [Ethos](https://github.com/diegodcisaac/ethos) |
| Check whether a number holds up | [Básanos](https://github.com/diegodcisaac/basanos) |
| Adopt a broader standard, with strategy and visual identity. The specification is in English | [BRAND.md](https://github.com/caiopizzol/brand.md) |
| Adopt a complete brand system, with production protocols, in English | [Brand OS](https://github.com/Aletorresco/brand-os) |
| Describe the look of a site or app to the AI | [DESIGN.md](https://github.com/google-labs-code/design.md) |

If you already have a BRAND.md, the skill [reads and converts the file](skills/kanon/references/brand-md.md).

## Origin of the name

In ancient Greek, *kanṓn* was any straight rod and also the ruler used by masons and carpenters. The word later came to designate a rule and a standard. Applying it to brands is our interpretation.

## Credits

The inspiration came from [awesome-design-md](https://github.com/VoltAgent/awesome-design-md), which documents the look of websites in files that the AI reads. The visual page is inspired by the [TypeUI](https://github.com/bergside/typeui) brand kit. Recording the source of each rule and giving a different weight to each type of source are practices that already existed. [CREDITOS.md](CREDITOS.md) (in Portuguese) indicates who adopted them first.

To report an error, [open an issue](https://github.com/diegodcisaac/kanon/issues). Changes are in the [version history](CHANGELOG.md).

## Author

<img src="assets/chocolat.png" align="right" width="120" alt="Chocolat, a brown bear with a small white flower by her ear">

[Diego Isaac](https://diegoisaac.com.br) is a brand strategist who develops AI skills for strategy, branding and communication. Chocolat, the author's personal AI assistant, collaborated on the project. The tale [A ursa que sabia o norte e quis saber o destino](https://diegoisaac.com.br/chocolat.html), in Portuguese, imagines how that partnership began.

## License

[MIT](LICENSE). The Pix brand belongs to the Central Bank of Brazil and appears here only as an example.
