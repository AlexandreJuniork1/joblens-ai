const form = document.querySelector('#analyzer-form');
const result = document.querySelector('#result');
const error = document.querySelector('#error');
const submit = document.querySelector('#submit');

form.addEventListener('submit', async (event) => {
  event.preventDefault();
  error.textContent = '';
  submit.disabled = true;
  submit.firstChild.textContent = 'Analisando... ';
  try {
    const response = await fetch('/api/v1/analyze', { method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({ job_description: document.querySelector('#job').value, candidate_profile: document.querySelector('#profile').value }) });
    if (!response.ok) throw new Error('Não foi possível analisar os textos.');
    render(await response.json());
  } catch (err) { error.textContent = err.message; }
  finally { submit.disabled = false; submit.firstChild.textContent = 'Analisar compatibilidade '; }
});

function list(items, className) { return items.length ? `<ul class="${className}">${items.map(item => `<li>${item}</li>`).join('')}</ul>` : '<p>Nenhum item encontrado.</p>'; }
function render(data) {
  result.className = 'card result-card';
  const ai = data.ai_analysis ? `<div class="ai-box"><strong>✦ Análise da IA local</strong><p>${data.ai_analysis}</p></div>` : '';
  const sources = data.sources?.length ? `<div class="sources"><strong>Projetos usados como contexto</strong><p>${data.sources.join(' · ')}</p></div>` : '';
  result.innerHTML = `<div class="score"><div class="score-number">${data.score}%</div><div><h2>Compatibilidade estimada</h2><small>Fonte: ${data.analysis_source}.</small></div></div>${ai}${sources}<div class="columns"><div><h3 class="match">Você já tem</h3>${list(data.matched_skills, 'match')}</div><div><h3 class="missing">Falta desenvolver</h3>${list(data.missing_skills, 'missing')}</div></div><div class="recommendations"><h3>Próximos passos</h3>${list(data.recommendations, '')}</div>`;
}
