let chatBox = document.getElementById('chatBox');
function toggleSidebar(){ document.querySelector('.sidebar').classList.toggle('open'); }
function newChat(){
  fetch('/api/clear', {method:'POST'}).then(()=>{
    document.getElementById('chatBox').innerHTML = '<div class="welcome"><div class="welcome-icon">🤖</div><h1>New Chat Started</h1><p>Ask me anything. I teach step-by-step and stay with you until you understand.</p></div>';
  });
}
function quickAsk(text){
  const inp = document.getElementById('chatInput');
  if(inp) inp.value = text;
  const form = document.getElementById('chatForm');
  if(form) form.dispatchEvent(new Event('submit'));
}
function askTrack(title){ quickAsk('Teach me ' + title); if(window.innerWidth<900) toggleSidebar(); }
function formatMarkdown(text){
  let esc=text.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
  esc=esc.replace(/```(\w*)\n([\s\S]*?)```/g,'<pre><code>$2</code></pre>');
  esc=esc.replace(/```([\s\S]*?)```/g,'<pre><code>$1</code></pre>');
  esc=esc.replace(/^### (.*)$/gm,'<h3>$1</h3>'); esc=esc.replace(/^## (.*)$/gm,'<h2>$1</h2>');
  esc=esc.replace(/\*\*(.*?)\*\*/g,'<b>$1</b>'); esc=esc.replace(/`([^`]+)`/g,'<code>$1</code>');
  esc=esc.replace(/^- (.*)$/gm,'<li>$1</li>'); esc=esc.replace(/\n/g,'<br>'); return esc;
}
function addMessage(role, html, isHTML=false){
  let welcome=document.querySelector('.welcome'); if(welcome) welcome.remove();
  let div=document.createElement('div'); div.className='msg '+role;
  let content=isHTML?html:formatMarkdown(html);
  div.innerHTML='<div class="avatar'+(role==='user'?'':' ai')+'">'+(role==='user'?'U':'🤖')+'</div><div class="msg-bubble">'+content+'</div>';
  chatBox.appendChild(div); chatBox.scrollTop=chatBox.scrollHeight; return div;
}
function addMessageStreaming(fullText){
  let welcome=document.querySelector('.welcome'); if(welcome) welcome.remove();
  let div=document.createElement('div'); div.className='msg ai';
  div.innerHTML='<div class="avatar ai">🤖</div><div class="msg-bubble"></div>';
  chatBox.appendChild(div);
  const bubble = div.querySelector('.msg-bubble');
  const words = fullText.split(' ');
  let i=0;
  const timer = setInterval(()=>{
    i+=3;
    bubble.innerHTML = formatMarkdown(words.slice(0,i).join(' ') + (i<words.length ? ' ▍' : ''));
    chatBox.scrollTop=chatBox.scrollHeight;
    if(i>=words.length){ clearInterval(timer); addCopyButtons(); }
  }, 30);
  return div;
}
function addCopyButtons(){
  document.querySelectorAll('.msg-bubble pre').forEach(pre=>{
    if(pre.querySelector('.copy-btn')) return;
    const btn=document.createElement('button');
    btn.className='copy-btn'; btn.textContent='📋 Copy';
    btn.style.cssText='position:absolute; top:6px; right:6px; background:#ff6a00; color:#fff; border:none; padding:5px 10px; border-radius:6px; cursor:pointer; font-size:11px; font-weight:700;';
    pre.style.position='relative';
    btn.onclick=()=>{ navigator.clipboard.writeText(pre.textContent.replace('📋 Copy','')); btn.textContent='✅ Copied!'; setTimeout(()=>btn.textContent='📋 Copy',1500); };
    pre.appendChild(btn);
  });
}
function addSuggestions(suggestions){
  if(!suggestions || !suggestions.length) return;
  let row=document.createElement('div'); row.className='sugg-row';
  row.innerHTML='<span style="font-size:12px; color:#888; width:100%;">💡 Continue learning:</span>';
  suggestions.forEach(s=>{
    let b=document.createElement('button'); b.className='sugg-btn'; b.textContent=s; b.onclick=()=>quickAsk(s); row.appendChild(b);
  });
  chatBox.appendChild(row); chatBox.scrollTop=chatBox.scrollHeight;
}
function sendMessage(e){
  if(e) e.preventDefault();
  let input=document.getElementById('chatInput'); let text=input.value.trim(); if(!text) return;
  addMessage('user', text); input.value='';
  let typingDiv=addMessage('ai','VAST AI is thinking...',true); typingDiv.querySelector('.msg-bubble').classList.add('typing');
  fetch('/api/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({message:text})})
  .then(r=>r.json()).then(data=>{
    typingDiv.remove();
    addMessageStreaming(data.reply);
    setTimeout(()=>{ addSuggestions(data.suggestions); }, 800);
    let pill = document.getElementById('progressPill');
    if(pill && data.topic){ pill.textContent = '📍 Topic: ' + data.topic + ' | Say Continue'; }
  })
  .catch(err=>{ typingDiv.remove(); addMessage('ai','Connection error. Check docker ps'); });
}
document.addEventListener('DOMContentLoaded',()=>{ let inp=document.getElementById('chatInput'); if(inp) inp.focus(); });