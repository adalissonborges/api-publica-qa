# api-publica-qa

![testes](https://github.com/adalissonborges/api-publica-qa/actions/workflows/testes.yml/badge.svg)

Testes automatizados contra **APIs públicas reais** — ViaCEP e JSONPlaceholder —
com pytest + requests e CI no GitHub Actions.

A diferença para os outros projetos do meu portfólio: aqui o sistema testado
**não é meu**. As respostas vêm de serviços de terceiros, então o trabalho foi
investigar o comportamento real antes de escrever as asserções — e documentar
os achados, em vez de assumir o comportamento "esperado".

## Achados que os testes registram

- **ViaCEP, CEP inexistente:** não retorna 404. Responde `200` com
  `{"erro": "true"}` no corpo — quem consome precisa tratar o corpo, não só o status.
- **ViaCEP, CEP malformado:** retorna `400` com página HTML, não JSON.
- **JSONPlaceholder, POST:** simula a criação (`201` + id novo), mas **não persiste** —
  o GET do id criado retorna `404`. É uma API fake, e o teste prova isso.

## Como rodar

```bash
pip install -r testes/requirements.txt
pytest testes/ -v
```

## Documentação

No padrão de demanda que uso nos meus projetos, em [`docs/`](docs/):
demanda com critérios de aceite, plano de testes, casos de teste com matriz de
rastreabilidade e relatório de execução.
