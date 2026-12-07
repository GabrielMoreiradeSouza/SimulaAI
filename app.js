'use strict';
(() => {
  const bank = window.QUESTION_BANK;
  const topics = ['Classes abstratas','NumPy','Pandas','Machine Learning','Regressão linear','Regressão múltipla','Regressão logística e métricas','Chatbots e Typebot','KNN'];
  const home = document.querySelector('#home'), quiz = document.querySelector('#quiz');
  const escape = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const shuffled = arr => {const a=[...arr]; for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1)); [a[i],a[j]]=[a[j],a[i]];}return a;};
  const effectiveGroup = q => /^(recall|distance|linear|multiple|numpy)-\d+$/.test(q.group) ? q.group.replace(/-\d+$/, '-template') : q.group;
  let session=null;
  document.querySelector('#bank-count').textContent = bank.length;
  document.querySelector('#topic-list').innerHTML = topics.map(t=>`<span class="topic-chip">${escape(t)}</span>`).join('');
  function selectQuestions(count) {
    const pools=Object.fromEntries(topics.map(t=>[t,shuffled(bank.filter(q=>q.topic===t))]));
    const selected=[],used=new Set(); let round=0;
    while(selected.length<count){
      for(const topic of shuffled(topics)){
        if(selected.length>=count)break;
        const pool=pools[topic];
        const preferred=(selected.length%2===0?'facil':'desafiadora');
        let index=pool.findIndex(q=>q.difficulty===preferred&&!used.has(effectiveGroup(q)));
        if(index<0)index=pool.findIndex(q=>!used.has(effectiveGroup(q)));
        if(index<0)throw new Error('Não há questões suficientes para este conteúdo.');
        const [q]=pool.splice(index,1);used.add(effectiveGroup(q));
        const options=shuffled(q.options.map((text,index)=>({text,correct:index===q.answer})));
        selected.push({...q, options, selection:null});
      }
      round++;
    }
    return shuffled(selected);
  }
  function start(count){
    if(!Number.isInteger(count)||count<10||count>40)return;
    session={questions:selectQuestions(count),finished:false};home.hidden=true;quiz.hidden=false;render();window.scrollTo(0,0);
  }
  function card(q,i){
    const correct=q.selection!==null&&q.options[q.selection].correct;
    const outcome=session.finished?(correct?'is-correct':'is-wrong'):'';
    const correctLetter='ABCD'[q.options.findIndex(o=>o.correct)];
    return `<article class="question-card ${outcome}" id="questao-${i+1}"><div class="question-top"><span class="question-number">QUESTÃO ${String(i+1).padStart(2,'0')}</span><span class="question-topic">${escape(q.topic)}</span><span class="question-difficulty">${q.difficulty==='facil'?'Essencial':'Desafiadora'}</span></div><h2>${escape(q.prompt)}</h2>${q.code?`<pre class="question-code"><code>${escape(q.code)}</code></pre>`:''}<div class="options" role="radiogroup" aria-label="Alternativas da questão ${i+1}">${q.options.map((o,j)=>{
      let state='';if(session.finished){if(o.correct)state='correct';else if(q.selection===j)state='wrong';}
      return `<label class="option ${state}"><input type="radio" name="q-${i}" value="${j}" ${q.selection===j?'checked':''} ${session.finished?'disabled':''}><span class="option-letter">${'ABCD'[j]}</span><span class="option-text">${escape(o.text)}</span></label>`;
    }).join('')}</div>${session.finished?`<div class="feedback ${correct?'':'wrong'}"><strong>${correct?'Você acertou':q.selection===null?'Não respondida':'Você errou'} · Resposta ${correctLetter}</strong><p>${escape(q.explanation)}</p></div>`:''}</article>`;
  }
  function render(){
    const answered=session.questions.filter(q=>q.selection!==null).length, total=session.questions.length;
    const correct=session.questions.filter(q=>q.selection!==null&&q.options[q.selection].correct).length;
    const result=session.finished?`<div class="result-banner" role="status"><div class="result-score">${correct}<small> / ${total}</small></div><div><h2>${correct===total?'Todas as questões estão corretas.':'Confira o resultado do seu simulado.'}</h2><p>Você acertou ${correct} de ${total} questões (${Math.round(correct/total*100)}%). Confira os comentários abaixo para revisar as respostas.</p></div></div>`:'';
    quiz.innerHTML=`<div class="quiz-head"><button class="back-link" id="back-home">‹ &nbsp; Voltar ao início</button><div class="quiz-heading"><div><div class="eyebrow"><span></span> ${session.finished?'SIMULADO CONCLUÍDO':'HORA DE PRATICAR'}</div><h1>${session.finished?'Sua correção':'Seu simulado'}</h1><p>${session.finished?'Revise cada resposta e entenda o raciocínio.':'Selecione uma alternativa para cada questão.'}</p></div><span class="quiz-pill">${total} QUESTÕES · 9 CONTEÚDOS</span></div>${result}<div class="progress-panel"><div class="progress-label"><span>${session.finished?'Correção disponível':'Seu progresso'}</span><strong>${answered} de ${total} respondidas</strong></div><div class="progress-bar"><span style="width:${answered/total*100}%"></span></div></div></div><div class="quiz-layout"><div class="question-list">${session.questions.map(card).join('')}</div><aside class="quiz-nav"><h3>Navegação</h3><p>${session.finished?'Selecione uma questão para revisar.':'Acompanhe suas respostas.'}</p><div class="nav-grid">${session.questions.map((q,i)=>{let c=q.selection!==null?'answered':'';if(session.finished)c=q.selection!==null&&q.options[q.selection].correct?'correct':'wrong';return `<a href="#questao-${i+1}" class="${c}" aria-label="Ir para questão ${i+1}">${i+1}</a>`}).join('')}</div></aside></div><div class="quiz-actions">${session.finished?`<p>Volte ao início para gerar outro simulado.</p><button class="primary" id="finish-home">Voltar ao início</button>`:`<p>${answered===total?'Tudo pronto para conferir suas respostas.':`Você respondeu ${answered} de ${total} questões.`}</p><button class="primary" id="finish">Concluir e ver correção</button>`}</div>`;
    quiz.querySelectorAll('input[type=radio]').forEach(input=>input.addEventListener('change',e=>{
      const i=Number(e.target.name.slice(2));session.questions[i].selection=Number(e.target.value);
      const y=window.scrollY;render();window.scrollTo(0,y);
    }));
    quiz.querySelector('#back-home').addEventListener('click',()=>{if(session.finished||confirm('Voltar ao início? Seu progresso neste simulado será perdido.'))goHome();});
    if(session.finished)quiz.querySelector('#finish-home').addEventListener('click',goHome);
    else quiz.querySelector('#finish').addEventListener('click',()=>{
      const missing=total-session.questions.filter(q=>q.selection!==null).length;
      if(missing&&!confirm(`Você deixou ${missing} questão(ões) sem resposta. Elas serão consideradas não respondidas. Deseja concluir?`))return;
      session.finished=true;render();window.scrollTo(0,0);
    });
  }
  function goHome(){session=null;quiz.hidden=true;home.hidden=false;window.scrollTo(0,0);}
  document.querySelectorAll('[data-count]').forEach(b=>b.addEventListener('click',()=>start(Number(b.dataset.count))));
  const input=document.querySelector('#custom-count'),error=document.querySelector('#custom-error');
  document.querySelector('#minus').onclick=()=>{input.value=Math.max(10,(Number(input.value)||10)-1);error.hidden=true;};
  document.querySelector('#plus').onclick=()=>{input.value=Math.min(40,(Number(input.value)||10)+1);error.hidden=true;};
  document.querySelector('#custom-start').onclick=()=>{const n=Number(input.value);if(!input.value.trim()||!Number.isInteger(n)||n<10||n>40){error.hidden=false;input.focus();return;}error.hidden=true;start(n);};
  document.querySelector('#brand').onclick=e=>{e.preventDefault();if(!session||session.finished||confirm('Voltar ao início? Seu progresso neste simulado será perdido.'))goHome();};
})();
