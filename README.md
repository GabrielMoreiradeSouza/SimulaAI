# SimulaAI

Site estático de simulados para a Prova 2 de Inteligência Artificial. Possui 306 questões, distribuídas entre nove conteúdos, com modos de 10, 40 ou de 10 a 40 questões. Cada simulado mistura assuntos e dificuldades, embaralha as alternativas e apresenta correção comentada.

## Usar

Abra `index.html` em um navegador moderno ou publique os arquivos na raiz do GitHub Pages. Não há servidor, cadastro ou banco de dados; cada pessoa usa seu próprio navegador. Para testar localmente via HTTP:

```sh
python -m http.server 8000
```

Acesse `http://localhost:8000`. O progresso vale para o simulado aberto e não é sincronizado entre dispositivos.

## Conteúdo

Baseado nas aulas de classes abstratas, NumPy, Pandas, regressão linear, regressão múltipla, regressão logística e métricas, chatbots/Typebot e KNN. Como o slide de conceitos de machine learning estava corrompido, essa parte foi complementada com [IBM](https://www.ibm.com/think/topics/machine-learning) e [Google](https://developers.google.com/machine-learning/crash-course/overfitting/overfitting).

As questões estão em `questions.js`. Para regenerar o banco a partir das fontes incluídas, execute `python scripts/gerar_questoes.py`.
