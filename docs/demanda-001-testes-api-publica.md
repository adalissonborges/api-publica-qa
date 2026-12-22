# Demanda 001 — Testes contra API pública real

**Status:** em revisão (aguardando aprovação antes de publicar)
**Próximo na linha:** Adálisson (revisão) → publicação no GitHub

## Contexto

Os projetos anteriores do portfólio testam sistemas próprios. Esta demanda
valida a integração com serviços de terceiros que não controlamos, onde a
resposta pode fugir do esperado e precisa ser investigada.

## História de usuário

Como consumidor de APIs públicas (ViaCEP e JSONPlaceholder), quero uma suíte
automatizada que comprove o comportamento real dos serviços — incluindo os
casos negativos — para integrar com segurança e detectar mudanças sem aviso.

## Critérios de aceite

- [x] CA1 — CEP válido retorna 200 com logradouro, bairro, cidade e UF corretos
- [x] CA2 — CEP inexistente tem o comportamento real investigado e documentado
- [x] CA3 — CEP malformado retorna erro de cliente (400)
- [x] CA4 — Contrato da resposta validado por campos e tipos, não só pelo status
- [x] CA5 — GET de lista e por id retorna 200 com schema esperado
- [x] CA6 — GET de id inexistente retorna 404
- [x] CA7 — POST retorna 201 e a persistência (ou a falta dela) é verificada
- [x] CA8 — PUT, PATCH e DELETE retornam os status esperados

## Fora de escopo

- Testes de carga/performance (próximo projeto da fila: k6)
- Autenticação (as duas APIs são públicas, sem chave)
