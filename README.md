# Gestão de Stocks – Moda em Rede

Aplicação de consola em Python para uma cadeia de lojas de roupa. Permite consultar o stock, registar entradas de mercadoria e vendas, transferir artigos entre lojas e ver estatísticas e alertas de stock baixo.

Trabalho prático de Aplicações Informáticas B, 12.º ano (12.ºSE3).

## Autores

- Henrique Castanheira
- Miguel Luzia

## Funcionalidades

- **Consultar stock:** por loja, por artigo, total na cadeia e visão geral.
- **Entrada de mercadoria:** soma as unidades recebidas ao stock de uma loja.
- **Venda:** subtrai ao stock e impede vendas superiores ao stock existente.
- **Transferência:** move unidades entre duas lojas diferentes.
- **Estatísticas e alertas:** totais, artigos e lojas com mais e menos stock, e artigos abaixo do limite mínimo (10 unidades).

## Como executar

É preciso ter o Python 3 instalado. No terminal, na pasta do projeto:

```
python gestao_stocks.py
```

Depois, é só escolher uma opção no menu escrevendo o número correspondente.

## Dados

- **Lojas:** Lisboa, Paris e Londres.
- **Artigos:** Camisola, Calças, Casaco, Bolsa e Boné.
- O stock está guardado numa matriz (linhas = lojas, colunas = artigos).

Os dados não são guardados em ficheiro, por isso voltam aos valores iniciais sempre que o programa é reiniciado.