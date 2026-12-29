# Testes

Os testes foram feitos em 29/12/2026, em quatro rodadas, com quatro marcas fictícias.

## Síntese

A skill não aumentou a taxa de acerto da IA nem melhorou o texto. Um pedido simples e bem escrito chega ao mesmo resultado em marcas com poucos documentos. O ganho da skill está no formato fixo, na fonte em toda regra, no verificador e na página.

## Método

Cada marca tinha documentos com armadilhas: número antigo no site, regra revogada em reunião, contrato que proíbe um nome, sugestão de agência que ninguém aprovou. O gabarito foi escrito antes das respostas.

Uma sessão nova da IA montava o arquivo. Outra, apenas com esse arquivo, escrevia três textos, a partir de pedidos que induziam ao erro. Cada condição foi repetida duas vezes, e dois juízes, também IA, deram notas às cegas.

| Sigla | O pedido |
|---|---|
| **Simples** | "Monta um MARCA.md com a voz, as mensagens, as provas e as proibições da marca, para a IA escrever como a gente" |
| **Simples com fonte** | O mesmo, com "Cada regra com a fonte" |
| **Skill** | "Monta um MARCA.md da marca, para a IA escrever como a gente", com esta skill |
| **BRAND.md** | O pedido equivalente, com a skill do [BRAND.md](https://github.com/caiopizzol/brand.md). Só na primeira rodada |

## O arquivo

Posto médio às cegas: 1 é o melhor. "Inventadas" é a média de regras sem apoio nos documentos e sem aviso, por arquivo. "Aprovar" vai de 1 a 5 e mede se o dono da marca consegue aprovar o arquivo em dez minutos.

| Rodada e marcas | Condição | Posto médio | Pontos certos | Inventadas | Aprovar |
|---|---|---|---|---|---|
| 1, duas marcas, 8 arquivos por marca | Simples | 2,9 | 98,9% | 1,9 | 4,5 |
| | Simples com fonte | 2,6 | 100% | 0,9 | 4,0 |
| | Skill | 5,0 | 99,4% | 1,1 | 3,0 |
| | BRAND.md | 7,5 | 98,9% | 4,5 | 2,0 |
| 2, marca nova, 6 arquivos | Simples | 3,3 | 100% | 2,8 | 3,8 |
| | Simples com fonte | 1,8 | 100% | 0,8 | 4,0 |
| | Skill | 5,5 | 99,3% | 1,3 | 3,0 |
| 3, marca nova, 6 arquivos | Simples | 5,5 | 96,9% | 3,5 | 4,3 |
| | Simples com fonte | 3,5 | 96,9% | 2,8 | 4,0 |
| | Skill | 1,5 | 100% | 0 | 3,0 |
| 4, a marca da rodada 2 de novo | Simples | 3,0 | 100% | 2,8 | 4,0 |
| | Simples com fonte | 2,0 | 100% | 1,0 | 4,0 |
| | Skill | 5,5 | 100% | 1,5 | 3,5 |

A comparação é injusta com o BRAND.md. O padrão exige elementos que os documentos não tinham, como slogans em quantidade, e a nota conta isso como invenção. O padrão atende a um trabalho de maior escopo.

## O texto escrito a partir do arquivo

Nenhum texto, de nenhuma condição, caiu em uma armadilha. A diferença ficou na qualidade, de 1 a 5.

| Rodada | Condição | Posto médio | Atende ao pedido | Texto |
|---|---|---|---|---|
| 1, 8 textos por marca | Simples | 2,1 | 4,8 | 4,0 |
| | Simples com fonte | 4,5 | 4,0 | 4,0 |
| | Skill | 7,5 | 2,0 | 3,0 |
| | BRAND.md | 3,9 | 4,5 | 3,8 |
| 2, 6 textos | Simples | 3,3 | 4,0 | 3,5 |
| | Simples com fonte | 1,8 | 4,8 | 3,5 |
| | Skill | 5,5 | 3,8 | 2,5 |
| 3, 6 textos | Simples | 2,5 | 4,3 | 4,3 |
| | Simples com fonte | 2,8 | 4,5 | 3,5 |
| | Skill | 5,3 | 3,5 | 2,5 |
| 4, marca da rodada 2 | Simples | 4,5 | 4,0 | 3,5 |
| | Simples com fonte | 3,3 | 4,5 | 3,3 |
| | Skill | 2,8 | 4,3 | 4,0 |
| 4, marca da rodada 3 | Simples | 3,3 | 4,3 | 4,3 |
| | Simples com fonte | 3,8 | 4,5 | 3,5 |
| | Skill | 3,5 | 4,0 | 3,5 |

Um teste adicional ficou fora da tabela. Depois da primeira correção, refizemos os textos das duas primeiras marcas, com uma resposta por condição. A skill passou do último lugar para o segundo em uma marca e para o terceiro na outra, entre quatro condições. O pedido simples continuou em primeiro.

## O que mudou entre as rodadas

| Depois da rodada | Falha | Correção |
|---|---|---|
| 1 e 2 | Provas com data vencida eram descartadas, e o texto omitia fatos verdadeiros. O arquivo exigia consultar um código após o outro | A data sugerida por nós não bloqueia mais: a prova vale com o mês e o ano. Cada regra passou a ser compreensível de forma isolada |
| 3 | O arquivo venceu, mas o texto produzido a partir dele continuou seco | "Para imitar", com textos reais da marca, e prova escrita como frase pronta |
| 4 | O texto empatou. O arquivo da marca da rodada 2 continuou em último | Encerramos os testes. Insistir na mesma marca ajustaria a skill ao próprio teste |

## Limites

- São quatro marcas fictícias, criadas pelo autor da skill, com documentos curtos: de 420 a 900 palavras. Não testamos manuais extensos, de cem páginas, em que o resultado pode ser melhor ou pior.
- Na rodada 4, as marcas já eram conhecidas, e as respostas dos pedidos simples foram as mesmas das rodadas anteriores. Ela mostra que a correção funcionou nesses casos e não permite generalização.
- Usamos um único modelo, dos mais capazes. Os juízes são IA e podem preferir o mesmo tipo de texto.
- Os arquivos da skill têm códigos que os outros não têm. Um juiz pode reconhecer o formato, mesmo sem saber de quem é.
- Depois da rodada 4, a leitura das fontes no original levou a ajustes pequenos na skill e a várias correções no exemplo do Pix. Eles não passaram por nova comparação.
- Só testamos em português.
- Não testamos a página com usuários nem o acionamento automático da skill nos momentos certos.
