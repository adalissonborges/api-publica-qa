# Casos de teste — API pública

| Caso | Cenário | Resultado esperado | Automatizado |
|------|---------|--------------------|--------------|
| CT-01 | ViaCEP: CEP válido (01001000) | 200, Praça da Sé / Sé / São Paulo / SP | Sim |
| CT-02 | ViaCEP: CEP inexistente (99999999) | 200 com `{"erro": "true"}` (achado: não é 404) | Sim |
| CT-03 | ViaCEP: CEP malformado (letras, tamanho errado) | 400 | Sim |
| CT-04 | ViaCEP: contrato da resposta | Campos presentes, todos string, UF com 2 letras | Sim |
| CT-05 | JSONPlaceholder: GET lista e GET /posts/1 | 200, 100 posts, schema do post | Sim |
| CT-06 | JSONPlaceholder: GET /posts/9999 | 404 | Sim |
| CT-07 | JSONPlaceholder: POST /posts | 201 + id 101; GET do id criado retorna 404 (não persiste) | Sim |
| CT-08 | JSONPlaceholder: PUT, PATCH, DELETE /posts/1 | 200 nos três | Sim |

## Matriz de rastreabilidade

| Critério de aceite | Caso(s) |
|--------------------|---------|
| CA1 | CT-01 |
| CA2 | CT-02 |
| CA3 | CT-03 |
| CA4 | CT-04 |
| CA5 | CT-05 |
| CA6 | CT-06 |
| CA7 | CT-07 |
| CA8 | CT-08 |
