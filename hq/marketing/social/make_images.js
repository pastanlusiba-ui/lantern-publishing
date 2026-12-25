// Builds the post pictures from approved book pages. node make_images.js <epub-root> <font-dir>
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const [root,fonts]=process.argv.slice(2),here=__dirname,brand=path.join(here,'../../brand');
const uri=(f,t)=>`data:${t};base64,`+fs.readFileSync(f).toString('base64');
const logo=uri(path.join(brand,'acacia-lantern-publishing-horizontal.svg'),'image/svg+xml'),mark=uri(path.join(brand,'acacia-lantern-mark.svg'),'image/svg+xml');
const page=a=>{const[b,p]=a.split('/');return uri(`${root}/${b}/OEBPS/img/${p}.jpg`,'image/jpeg')};
const face=`@font-face{font-family:A;font-weight:700;src:url(${uri(fonts+'/700-normal.woff2','font/woff2')})}*{margin:0;box-sizing:border-box}body{background:#FBF6EC;color:#2F2A25;font-family:A;font-weight:700;overflow:hidden}`;
function html(p,W,H){
 const pin=H/W>1.4, books=p.layout!='page';
 const artH=books?Math.round(H*.7):W, fs=pin?72:52;
 const pos=p.layout=='trio'?[[.31,.05,.38],[.09,.52,.38],[.53,.52,.38]]:[[.07,.06,.5],[.43,.38,.5]];
 const art=books?p.art.map((a,i)=>{const s=pos[i][2]*W;return `<img src="${page(a)}" style="position:absolute;left:${pos[i][0]*W}px;top:${pos[i][1]*artH}px;width:${s}px;border-radius:6px;box-shadow:0 10px 30px #2f2a2540">`}).join(''):`<img src="${page(p.art[0])}" style="width:${W}px;height:${W}px;display:block">`;
 return `<style>${face}.h{font-size:${fs}px;line-height:1.12;text-align:center;text-wrap:balance}.f{position:absolute;left:0;right:0;top:${artH}px;bottom:0;padding:${pin?40:22}px 60px;display:flex;flex-direction:column;align-items:center;justify-content:space-evenly}</style><div style="position:relative;height:${artH}px">${art}</div><div class=f><div class=h>${p.headline}</div><img src="${logo}" style="width:${pin?460:400}px"></div>`}
(async()=>{const b=await chromium.launch(),out=path.join(here,'images');
 const shot=async(h,W,H,f,type='jpeg')=>{const g=await b.newPage({viewport:{width:W,height:H}});await g.setContent(h);await g.evaluate(()=>document.fonts.ready);await g.screenshot({path:path.join(out,f),type,...(type=='jpeg'?{quality:90}:{})});await g.close()};
 for(const p of JSON.parse(fs.readFileSync(path.join(here,'posts.json'))).posts){const n=String(p.n).padStart(2,'0');await shot(html(p,1080,1350),1080,1350,`post-${n}-feed.jpg`);await shot(html(p,1000,1500),1000,1500,`post-${n}-pin.jpg`);await shot(`<style>${face}.t{position:absolute;top:200px;left:0}</style><div class=t style="width:1080px;height:1350px">${html(p,1080,1350)}</div>`,1080,1920,`post-${n}-tiktok.jpg`)}
 await shot(`<style>${face}</style><div style="height:100vh;display:grid;place-items:center"><img src="${mark}" style="height:620px"></div>`,1080,1080,'profile-picture.png','png');
 await shot(`<style>${face}</style><div style="height:100vh;display:grid;place-items:center"><img src="${logo}" style="width:820px"></div>`,1640,624,'facebook-cover.png','png');
 await b.close()})();
