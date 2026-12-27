const { chromium } = require('playwright'); const assert = require('node:assert/strict');
const fs=require('node:fs');
const base=process.argv[2].replace(/\/$/,''); const out=process.argv[3];
(async()=>{let browser=await chromium.launch({headless:true,args:['--no-proxy-server']}); const pages=['','mods','settings','launcher','download','versions','github'];
try{
 for(const width of [1440,390]){
  const page=await browser.newPage({viewport:{width,height:900}});
  const errors=[];page.on('pageerror',e=>errors.push(String(e)));
  for(const slug of pages){
   let res=await page.goto(base+'/'+(slug?slug+'/':''),{waitUntil:'networkidle'});
   assert.equal(res.status(),200,slug);
   assert.equal(await page.locator('h1').count(),1,slug);
   assert.equal(await page.locator('nav a[aria-current="page"]').count(),1,slug);
   const dims=await page.evaluate(()=>[document.documentElement.scrollWidth,innerWidth]);assert.ok(dims[0]<=dims[1]+1,[slug,width,dims]);
   assert.ok(await page.locator('footer').innerText().then(t=>t.includes('Unofficial guide site')));
   if(slug===''||slug==='download')await page.screenshot({path:out+'/'+(slug||'home')+'-'+width+'.png',fullPage:true});
  }
  await page.goto(base+'/download/');
  const network=[];page.on('request',r=>network.push(r.url()));
  const known='ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad';
  await page.locator('#hash-file').setInputFiles({name:'abc.txt',mimeType:'text/plain',buffer:Buffer.from('abc')});
  await page.locator('#expected-hash').fill(known);
  await page.locator('#hash-run').click();
  await page.waitForFunction(()=>document.querySelector('#hash-output').textContent.includes('Matches the supplied reference.'));
  assert.match(await page.locator('#hash-output').innerText(),new RegExp(known));
  await page.locator('#expected-hash').fill('0'.repeat(64));await page.locator('#hash-run').click();
  await page.waitForFunction(()=>document.querySelector('#hash-output').textContent.includes('Does not match'));
  await page.locator('#expected-hash').fill('invalid');await page.locator('#hash-run').click();
  assert.match(await page.locator('#hash-output').innerText(),/exactly 64/);
  await page.locator('#hash-clear').click();assert.match(await page.locator('#hash-output').innerText(),/Waiting/);
  assert.deepEqual(network,[]);assert.deepEqual(errors,[]);
  console.log('PASS',width,7,'pages, navigation, no overflow, hash equality/mismatch/invalid/clear, zero network sends, zero JS errors');
  await page.close();
 }
}finally{await browser.close()}})().catch(e=>{console.error(e);process.exit(1)});
