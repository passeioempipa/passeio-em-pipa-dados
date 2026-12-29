# passeio-em-pipa-dados

Datas de procura e preços "a partir de" que já aparecem em https://reservas.passeioempipa.com.br/, em um arquivo que o site https://www.passeioempipa.com.br/ lê.

- `gerar.py` lê a página pública e escreve `dados.json`. Se algo vier fora do esperado, para com erro e não troca o arquivo.
- Só dados públicos do site: nada de cliente, venda ou senha.
