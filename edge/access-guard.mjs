const HOST="archive.localais0archive.rhee.life";
const decode=s=>Uint8Array.from(atob(s.replace(/-/g,"+").replace(/_/g,"/").padEnd(Math.ceil(s.length/4)*4,"=")),c=>c.charCodeAt(0));
const json=s=>JSON.parse(new TextDecoder().decode(decode(s)));
const reject=(status=403)=>new Response("Access denied",{status,headers:{"Cache-Control":"no-store","X-Robots-Tag":"noindex, nofollow, noarchive"}});
export async function verifyAccess(token,env,fetchKeys=fetch,now=Math.floor(Date.now()/1000)){
 if(!token||token.length>16000||!env.ACCESS_AUD||!env.ACCESS_TEAM_DOMAIN||!env.ACCESS_ALLOWED_EMAILS)return false;
 const team=env.ACCESS_TEAM_DOMAIN;
 if(!/^[a-z0-9-]+\.cloudflareaccess\.com$/.test(team))return false;
 try{
 const parts=token.split(".");if(parts.length!==3)return false;
 const [h,p,s]=parts,header=json(h),claims=json(p);
 if(header.alg!=="RS256"||typeof header.kid!=="string"||claims.iss!=="https://"+team||!Array.isArray(claims.aud)||!claims.aud.includes(env.ACCESS_AUD)||!Number.isFinite(claims.exp)||claims.exp<=now||(claims.nbf!==undefined&&(!Number.isFinite(claims.nbf)||claims.nbf>now))||typeof claims.email!=="string"||!env.ACCESS_ALLOWED_EMAILS.split(",").map(x=>x.trim().toLowerCase()).includes(claims.email.toLowerCase()))return false;
 const response=await fetchKeys("https://"+team+"/cdn-cgi/access/certs",{cf:{cacheTtl:300,cacheEverything:true}});
 if(!response.ok)return false;
 const jwks=await response.json(),jwk=jwks.keys?.find(k=>k.kid===header.kid&&k.kty==="RSA");
 if(!jwk)return false;
 const key=await crypto.subtle.importKey("jwk",jwk,{name:"RSASSA-PKCS1-v1_5",hash:"SHA-256"},false,["verify"]);
 return await crypto.subtle.verify("RSASSA-PKCS1-v1_5",key,decode(s),new TextEncoder().encode(h+"."+p));
 }catch{return false}
}
export default {async fetch(request,env){
 const url=new URL(request.url);
 if(url.hostname!==HOST||url.protocol!=="https:")return reject(404);
 if(!await verifyAccess(request.headers.get("Cf-Access-Jwt-Assertion"),env))return reject();
 if(!["GET","HEAD"].includes(request.method))return reject(405);
 const result=await env.ASSETS.fetch(request);
 const response=new Response(result.body,result);
 response.headers.set("Cache-Control","private, no-store");
 response.headers.set("X-Robots-Tag","noindex, nofollow, noarchive");
 response.headers.set("X-Content-Type-Options","nosniff");
 response.headers.set("Referrer-Policy","no-referrer");
 response.headers.set("Content-Security-Policy","frame-ancestors 'none'; object-src 'none'; base-uri 'self'");
 return response;
}};
