const pt = document.documentElement.lang.startsWith('pt')
const field = document.querySelector('#query')
const output = document.querySelector('output')
const buttons = [...document.querySelectorAll('.grid button')]
function norm(s) { return s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().trim() }
function filter() {
  let count = 0
  for (const b of buttons) {
    b.hidden = !norm(b.innerText || b.textContent).includes(norm(field.value))
    if (!b.hidden) count++
  }
  output.textContent = count ? count + (pt ? ' · Clique para copiar' : ' · Click to copy') : (pt ? 'Nenhum resultado. Tente outro termo.' : 'No matches. Try another term.')
}
field.addEventListener('input',filter)
buttons.forEach(b => b.addEventListener('click',async ()=>{
  const command = b.title.split(' ').pop()
  try { await navigator.clipboard.writeText(command); output.textContent = (pt ? 'Copiado ' : 'Copied ') + command }
  catch { output.textContent = (pt ? 'Copie manualmente ' : 'Copy manually ') + command }
  b.querySelector('strong').textContent=output.textContent
  setTimeout(()=>b.querySelector('strong').textContent=command,1600)
}))
filter()
