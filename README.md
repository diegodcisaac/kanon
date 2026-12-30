<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-pt-dark.jpg">
  <img src="assets/banner-pt.jpg" alt="Banner. À esquerda, o nome Kanon e a frase: As regras de linguagem da marca em um único arquivo, com a fonte de cada uma. À direita, quatro cartões, do mais firme ao mais fraco: norma, decidida, observada e sugerida">
</picture>

# Kanon: regras de marca com fonte

**Consolide em um único arquivo as regras de linguagem da marca, com a voz, as mensagens, as provas, as proibições e a fonte de cada uma, para que a IA escreva dentro delas.**

[English version](README.en.md)

O Kanon atende quem escreve por uma marca com o apoio da IA: equipes de marketing, agências, redatores e donos de negócio. Envie o manual, o site, as publicações e as atas. A IA extrai as regras, registra a origem de cada uma e entrega dois documentos: o `MARCA.md`, que orienta os próximos textos, e uma página visual para a aprovação.

O Kanon é uma skill, ou seja, um pacote de instruções que um agente de IA segue para executar um método.

## As quatro origens

A origem da regra define a autoridade que ela tem.

| Origem | Procedência | Conduta da IA |
|---|---|---|
| **norma** | Lei, regulador ou contrato | Cumpre. Se o pedido contrariar a norma, não escreve essa parte |
| **decidida** | Quem responde pela marca escreveu ou declarou | Cumpre ou pergunta antes de contrariar |
| **observada** | Hábito identificado nas peças, com a contagem: "9 de 12 posts" | Segue, salvo pedido em contrário |
| **sugerida** | Dedução da IA ou de quem montou o arquivo, sem aprovação | Apenas oferece |

Uma pergunta resolve os casos de dúvida: **se a regra fosse descumprida, quem teria razão na discussão?**

As provas têm classificação própria: **liberada**, **com recorte**, **vencida** ou **sem prova**. As liberadas e as com recorte já vêm redigidas como frase de anúncio, com o limite incluído.

## Exemplo

O exemplo é o Pix e usa apenas páginas públicas do Banco Central e de duas agências públicas de notícias. O Banco Central não elaborou, não revisou e não aprovou este material.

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
- [As divergências entre as fontes e a solução de cada caso](skills/kanon/exemplos/pix/leia-me.md)
- [A página completa](skills/kanon/exemplos/pix/pagina.html): baixe o arquivo e abra no navegador

## Entregas

1. O `MARCA.md`, mantido como rascunho até a aprovação de alguém da marca.
2. A lista das afirmações que a marca faz hoje e não consegue provar.
3. Até três conflitos entre os documentos, cada um formulado em uma pergunta curta.
4. Uma página visual com todas as regras, quando a IA puder executar código. A página abre sem internet.

## Como usar

Anexe os documentos e adapte um destes pedidos:

- "Monta um MARCA.md com estes documentos: [arquivos]"
- "O que a gente pode prometer? [site e material de venda]"
- "A IA não escreve como a minha marca. Aqui estão dez posts de que eu gosto: [posts]"
- "Atualiza o nosso MARCA.md: isto mudou"

Antes de enviar o material, remova dados pessoais, preços e informações confidenciais.

## Resultados dos testes

**Um bom modelo de IA já faz quase tudo isso com um pedido bem escrito.** Se você precisa de um arquivo rápido, peça "monta um MARCA.md com a voz, as mensagens, as provas e as proibições, cada regra com a fonte". Em três das quatro marcas fictícias dos testes, esse pedido ficou, em média, à frente da skill nas comparações às cegas. Na quarta, a skill ficou à frente.

O texto escrito a partir do arquivo também não melhorou. Nas primeiras versões ficou pior, seco demais. Depois das correções, empatou. O arquivo da skill pareceu mais demorado de aprovar: nota de 3,0 a 3,5, em 5, contra 3,8 a 4,5 dos pedidos simples.

A skill acrescenta formato constante, um verificador, a página visual e a leitura por outras skills. Na última marca nova, ela não inventou nenhuma regra, enquanto os pedidos simples inventaram cerca de três cada um. Nas outras marcas, essa vantagem não apareceu. Os números, as versões que perderam e os limites estão em [TESTES.md](TESTES.md).

## Limites

- **A criação da marca é uma etapa anterior.** Posicionamento, nome, slogan e identidade visual precisam existir. Cores, tipografia e logotipo só entram no arquivo se já estiverem definidos.
- **A aprovação cabe a uma pessoa.** O arquivo nasce como rascunho.
- **A fonte citada pode estar errada.** A skill mostra onde leu. Abra a fonte antes de uma decisão de alto custo.
- **O resultado não é parecer jurídico.**

## Instalação

### No aplicativo Claude, sem terminal

1. Nesta página, clique em **Code** e em **Download ZIP**. Descompacte o arquivo.
2. Abra a pasta `skills` e compacte a pasta `kanon`, que está dentro dela.
3. No Claude, abra **Plugins**, clique em **Add** e em **Upload plugin** e envie o arquivo compactado. Se o menu exibir **Customize**, acesse Skills, clique em **+**, em **Create skill** e em **Upload a skill**.
4. Inicie uma conversa e anexe os documentos da marca.

A execução de código precisa estar ativada nas configurações. Se o menu for diferente, consulte a [ajuda oficial](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

### No Claude Code

```
/plugin marketplace add diegodcisaac/kanon
/plugin install kanon@kanon
```

### Em outros agentes, com terminal

```bash
npx skills add diegodcisaac/kanon -g
```

Requer [Node.js](https://nodejs.org) 22.20 ou superior. A opção `-g` instala a skill para todos os projetos.

## Verificação e página, sem IA

Os dois programas exigem Python 3.9 ou superior, sem instalação de bibliotecas:

```bash
python3 skills/kanon/scripts/conferir.py MARCA.md
python3 skills/kanon/scripts/pagina.py MARCA.md
```

O primeiro aponta regras sem fonte, provas vencidas e códigos repetidos. O segundo gera a página. O arquivo [formato.md](skills/kanon/references/formato.md) descreve o formato completo.

## Skills e padrões relacionados

| Objetivo | Recurso |
|---|---|
| Consolidar as regras de texto da marca, com a fonte | Kanon |
| Definir os territórios da marca e o ponto de vista em cada um | [Ethos](https://github.com/diegodcisaac/ethos) |
| Verificar se um número se sustenta | [Básanos](https://github.com/diegodcisaac/basanos) |
| Adotar um padrão mais amplo, com estratégia e identidade visual. A especificação está em inglês | [BRAND.md](https://github.com/caiopizzol/brand.md) |
| Adotar um sistema de marca completo, com protocolos de produção, em inglês | [Brand OS](https://github.com/Aletorresco/brand-os) |
| Descrever para a IA o visual de um site ou aplicativo | [DESIGN.md](https://github.com/google-labs-code/design.md) |

Se você já tem um BRAND.md, a skill [lê e converte o arquivo](skills/kanon/references/brand-md.md).

## Origem do nome

Em grego antigo, *kanṓn* era qualquer vara reta e, também, a régua de pedreiros e carpinteiros. Depois a palavra passou a designar regra e padrão. A aplicação a marcas é interpretação nossa.

## Créditos

A inspiração veio do [awesome-design-md](https://github.com/VoltAgent/awesome-design-md), que documenta o visual de sites em arquivos que a IA lê. A página visual se inspira no brand kit do [TypeUI](https://github.com/bergside/typeui). Registrar a fonte de cada regra e atribuir peso diferente a cada tipo de fonte são práticas que já existiam. O arquivo [CREDITOS.md](CREDITOS.md) indica quem as adotou antes.

Para apontar um erro, [abra uma issue](https://github.com/diegodcisaac/kanon/issues). As mudanças estão no [histórico de versões](CHANGELOG.md).

## Autor

<img src="assets/chocolat.png" align="right" width="120" alt="Chocolat, uma ursa marrom com uma pequena flor branca junto à orelha">

[Diego Isaac](https://diegoisaac.com.br) é estrategista de marcas e desenvolve skills de IA para estratégia, marca e comunicação. A Chocolat, sua assistente pessoal de IA, colaborou no projeto. O conto [A ursa que sabia o norte e quis saber o destino](https://diegoisaac.com.br/chocolat.html) imagina como essa parceria começou.

## Licença

[MIT](LICENSE). A marca Pix é do Banco Central do Brasil e aparece aqui só como exemplo.
