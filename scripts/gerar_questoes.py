import ast,json,random,os
from pathlib import Path
R=random.Random(49)
out=Path(__file__).resolve().parents[1]
labels=['Classes abstratas','NumPy','Pandas','Machine Learning','Regressão linear','Regressão múltipla','Regressão logística e métricas','Chatbots e Typebot','KNN']
facts={
'Classes abstratas':[
('Uma classe abstrata pode definir um contrato para subclasses.','Uma classe abstrata obriga todas as subclasses a ter nomes iguais.'),('ABC e abstractmethod pertencem ao módulo abc.','ABC e abstractmethod pertencem ao módulo random.'),('Uma classe com método abstrato pendente não pode ser instanciada.','Uma classe com método abstrato pendente deve ser instanciada antes da implementação.'),('Uma subclasse concreta implementa os métodos abstratos herdados.','Uma subclasse concreta deve excluir todos os métodos herdados.'),('Uma classe abstrata pode conter métodos concretos.','Uma classe abstrata não pode conter qualquer método concreto.'),('Herança permite que uma subclasse aproveite comportamentos da classe base.','Herança impede que uma subclasse acrescente comportamentos próprios.'),('A abstração pode padronizar operações como calcular_tempo.','A abstração garante que todos os transportes tenham a mesma velocidade.'),('Em Python, @abstractmethod marca um método abstrato.','O decorador @abstractmethod executa automaticamente o método a cada segundo.')],
'NumPy':[
('Um ndarray pode representar dados em uma ou várias dimensões.','Um ndarray só pode representar uma única dimensão.'),('shape informa o tamanho dos eixos de um array.','shape retorna sempre a soma dos elementos do array.'),('ndim informa a quantidade de dimensões de um array.','ndim informa o maior valor numérico de um array.'),('Uma fatia básica pode compartilhar dados com o array original.','Toda fatia básica cria obrigatoriamente uma cópia independente.'),('O método copy() cria uma cópia independente do array.','O método copy() sempre altera o array original.'),('O operador * multiplica arrays compatíveis elemento a elemento.','O operador * em arrays sempre realiza produto matricial.'),('Em matrizes 2D, sum(axis=0) produz somas por coluna.','Em matrizes 2D, sum(axis=0) produz obrigatoriamente somas por linha.'),('A expressão a[a > 3] pode filtrar valores com uma máscara booleana.','A expressão a[a > 3] altera obrigatoriamente todos os elementos para 3.')],
'Pandas':[
('Series é uma estrutura unidimensional com índice.','Series é obrigatoriamente uma tabela com duas dimensões.'),('DataFrame organiza dados em linhas e colunas.','DataFrame aceita somente uma linha e uma coluna.'),('loc seleciona usando rótulos.','loc seleciona exclusivamente por posições inteiras, nunca por rótulos.'),('iloc seleciona usando posições inteiras.','iloc seleciona exclusivamente por rótulos textuais.'),('isna() identifica valores ausentes.','isna() substitui obrigatoriamente dados ausentes por zero.'),('fillna() permite preencher valores ausentes.','fillna() sempre exclui o arquivo inteiro.'),('groupby permite agrupar registros para agregação.','groupby altera todos os valores do DataFrame para texto.'),('merge pode relacionar tabelas por chaves.','merge serve exclusivamente para desenhar gráficos.')],
'Machine Learning':[
('Aprendizado supervisionado usa exemplos com respostas conhecidas.','Aprendizado supervisionado nunca utiliza exemplos rotulados.'),('Aprendizado não supervisionado pode encontrar grupos sem rótulos.','Aprendizado não supervisionado exige o rótulo correto de cada exemplo.'),('Classificação prevê categorias, como fraude ou normal.','Classificação sempre prevê um preço numérico contínuo.'),('Regressão é usada para prever valores numéricos.','Regressão só pode ser usada para prever nomes de categorias.'),('No aprendizado por reforço, um agente interage com um ambiente e recebe recompensas.','No aprendizado por reforço, recompensas e ações não têm qualquer papel.'),('O conjunto de teste ajuda a avaliar a generalização ao final.','O conjunto de teste deve ser usado repetidamente para escolher todos os hiperparâmetros.'),('Overfitting pode apresentar bom treino e desempenho ruim em dados novos.','Overfitting significa necessariamente que treino e teste têm erro zero.'),('Um hiperparâmetro como k é escolhido durante o desenvolvimento.','O valor de k do KNN é sempre um coeficiente aprendido por mínimos quadrados.')],
'Regressão linear':[
('A regressão linear simples relaciona uma saída numérica a um preditor.','A regressão linear simples exige pelo menos três preditores.'),('Na equação y = b0 + b1x, b0 é o intercepto.','Na equação y = b0 + b1x, b0 é sempre a inclinação.'),('Na equação y = b0 + b1x, b1 é a inclinação.','Na equação y = b0 + b1x, b1 é sempre a saída observada.'),('Uma inclinação positiva indica previsão crescente à medida que x cresce.','Uma inclinação positiva implica previsão decrescente à medida que x cresce.'),('Uma inclinação zero produz uma reta horizontal.','Uma inclinação zero produz necessariamente uma reta vertical.'),('O resíduo é o valor observado menos o previsto.','O resíduo é sempre igual ao valor de x.'),('Mínimos quadrados minimizam a soma dos quadrados dos resíduos.','Mínimos quadrados maximizam obrigatoriamente a soma dos quadrados dos resíduos.'),('Uma correlação observada não prova causalidade por si só.','Uma correlação observada prova causalidade em qualquer situação.')],
'Regressão múltipla':[
('A regressão múltipla usa duas ou mais variáveis preditoras.','A regressão múltipla usa obrigatoriamente apenas um preditor.'),('Um coeficiente pode ser interpretado mantendo os demais preditores fixos.','Um coeficiente sempre mede uma mudança em todas as variáveis ao mesmo tempo.'),('Homocedasticidade se refere à variância constante dos erros.','Homocedasticidade significa que todos os preditores têm nomes iguais.'),('Multicolinearidade forte pode tornar coeficientes instáveis.','Multicolinearidade forte garante coeficientes sempre perfeitamente estáveis.'),('Unidades e escalas importam na interpretação de coeficientes.','As unidades das variáveis nunca afetam a interpretação dos coeficientes.'),('Uma regressão múltipla pode prever uma saída numérica.','Uma regressão múltipla só pode produzir respostas de texto.'),('O intercepto é a previsão quando os preditores são zero.','O intercepto é sempre igual ao número de observações.'),('Independência dos erros é um pressuposto frequentemente considerado.','Independência dos erros significa que erros devem ser idênticos em todos os registros.')],
'Regressão logística e métricas':[
('A sigmoide transforma um número real em valor entre 0 e 1.','A sigmoide só pode produzir valores maiores que 2.'),('A regressão logística binária pode estimar probabilidade de fraude.','A regressão logística binária não pode ser usada para classificação.'),('Falso positivo é uma transação normal sinalizada como fraude.','Falso positivo é uma fraude que passou sem alerta.'),('Falso negativo é uma fraude classificada como normal.','Falso negativo é uma compra normal sinalizada como fraude.'),('Precisão compara verdadeiros positivos com todos os alertas positivos.','Precisão compara apenas verdadeiros negativos com todas as fraudes.'),('Recall mede a proporção de positivos reais identificados.','Recall mede somente o número total de compras normais.'),('Acurácia pode ser enganosa quando as classes são desbalanceadas.','Acurácia alta garante que nenhuma fraude foi perdida.'),('A curva ROC avalia taxas de acerto e falso positivo em vários limiares.','Uma única matriz de confusão determina obrigatoriamente a AUC-ROC.')],
'Chatbots e Typebot':[
('Um chatbot baseado em regras pode usar botões e fluxos definidos.','Todo chatbot baseado em regras aprende sozinho após cada conversa.'),('PLN pode ajudar na interpretação da linguagem natural.','PLN significa que o chatbot só pode responder números.'),('Um chatbot híbrido pode encaminhar casos complexos a um atendente.','Um chatbot híbrido é proibido de encaminhar a um atendente.'),('Typebot permite construir fluxos visuais de conversa.','Typebot serve apenas para calcular distâncias euclidianas.'),('Um chatbot de voz pode receber entradas faladas.','Um chatbot de voz não pode receber som como entrada.'),('Ao escolher um chatbot, integrações e privacidade são fatores relevantes.','Integrações e privacidade são sempre irrelevantes ao escolher um chatbot.'),('Um fluxo pode coletar dados e oferecer retorno ao menu.','Um fluxo não pode coletar dados nem retornar ao menu.'),('Nem todo chatbot usa IA generativa.','Todo chatbot necessariamente utiliza IA generativa.')],
'KNN':[
('KNN usa proximidade com exemplos conhecidos para prever.','KNN ignora completamente os exemplos conhecidos.'),('No KNN, k é o número de vizinhos considerados.','No KNN, k é sempre a quantidade de colunas do arquivo.'),('KNN pode ser usado para classificação e regressão.','KNN só pode ser usado para importar arquivos CSV.'),('Na classificação KNN, a classe mais frequente entre vizinhos pode ser escolhida.','Na classificação KNN, a classe menos frequente é sempre escolhida.'),('Na regressão KNN, é possível usar a média dos valores dos vizinhos.','Na regressão KNN, a média dos vizinhos nunca pode ser usada.'),('Distâncias euclidiana e Manhattan podem produzir valores diferentes.','As distâncias euclidiana e Manhattan são sempre idênticas.'),('Diferenças de escala podem distorcer distâncias do KNN.','A escala dos atributos nunca altera as distâncias do KNN.'),('Valores muito pequenos de k podem aumentar a sensibilidade a ruído.','Valores muito pequenos de k eliminam completamente o efeito de ruído.')]
}
from explicacoes import reasons
bank=[]
def add(topic,level,prompt,opts,answer,explanation,code='',group=''):
 assert len(opts)==4 and 0<=answer<4 and len(set(opts))==4
 bank.append(dict(id=f'q{len(bank)+1:03}',topic=topic,difficulty=level,prompt=prompt,options=opts,answer=answer,explanation=explanation,code=code,group=group))
# Questões conceituais independentes, cada uma com alternativas verificáveis.
for topic,items in facts.items():
 for i,(true,false) in enumerate(items):
  others=[x for j,x in enumerate(items) if j!=i]; R.shuffle(others)
  for target in ('correta','incorreta'):
   opts=([true]+[x[1] for x in others[:3]]) if target=='correta' else ([false]+[x[0] for x in others[:3]])
   keyed=list(enumerate(opts));R.shuffle(keyed); idx=next(k for k,(orig,_) in enumerate(keyed) if orig==0)
   add(topic,'facil' if i<4 else 'desafiadora',f'Assinale a alternativa {target} sobre {topic}.',[v for _,v in keyed],idx,('A afirmação correta é: '+true if target=='correta' else 'A afirmação está incorreta. O correto é: '+true)+' '+reasons[topic][i],group=f'fact-{topic}-{i}')
original=json.loads((out/'scripts/questoes_simulado.json').read_text(encoding='utf-8'))
for i,(q,opts,a,explain) in enumerate(original,1):
 topic=(labels[0] if i<=3 else labels[1] if i<=7 else labels[2] if i<=12 else labels[3] if i<=18 else labels[4] if i<=20 else labels[5] if i<=23 else labels[6] if i<=32 else labels[7] if i<=35 else labels[8])
 codes={4:('Analise o código. Qual é a saída?','import numpy as np\na = np.array([2, 4, 6])\nprint(a[1] * 2)'),5:('Qual é o resultado da fatia a[1:3]?','import numpy as np\na = np.array([1, 2, 3, 4])'),9:('Quantas linhas o filtro retorna?','import pandas as pd\ndf = pd.DataFrame({"idade": [17, 20, 25]})\nresultado = df[df["idade"] >= 20]')}
 prompt,code=codes.get(i,(q,''))
 if not code:
  import re
  prompt=re.sub(r'(?<!\w)(I{1,3}\.)',r'\n\1',prompt).strip()
 add(topic,'desafiadora' if i in [2,6,10,12,18,22,23,26,27,30,31,32,34,38,39,40] else 'facil',prompt,opts.split('|'),ord(a)-65,explain,code,group=f'original-{i}')
def numeric(topic,prompt,value,wrong,explanation,group,code=''):
 opts=[str(value)]+[str(x) for x in wrong]
 if len(set(opts))<4: return
 pairs=list(enumerate(opts));R.shuffle(pairs);idx=next(i for i,(o,_) in enumerate(pairs) if o==0)
 add(topic,'desafiadora',prompt,[v for _,v in pairs],idx,explanation,code,group)
for i in range(30):
 b=10+i; m=2+i%5;x=3+i%7;y=b+m*x
 numeric(labels[4],f'Um modelo estima y = {b} + {m}x. Qual é a previsão para x = {x}?',y,[y+1,y-m,y+b],f'Substituindo x: {b} + {m} × {x} = {y}.',f'linear-{i}')
 a=20+i;u=2+i%4;v=1+i%3;h=2+i%5;f=1+i%4;y=a+u*h-v*f
 numeric(labels[5],f'Uma escola estima nota = {a} + {u}×horas - {v}×faltas. Qual é a previsão para {h} horas e {f} faltas?',y,[y+v,y+u,y+u+v],f'Substituindo: {a} + {u}×{h} - {v}×{f} = {y}.',f'multiple-{i}')
 p=2+i%7;q=3+i//7
 numeric(labels[8],f'Qual é a distância de Manhattan entre (0, 0) e ({p}, {q})?',p+q,[p+q+1,p+q+2,p+q+3],f'Manhattan soma as diferenças absolutas: |{p}| + |{q}| = {p+q}.',f'distance-{i}')
 percent=(i%9+1)*10; scale=i//9+1; vp=percent*scale; fn=(100-percent)*scale
 wrong=[f'{v}%' for v in range(10,101,10) if v!=percent][:3]
 numeric(labels[6],f'Um detector encontrou {vp} fraudes e deixou passar {fn}. Qual é o recall?', f'{percent}%', wrong,f'Recall = VP/(VP+FN) = {vp}/({vp}+{fn}) = {percent}%.',f'recall-{i}')
 val=2+i;inc=1+i%4; y=val+inc
 numeric(labels[1],'Qual número é exibido pelo código abaixo?',y,[y+1,y+2,y+3],f'O índice 1 contém {val}; somando {inc}, o resultado é {y}.',f'numpy-{i}',f'import numpy as np\na = np.array([{val-1}, {val}, {val+1}])\nprint(a[1] + {inc})')
# A seleção embaralha alternativas e garante distribuição por conteúdo.
assert len(bank)>=300
(out/'questions.js').write_text('window.QUESTION_BANK = '+json.dumps(bank,ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf-8')
from collections import Counter
print('Banco:',len(bank),'questões',dict(Counter(q['topic'] for q in bank)))
