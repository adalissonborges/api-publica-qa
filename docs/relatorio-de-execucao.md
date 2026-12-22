# Relatório de execução — API pública

**Data:** 22/12/2026
**Resultado:** 8/8 casos aprovados (execução local, contra as APIs reais)
**Veredito:** aprovado para publicação, após revisão

## Achados (o valor deste projeto)

1. **ViaCEP — CEP inexistente não retorna 404.**
   CEP bem-formado mas inexistente (99999999) responde `200` com
   `{"erro": "true"}` no corpo. Impacto: quem integra tratando só o status
   HTTP vai aceitar um endereço vazio como válido. O teste CT-02 fixa o
   comportamento real.

2. **ViaCEP — CEP malformado retorna HTML, não JSON.**
   Letras ou tamanho errado retornam `400` com página HTML. Impacto: cliente
   que tenta `response.json()` no erro quebra. CT-03 valida o status.

3. **JSONPlaceholder — POST não persiste.**
   A criação retorna `201` com id novo (101), mas o GET desse id retorna
   `404`. É o comportamento esperado de uma API fake, mas só aparece quando
   se testa o ciclo completo, não só a resposta do POST. CT-07 prova isso.

## Lições

- Investigar ao vivo antes de asserir: dois dos oito casos teriam sido
  escritos errados se eu assumisse o comportamento "padrão REST".
- Teste contra terceiro é também um alarme: se a API mudar sem aviso, o CI
  fica vermelho e a mudança aparece antes de chegar ao usuário.
