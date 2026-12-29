<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-pt-dark.jpg">
  <img src="assets/banner-pt.jpg" alt="Banner. À esquerda, o nome Kanon e a frase: O que a IA pode dizer em nome da marca, e de onde veio cada regra. À direita, quatro cartões, do mais firme ao mais fraco: norma, decidida, observada e sugerida">
</picture>

# Kanon: regras de marca com fonte

**Junte o que a sua marca já decidiu em um arquivo que a IA lê: voz, mensagens, provas e proibições, cada regra com a fonte.**

[English version](README.en.md)

Serve para quem escreve por uma marca com ajuda da IA: gente de marketing, agência, redação, dono de negócio. Você entrega o manual, o site, os posts e as atas. A IA devolve um `MARCA.md`, que diz como a marca fala, o que ela pode afirmar e o que nunca diz, e uma página para mostrar a quem aprova.

Uma skill é um conjunto de instruções que ensina a IA a fazer um trabalho.

## Por que Kanon

Em grego antigo, *kanṓn* era qualquer vara reta. Também era a régua de pedreiros e carpinteiros. Depois a palavra passou a dizer regra e padrão. A ligação com marca é interpretação nossa: antes de publicar o texto, encoste a régua.

## Experimente

Copie um destes e junte os seus documentos:

- "Monta um MARCA.md com estes documentos: [arquivos]"
- "O que a gente pode prometer? [site e material de venda]"
- "A IA não escreve como a minha marca. Aqui estão dez posts de que eu gosto: [posts]"
- "Atualiza o nosso MARCA.md: isto mudou"

Antes de enviar, tire dados pessoais, preços e o que for confidencial.

## As quatro origens

| Origem | De onde veio | O que a IA faz |
|---|---|---|
| **norma** | Lei, regulador, contrato | Cumpre. Se o pedido contrariar, não escreve essa parte |
| **decidida** | Quem responde pela marca escreveu ou disse | Cumpre, ou pergunta antes de contrariar |
| **observada** | Hábito, com a contagem: "9 de 12 posts" | Segue, se ninguém pediu outra coisa |
| **sugerida** | Palpite. Ninguém aprovou | Só oferece |

A pergunta que separa uma da outra: **quem ganharia a discussão se você descumprisse a regra?**

As provas têm a sua própria situação: **liberada**, **com recorte**, **vencida** ou **sem prova**. O que está liberado ou com recorte já vem escrito como frase de anúncio, com o limite dentro.

## Veja funcionando

O exemplo é o Pix, feito só com páginas públicas do Banco Central e de duas agências públicas de notícias. O Banco Central não fez, não revisou e não aprovou nada disto.

> **P3 · com recorte** "Para pessoa física, transferir e comprar com Pix pelo aplicativo do seu banco é grátis."
> Diga junto: pessoa física, transferir e comprar, pelo aplicativo do banco ou da instituição de pagamento em que tem a conta.
>
> **P7 · sem prova** "188 milhões de pessoas usam o Pix."
> Falta: a conta é outra. São pessoas e empresas com chave cadastrada, usem ou não.
>
> **N1 · norma** Nunca dê a entender que o Pix é produto ou serviço exclusivo da sua instituição.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/pagina-pix-dark.jpg">
  <img src="assets/pagina-pix.jpg" alt="Alto da página gerada para o Pix: a mensagem Faça um Pix, as cores do manual, uma regra de voz, uma prova com recorte, uma proibição e um conflito entre dois valores de verde">
</picture>

- [O MARCA.md do Pix](skills/kanon/exemplos/pix/MARCA.md)
- [O que as fontes diziam diferente, e como cada caso foi resolvido](skills/kanon/exemplos/pix/leia-me.md)
- [A página inteira](skills/kanon/exemplos/pix/pagina.html): baixe e abra no navegador

## O que você recebe

1. O `MARCA.md`, em rascunho até alguém da marca aprovar.
2. A lista do que a marca diz hoje e não consegue provar.
3. Até três conflitos entre os seus documentos, cada um em uma pergunta curta.
4. Uma página com tudo desenhado, se a IA puder rodar código. Ela abre sem internet.

## O que os testes mostraram

**Uma IA boa já faz quase tudo isso com um pedido bem escrito.** Se você só quer um arquivo rápido, peça "monta um MARCA.md com a voz, as mensagens, as provas e as proibições, cada regra com a fonte". Em três das quatro marcas inventadas dos testes, esse pedido ficou, em média, à frente da skill nas comparações às cegas. Na quarta, a skill ficou à frente.

O texto escrito a partir do arquivo também não ficou melhor. Nas primeiras versões ficou pior, seco demais. Depois das correções, empatou. E o arquivo da skill pareceu mais demorado de aprovar: nota de 3,0 a 3,5, em 5, contra 3,8 a 4,5 dos pedidos simples.

O que a skill entrega a mais: o mesmo formato toda vez, um verificador, a página e a leitura por outras skills. Na última marca nova, ela não inventou regra nenhuma, e os pedidos simples inventaram cerca de três cada um. Nas outras, essa vantagem não apareceu. Os números, as versões que perderam e os limites estão em [TESTES.md](TESTES.md).

## O que ela não faz

- **Não cria a marca.** Posicionamento, nome, slogan e identidade visual vêm de antes. Cor, letra e logo entram só se já existem.
- **Não aprova nada.** O arquivo nasce rascunho, e quem aprova é uma pessoa.
- **Não garante que a fonte está certa.** Ela mostra onde leu. Abra antes de uma decisão cara.
- **Não dá parecer jurídico.**

## Instalação

### No aplicativo Claude, sem terminal

1. Nesta página, clique em **Code**, depois em **Download ZIP**, e descompacte o arquivo.
2. Abra a pasta `skills` e compacte a pasta `kanon` que está dentro dela.
3. No Claude, abra **Plugins**, clique em **Add** e em **Upload plugin**, e envie o arquivo. Se o seu menu mostrar **Customize**, vá em Skills, clique em **+**, em **Create skill** e em **Upload a skill**.
4. Abra uma conversa e anexe os documentos da marca.

A execução de código precisa estar ligada nas configurações. Se o menu estiver diferente, veja a [ajuda oficial](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

### No Claude Code

```
/plugin marketplace add diegodcisaac/kanon
/plugin install kanon@kanon
```

### Em outros agentes, com terminal

```bash
npx skills add diegodcisaac/kanon -g
```

Precisa do [Node.js](https://nodejs.org) 22.20 ou mais novo. O `-g` instala para todos os seus projetos.

## Para conferir e desenhar sozinho

Os dois programas usam só Python, 3.9 ou mais novo, sem instalar nada:

```bash
python3 skills/kanon/scripts/conferir.py MARCA.md
python3 skills/kanon/scripts/pagina.py MARCA.md
```

O primeiro acha regra sem fonte, prova vencida e código repetido. O segundo gera a página. O formato inteiro está em [formato.md](skills/kanon/references/formato.md).

## Quando usar outra

| Você quer | Use |
|---|---|
| Juntar as regras de texto da marca, com a fonte | Esta |
| Escolher os temas da marca e o que ela pensa sobre eles | [Ethos](https://github.com/diegodcisaac/ethos) |
| Saber se um número se sustenta | [Básanos](https://github.com/diegodcisaac/basanos) |
| Um padrão mais amplo, com estratégia e visual. A especificação é em inglês | [BRAND.md](https://github.com/caiopizzol/brand.md) |
| Um sistema de marca inteiro, com protocolos de produção, em inglês | [Brand OS](https://github.com/Aletorresco/brand-os) |
| O visual de um site ou aplicativo para a IA | [DESIGN.md](https://github.com/google-labs-code/design.md) |

Já tem um BRAND.md? A skill [lê e converte](skills/kanon/references/brand-md.md).

## Créditos

A inspiração veio do [awesome-design-md](https://github.com/VoltAgent/awesome-design-md), que documenta o visual de sites em arquivos que a IA lê. A página visual foi inspirada no brand kit do [TypeUI](https://github.com/bergside/typeui). Pôr a fonte em cada regra, e dar peso diferente a cada tipo de fonte, já existia. Quem fez antes está em [CREDITOS.md](CREDITOS.md).

Encontrou um erro? [Abra uma issue](https://github.com/diegodcisaac/kanon/issues). As mudanças estão no [histórico de versões](CHANGELOG.md).

## Autor

<img src="assets/chocolat.png" align="right" width="120" alt="Chocolat, uma ursa marrom com uma pequena flor branca junto à orelha">

Feito por [Diego Isaac](https://diegoisaac.com.br), estrategista de marcas explorando a IA, com a ajuda da Chocolat, a assistente pessoal de IA que aparece no banner.

## Licença

[MIT](LICENSE). A marca Pix é do Banco Central do Brasil e aparece aqui só como exemplo.
