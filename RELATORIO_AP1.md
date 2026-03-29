# AP1 — Análise Exploratória de Dados (AIDS_Classification.csv)

Este roteiro foi organizado para execução no **Google Colab** usando o arquivo `AIDS_Classification.csv`.

## Como executar no Colab
1. Faça upload de `AIDS_Classification.csv` para o ambiente do Colab.
2. Copie o conteúdo do script `ap1_aids_eda.py` para uma célula (ou execute com `!python ap1_aids_eda.py`).
3. O script exibirá os gráficos e salvará imagens (`.png`) com os resultados.

---

## Storytelling — Desafio 1 (Data Cleaning)
A limpeza de dados é o alicerce de qualquer análise clínica porque decisões médicas dependem de medições consistentes e comparáveis. Se idade, peso ou CD4 estiverem em tipo incorreto (por exemplo, texto em vez de número), cálculos como média, correlação e risco podem falhar silenciosamente ou gerar resultados absurdos, levando a interpretações perigosas sobre eficácia de tratamento e priorização de pacientes. Em um contexto hospitalar, um erro de tipo pode transformar um paciente de alto risco em “baixo risco” no relatório, distorcendo protocolos e recursos de cuidado.

---

## Storytelling — Desafio 2 (Box Plots)
Ao comparar os box plots de peso e idade por status de infecção, o ponto principal é observar **mediana**, **amplitude interquartil** e **outliers**. Se a mediana de idade/peso no grupo infectado estiver deslocada para baixo, há evidência visual de maior risco em pacientes mais jovens ou mais leves; se estiver muito próxima do grupo não infectado, o efeito isolado dessas variáveis parece fraco. Os outliers representam casos clínicos excepcionais (por exemplo, paciente leve que não evoluiu para infecção, ou paciente mais velho que evoluiu bem), lembrando que medicina real combina múltiplos fatores além de uma única variável.

---

## Storytelling — Desafio 3 (Barras por tratamento)
As médias de `cd420` por tratamento mostram uma diferença clara de performance entre protocolos. Quando uma barra se destaca acima das demais, ela sugere melhor manutenção/recuperação imunológica média ao longo das 20 semanas. Em apresentação para comitê de ética, a defesa do investimento deve enfatizar: (i) maior CD4 médio como sinal de benefício clínico agregado e (ii) transparência sobre variabilidade individual. Comparando melhor e pior barras, a distância vertical resume de forma direta o ganho médio esperado por paciente sob o protocolo superior.

---

## Storytelling — Desafio 4 (Scatter + correlação)
No gráfico de dispersão `cd40` vs `cd420`, uma tendência ascendente (correlação positiva) indica que pacientes com CD4 inicial maior tendem a permanecer com CD4 mais alto na semana 20. No dataset, a correlação calculada foi **moderada positiva (~0,584)**, sinalizando que a condição inicial importa, mas não determina tudo: há dispersão relevante, possivelmente associada a adesão, sintomas, tratamento e fatores clínicos não observados. Em termos de narrativa, o tratamento melhora trajetórias, porém parte da “jornada de recuperação” continua condicionada à reserva imunológica de partida.

---

## Exercício — Risco dos sintomas visíveis (probabilidades)
Com base nos cálculos no dataset:

- **P(Infectado)** ≈ **24,36%**
- **P(Infected | Symptom = 1)** ≈ **36,49%**
- **P(Infected | Symptom = 0)** ≈ **21,82%**

Interpretação prática:
- Sintomas iniciais funcionam como **alerta vermelho** (o risco sobe de ~21,8% para ~36,5%).
- Porém, ausência de sintomas **não** significa “fora de perigo”, porque o risco ainda é relevante (~1 em 5).
- Para política hospitalar, isso sugere priorização por risco, mas **não exclusão** de assintomáticos de triagens essenciais.

