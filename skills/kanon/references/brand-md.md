# MARCA.md e BRAND.md

O [BRAND.md](https://github.com/caiopizzol/brand.md), de Caio Pizzol, é um padrão aberto para identidade de marca, com estratégia, voz, visual e, se a marca quiser, governança. A especificação é em inglês, e o arquivo pode ser em inglês ou em português do Brasil. O MARCA.md cobre a parte verbal, registra o visual que já existe e faz uma coisa a mais: põe a origem em cada regra e muda o peso dela por causa disso.

Os dois podem morar no mesmo projeto. Se a pessoa já tem um BRAND.md, não refaça: use-o como fonte.

## De MARCA.md para BRAND.md (versão 0.3.0 do padrão)

| MARCA.md | BRAND.md |
|---|---|
| Voz | Voice > Tonal Rules. Palavras preferidas e recusadas: Voice > Vocabulary |
| Mensagens | Voice > Message Pillars e Phrases |
| Provas **liberada** e **com recorte** | Governance > Claims, como aprovada, com a fonte e o limite |
| Provas **vencida** e **sem prova** | Governance > Claims, como proibida ou rascunho |
| Proibições sobre identidade | Strategy > Guardrails |
| Proibições sobre nomes | Governance > Naming |
| Visual | Visual > Core Colors, Typefaces e Logo & Marks |
| Em aberto, Fontes | Não têm lugar próprio. Mantenha as duas seções no fim |
| Regras **sugeridas** | Fora. Não entram como regra aprovada |

Mantenha a origem e a fonte entre colchetes em cada linha. O padrão só pede fonte nas afirmações públicas (Claims) e a licença das letras, e não proíbe nas outras.

O BRAND.md exige seções que o MARCA.md não tem, como público, posicionamento, personalidade, referências, promessa e direção de arte, além de quantidades: quatro a cinco slogans, cinco a oito frases, oito a doze regras de tom. Não invente para preencher. Entregue o que há e liste o que falta.

## De BRAND.md para MARCA.md

1. O BRAND.md entra na tabela como uma fonte, tipo `documento da marca`, com a data do arquivo.
2. Pergunte quem aprovou. Se ninguém souber dizer, as regras entram como **sugerida**.
3. Cada item de Claims passa pelo teste das provas. "Aprovada" lá não vira "liberada" aqui sem abrir a fonte.

## Outros formatos

- [Brand OS](https://github.com/Aletorresco/brand-os), de Aletorresco: o mais parecido com o MARCA.md na ideia. Marca cada regra com a situação da evidência, põe as situações em ordem de peso e dá uma saída segura para cada dúvida. É mais amplo (estratégia, visual completo, protocolos de produção) e maior.
- [guillaumesimon/brand.md](https://github.com/guillaumesimon/brand.md): regras em prosa com campos YAML e um verificador. As afirmações têm situação (aprovada, em revisão, proibida) e evidência, e cada "não faça" pede a exceção.
- [DESIGN.md](https://github.com/google-labs-code/design.md): o visual de uma tela ou site. Componentes, espaçamento e layout moram lá.
