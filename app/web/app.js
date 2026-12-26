const form = document.querySelector('#analyzer-form');
const result = document.querySelector('#result');
const error = document.querySelector('#error');
const submit = document.querySelector('#submit');
const mcpModal = document.querySelector('#mcp-modal');
const mcpConfig = document.querySelector('#mcp-config');

document.querySelector('#mcp-button').addEventListener('click', async () => {
  mcpModal.classList.remove('hidden');
  mcpModal.setAttribute('aria-hidden', 'false');
  document.querySelector('#mcp-close').focus();
  try {
    const response = await fetch('/api/v1/mcp-config');
    if (!response.ok) throw new Error();
    mcpConfig.textContent = JSON.stringify(await response.json(), null, 2);
  } catch { mcpConfig.textContent = 'Não foi possível carregar a configuração.'; }
});
document.addEventListener('keydown', (event) => {
  if (event.key === 'Escape' && !mcpModal.classList.contains('hidden')) closeMcpModal();
});
document.querySelector('#mcp-close').addEventListener('click', closeMcpModal);
document.querySelector('#mcp-copy').addEventListener('click', async () => {
  await navigator.clipboard.writeText(mcpConfig.textContent.trim());
  document.querySelector('#mcp-feedback').textContent = 'Configuração copiada.';
});

function closeMcpModal() {
  mcpModal.classList.add('hidden');
  mcpModal.setAttribute('aria-hidden', 'true');
  document.querySelector('#mcp-button').focus();
}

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

// Os textos vêm da vaga, do perfil e da IA: sem escapar, um HTML colado seria executado na página.
function escapeHtml(value) {
  const map = { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' };
  return String(value).replace(/[&<>"']/g, (char) => map[char]);
}
function list(items, className) { return items.length ? `<ul class="${className}">${items.map(item => `<li>${escapeHtml(item)}</li>`).join('')}</ul>` : '<p>Nenhum item encontrado.</p>'; }
function render(data) {
  result.className = 'card result-card';
  if (data.score === null) {
    result.innerHTML = `<h2>Não deu para calcular</h2>${list(data.recommendations, '')}`;
    return;
  }
  const ai = data.ai_analysis ? `<div class="ai-box"><strong>✦ Análise da IA local</strong><p>${escapeHtml(data.ai_analysis)}</p></div>` : '';
  const sources = data.sources.length ? `<div class="sources"><strong>Trechos do seu perfil usados na análise</strong>${data.sources.map(source => `<p>[${source.number}] ${escapeHtml(source.text)}</p>`).join('')}</div>` : '';
  result.innerHTML = `<div class="score"><div class="score-number">${data.score}%</div><div><h2>Compatibilidade estimada</h2><small>Fonte: ${escapeHtml(data.analysis_source)}.</small></div></div>${ai}<div class="columns"><div><h3 class="match">Você já tem</h3>${list(data.matched_skills, 'match')}</div><div><h3 class="missing">Falta desenvolver</h3>${list(data.missing_skills, 'missing')}</div></div><div class="recommendations"><h3>Próximos passos</h3>${list(data.recommendations, '')}</div>${sources}`;
}
