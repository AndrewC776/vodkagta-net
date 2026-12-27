(() => {
  'use strict';
  const file=document.getElementById('hash-file'), expected=document.getElementById('expected-hash'), run=document.getElementById('hash-run'),clear=document.getElementById('hash-clear'),out=document.getElementById('hash-output');
  if(!file||!expected||!run||!clear||!out)return;
  let generation=0;
  const invalidated=()=>{generation++; run.disabled=false;out.textContent='Waiting for a local file.'};
  file.addEventListener('change',invalidated);expected.addEventListener('input',invalidated);
  clear.addEventListener('click',()=>{file.value='';expected.value='';invalidated()});
  run.addEventListener('click',async()=>{
    const serial=++generation,item=file.files[0],reference=expected.value.trim().toLowerCase();
    if(!item){out.textContent='Choose a local file first.';return;}
    if(item.size>64*1024*1024){out.textContent='This browser utility accepts files up to 64 MiB. No data has been sent.';return;}
    if(reference&&!/^[a-f0-9]{64}$/.test(reference)){out.textContent='Reference must be exactly 64 hexadecimal characters.';return;}
    if(!window.crypto?.subtle){out.textContent='Web Crypto requires a secure context such as HTTPS or localhost.';return;}
    run.disabled=true;out.textContent='Calculating locally…';
    try{
      const bytes=await item.arrayBuffer();
      const digest=await crypto.subtle.digest('SHA-256',bytes);
      if(serial!==generation)return;
      const value=Array.from(new Uint8Array(digest),x=>x.toString(16).padStart(2,'0')).join('');
      out.textContent=value+'\n'+(reference?(value===reference?'Matches the supplied reference.':'Does not match the supplied reference.'):'No reference supplied.')+'\nA digest is not proof of safety or authorization.';
    }catch(_){if(serial===generation)out.textContent='Could not read this file locally.';}
    finally{if(serial===generation)run.disabled=false;}
  });
})();
