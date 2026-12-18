# Dos registros às evidências: análise de dados do Programa Promotoras Legais Populares (DPESP)

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/cfpsantos1991-datos/plp-dpesp-analise-dados/blob/main/analise_plp_dpesp.ipynb)

Código e dados do Trabalho Final de Curso **"Dos registros às evidências: um modelo integrado de monitoramento e avaliação para o Programa Promotoras Legais Populares da Defensoria Pública do Estado de São Paulo"**, de Caio Fernandes Pereira Santos.

Especialização em Análise de Dados como Método de Apoio às Políticas Públicas, Instituto Três Rios, Universidade Federal Rural do Rio de Janeiro (UFRRJ), 2026. Orientador: Prof. Dr. Rulian Emmerick.

## O que o notebook faz

O notebook `analise_plp_dpesp.ipynb` reproduz todos os números, tabelas e figuras da seção 5.3 do TCC e o protótipo do painel gerencial da seção 5.7. Ele usa apenas dados da própria Defensoria e segue quatro etapas:

1. **Qualidade dos registros:** completude das variáveis por período (Tabela 3), possíveis duplicidades e concluintes acima das vagas.
2. **Oferta no tempo e no território:** vagas por ano (Figura 2) e por município.
3. **O Programa e a rede da Defensoria:**
   - se havia unidade da DPESP no município no ano de cada turma;
   - a rede de unidades e os municípios com turma, ano a ano (Figura 3), e o indicador de cobertura da rede;
   - o teste de sensibilidade do critério de presença (Tabela 4) e a comparação com uma distribuição ao acaso;
   - as unidades sem turma registrada com mais atendimentos em violência doméstica (Tabela 5).
4. **Protótipo do painel gerencial:** visões estratégica, tática e operacional do MIMA-ED (Figuras 4 a 6), geradas pelo módulo `painel.py`. É um protótipo em Python; a versão definitiva pode ser feita em uma ferramenta de BI, como o Power BI.

## Como rodar

**No Google Colab:** clique no botão "Abrir no Colab" acima e use *Ambiente de execução → Executar tudo*. A primeira célula baixa os dados deste repositório.

**No computador:**

```bash
git clone https://github.com/cfpsantos1991-datos/plp-dpesp-analise-dados.git
cd plp-dpesp-analise-dados
pip install pandas matplotlib openpyxl scipy ipywidgets jupyter
jupyter notebook analise_plp_dpesp.ipynb
```

## Dados

| Arquivo | Conteúdo | Fonte |
|---|---|---|
| `dados/turmas_plp.csv` | 46 turmas e eventos do Programa (2013–2025): data, município, vagas, inscritos e concluintes | Registros administrativos da DPESP (Quadros 1 e 2 do TCC) |
| `dados/TotalAtividades2013_civel.xlsx` a `dados/TotalAtividades2019_civel.xlsx` | Aba de atendimentos cíveis por unidade dos anuários estatísticos da DPESP, copiada sem alterações (as planilhas completas, com todas as áreas, estão no site da Defensoria) | [Estatísticas anuais – Corregedoria-Geral da DPESP](https://www.defensoria.sp.def.br/institucional/corregedoria-geral/estatisticas-anuais) |
| `dados/anuarios_pbi_2020_2025.csv` | Atendimentos cíveis e de violência doméstica por unidade e ano (2020–2025), atividade ordinária | Painéis Power BI das estatísticas anuais da DPESP |
| `painel.py` | Funções que desenham as três visões do protótipo do painel | Elaboração própria |

**Sobre os anuários de 2020 a 2025:** a Defensoria publica esses anos apenas em painéis do Power BI, sem planilha para baixar. Por isso, os totais por unidade foram extraídos pela interface pública de consulta dos próprios painéis, com os mesmos filtros que eles aplicam. A extração foi conferida com os valores exibidos nos painéis, como os 669.355 atendimentos cíveis de 2024 e os 813.333 de 2025. O arquivo traz só totais por unidade, sem nenhum dado de pessoas atendidas ou de defensores.

Colunas do arquivo, separadas por `|`:

- `unidade` e `ano`;
- `civ_at`: atendimentos cíveis;
- `civ_tot`: atendimentos e atos cíveis;
- `vd_at`: atendimentos em violência doméstica e familiar;
- `vd_tot`: atendimentos e atos em violência doméstica e familiar.

## Principais decisões de método

- **Presença de unidade:** considera-se que um município tem unidade da Defensoria no ano quando as unidades nele registraram pelo menos 50 atendimentos cíveis. A área cível é a única publicada de forma comparável em todos os anos (2013 a 2025), o que mantém o mesmo critério em toda a série. O corte de 50 separa lançamentos residuais (no máximo 47 em um ano, em geral meses antes da abertura de uma unidade) das unidades em funcionamento; o resultado é o mesmo com cortes entre 30 e 200 (Tabela 4). O primeiro ano em que um município atinge o corte não é necessariamente o ano de abertura da unidade.
- **Capital:** as unidades da capital são somadas no município de São Paulo.
- **Exclusões:** núcleos especializados e setores administrativos ficam fora da contagem.
- **Eventos:** o Seminário 25 anos e os Encontros sobre Desaparecimento são eventos, não cursos, e ficam fora das análises de oferta.
- **Mudança de sistema em 2024:** os anuários de 2024 e 2025 foram gerados por outro sistema, e os volumes não são comparáveis com os anos anteriores. Por isso a série usa só a presença da unidade, e os volumes aparecem apenas para 2025.

## Licença

Código sob licença MIT (ver `LICENSE`). Os anuários são dados públicos da Defensoria Pública do Estado de São Paulo.
