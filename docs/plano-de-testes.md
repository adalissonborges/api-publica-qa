# Plano de testes — API pública

## Objetivo

Validar o comportamento real de duas APIs públicas (ViaCEP e JSONPlaceholder)
nos cenários positivos, negativos e de contrato.

## Escopo

- ViaCEP: consulta de CEP válido, inexistente e malformado; contrato da resposta
- JSONPlaceholder: GET lista/id, GET inexistente, POST, PUT, PATCH, DELETE

## Estratégia

- pytest + requests, mesma stack dos outros repos do portfólio
- Investigar o comportamento ao vivo antes de escrever a asserção
  (não assumir 404 onde a API pode responder outra coisa)
- Achados registrados no relatório, com causa e impacto para quem consome
- CI no GitHub Actions a cada push

## Ambiente

- APIs públicas reais, sem chave, via HTTPS
- Python 3.12 no CI

## Critérios de entrada e saída

- Entrada: comportamento investigado ao vivo e documentado
- Saída: 8 casos automatizados verdes localmente e no CI

## Riscos

- API de terceiro fora do ar quebra o CI sem relação com o código
- Mudança de comportamento sem aviso (o teste vira alarme — que é o objetivo)
- JSONPlaceholder é fake: escrita não persiste, não serve como prova de CRUD real
