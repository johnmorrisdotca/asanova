// Lays out words in the font and writes them as SVG, PNG or PDF, from the outlines in builder-data.js.
// A plain script, so that builder.html works from a folder.

// Positions are in font units, the same way a browser sets this font: joined voicing marks,
// pairs, marks on capitals, and spacing after every letter but the last.
function lay(line, weight, letter, word, kern){
  const font = ASANOVA.weights[weight], items = [], missing = [];
  for(const c of line){
    const found = ASANOVA.cmap[c.codePointAt(0)] !== undefined ? [c] : [...c.normalize("NFD")];
    while(found.length > 1){
      const two = (found[0]+found[1]).normalize("NFC");
      if(two.length !== 1 || ASANOVA.cmap[two.codePointAt(0)] === undefined) break;
      found.splice(0,2,two);
    }
    if(found.every(p=>ASANOVA.cmap[p.codePointAt(0)] !== undefined)){
      for(const p of found) items.push({g:ASANOVA.cmap[p.codePointAt(0)], mark:/\p{Mn}/u.test(p), accent:/[\u0300-\u036f]/.test(p), space:p===" "||p==="\u00a0"});
    } else if(/\s/.test(c)) items.push({g:ASANOVA.cmap[32], space:true});
    else missing.push(c);
  }
  for(let i=0;i+1<items.length;i++){
    const joined = font.joins[items[i].g+" "+items[i+1].g];
    if(joined !== undefined) items.splice(i,2,{g:joined});
  }
  while(items.length && items[items.length-1].space) items.pop();
  let x = 0, base, baseX = 0, before;
  const glyphs = [];
  items.forEach((item,i)=>{
    if(kern && before !== undefined) x += font.kern[before+" "+item.g] || 0;
    const anchor = item.accent && base !== undefined ? font.anchors[base] : undefined;
    glyphs.push({g:item.g, x:anchor === undefined ? x : baseX+anchor});
    if(!item.mark){ base = item.g; baseX = x; }
    x += font.glyphs[item.g][0];
    if(items[i+1] && !items[i+1].mark) x += letter;
    if(item.space) x += word;
    before = item.g;
  });
  return {glyphs, width:x, missing};
}

function compose(state){
  const {unitsPerEm:em, ascent, descent} = ASANOVA;
  const font = ASANOVA.weights[state.weight];
  const lines = state.text.normalize("NFC").split(/\r\n|\r|\n/).map(line=>lay(line, state.weight, state.letter, state.word, state.kern === "on"));
  const widest = Math.max(0, ...lines.map(l=>l.width));
  const step = state.line*em, pad = .1*em, placed = [];
  let left = 0, right = widest;
  lines.forEach((line,row)=>{
    const shift = (widest-line.width) * {left:0, center:.5, right:1}[state.align];
    for(const {g,x} of line.glyphs){
      const [,xMin,xMax,d] = font.glyphs[g];
      if(!d) continue;
      placed.push({x:shift+x, y:ascent+row*step, d});
      left = Math.min(left, shift+x+xMin);
      right = Math.max(right, shift+x+xMax);
    }
  });
  const scale = state.size/em;
  const width = (right-left+2*pad)*scale;
  const height = (ascent+descent+(lines.length-1)*step+2*pad)*scale;
  for(const p of placed){ p.x = +(p.x-left+pad).toFixed(2); p.y = +(p.y+pad).toFixed(2); }
  return {placed, scale, width:+width.toFixed(2), height:+height.toFixed(2), ink:"#"+state.ink,
    paper:state.paper === "none" ? null : "#"+state.paper, missing:[...new Set(lines.flatMap(l=>l.missing))]};
}

function markup(a, title){
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${a.width}" height="${a.height}" viewBox="0 0 ${a.width} ${a.height}">`
    +(title ? `\n<title>${title.replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;")}</title>` : "")
    +(a.paper ? `\n<rect width="100%" height="100%" fill="${a.paper}"/>` : "")
    +`\n<g fill="${a.ink}" transform="scale(${a.scale})">\n`
    +a.placed.map(p=>`<path transform="translate(${p.x} ${p.y})" d="${p.d}"/>`).join("\n")
    +"\n</g>\n</svg>\n";
}

function picture(a, k){
  const canvas = document.createElement("canvas");
  canvas.width = Math.ceil(a.width*k);
  canvas.height = Math.ceil(a.height*k);
  const context = canvas.getContext("2d");
  if(!context || canvas.width > 16384 || canvas.height > 16384) return Promise.resolve(null);
  if(a.paper){ context.fillStyle = a.paper; context.fillRect(0,0,canvas.width,canvas.height); }
  context.fillStyle = a.ink;
  for(const p of a.placed){
    context.setTransform(k*a.scale, 0, 0, k*a.scale, k*a.scale*p.x, k*a.scale*p.y);
    context.fill(new Path2D(p.d));
  }
  return new Promise(done=>canvas.toBlob(done));
}

const decimals = (...values)=>values.map(v=>+v.toFixed(6)).join(" ");

// PDF has no quadratic curve: each becomes the cubic that draws the same line.
function pdfPath(d){
  const parts = d.match(/[MLHVQCZ]|-?[\d.]+(?:e-?\d+)?/g), out = [];
  let i = 0, command, x = 0, y = 0, startX = 0, startY = 0;
  const next = ()=>Number(parts[i++]);
  while(i < parts.length){
    if(/[A-Z]/.test(parts[i])) command = parts[i++];
    if(command === "Z"){ out.push("h"); x = startX; y = startY; }
    else if(command === "M"){ x = startX = next(); y = startY = next(); out.push(decimals(x,y)+" m"); command = "L"; }
    else if(command === "Q"){
      const cx = next(), cy = next(), endX = next(), endY = next();
      out.push(decimals(x+(cx-x)*2/3, y+(cy-y)*2/3, endX+(cx-endX)*2/3, endY+(cy-endY)*2/3, endX, endY)+" c");
      x = endX; y = endY;
    } else if(command === "C"){
      const points = [next(), next(), next(), next(), next(), next()];
      out.push(decimals(...points)+" c");
      [x, y] = points.slice(4);
    } else {
      if(command !== "V") x = next();
      if(command !== "H") y = next();
      out.push(decimals(x,y)+" l");
    }
  }
  return out.join("\n");
}

// One page the size of the words, at 0.75 point to the CSS pixel.
function pdf(a, title){
  const k = .75, width = a.width*k, height = a.height*k;
  const colour = hex=>decimals(...[1,3,5].map(i=>parseInt(hex.slice(i,i+2),16)/255))+" rg";
  const content = [
    decimals(k, 0, 0, -k, 0, height)+" cm",
    ...(a.paper ? [colour(a.paper), decimals(0, 0, a.width, a.height)+" re f"] : []),
    colour(a.ink),
    ...a.placed.map(p=>`q ${decimals(a.scale, 0, 0, a.scale, a.scale*p.x, a.scale*p.y)} cm\n${pdfPath(p.d)}\nf Q`),
  ].join("\n");
  const unicode = "FEFF"+Array.from({length:title.length}, (_,i)=>title.charCodeAt(i).toString(16).padStart(4,"0")).join("");
  const objects = [
    "<< /Type /Catalog /Pages 2 0 R >>",
    "<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
    `<< /Type /Page /Parent 2 0 R /MediaBox [0 0 ${decimals(width, height)}] /Resources << >> /Contents 4 0 R >>`,
    `<< /Length ${content.length} >>\nstream\n${content}\nendstream`,
    `<< /Title <${unicode}> >>`,
  ];
  let file = "%PDF-1.7\n";
  const offsets = objects.map((object,i)=>{
    const at = file.length;
    file += `${i+1} 0 obj\n${object}\nendobj\n`;
    return String(at).padStart(10,"0")+" 00000 n \n";
  });
  const table = file.length;
  file += `xref\n0 ${objects.length+1}\n0000000000 65535 f \n${offsets.join("")}trailer\n<< /Size ${objects.length+1} /Root 1 0 R /Info 5 0 R >>\nstartxref\n${table}\n%%EOF\n`;
  return new Blob([file], {type:"application/pdf"});
}

function saveName(weight, words){
  const ascii = words.normalize("NFD").replace(/\p{M}/gu,"").toLowerCase().replace(/[^a-z0-9]+/g,"-").slice(0,60).replace(/^-|-$/g,"");
  return "asanova-"+(String(weight) === "700" ? "bold" : "regular")+"-"+(ascii || "words");
}

function save(blob, name){
  const link = document.createElement("a");
  link.href = URL.createObjectURL(blob);
  link.download = name;
  link.click();
  setTimeout(()=>URL.revokeObjectURL(link.href), 1000);
}
