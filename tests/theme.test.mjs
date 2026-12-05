import {test} from "node:test";
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
const css=readFileSync(new URL("../app/globals.css",import.meta.url),"utf8");
const palettes=[...css.matchAll(/:root\s*\{([^}]+)\}/g)].map(m=>Object.fromEntries([...m[1].matchAll(/--([\w-]+):\s*(#[\da-f]+)/gi)].map(x=>[x[1],x[2]])));
function luminance(hex){assert.match(hex,/^#[0-9a-f]{6}$/i);return [1,3,5].map(i=>parseInt(hex.slice(i,i+2),16)/255).map(v=>v<=0.04045?v/12.92:((v+0.055)/1.055)**2.4).reduce((sum,v,i)=>sum+v*[0.2126,0.7152,0.0722][i],0)}
function contrast(a,b){const x=luminance(a),y=luminance(b);return (Math.max(x,y)+0.05)/(Math.min(x,y)+0.05)}
test("system theme uses CSS media query and native color scheme",()=>{assert.match(css,/color-scheme:\s*light dark/);assert.match(css,/@media\s*\(prefers-color-scheme:\s*dark\)\s*\{\s*:root\s*\{/);assert.equal(palettes.length,2);assert.deepEqual(Object.keys(palettes[0]).sort(),Object.keys(palettes[1]).sort());for(const token of ["row-hover","status","overlay","panel-shadow","control-rule"])assert.ok(css.includes("var(--"+token+")"))});
test("editorial palettes meet text and control contrast targets",()=>{for(const p of palettes){for(const fg of ["ink","muted","accent","status"])for(const bg of ["paper","row-hover"]){assert.ok(contrast(p[fg],p[bg])>=4.5,fg+" against "+bg+" "+contrast(p[fg],p[bg]))}assert.ok(contrast(p["control-rule"],p.paper)>=3,"control boundary");assert.ok(contrast(p.accent,p.paper)>=3,"focus outline")}});
