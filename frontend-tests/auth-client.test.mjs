/* Contrato do adaptador local: sem SDK externo ou token acessível ao JavaScript. */
import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
const calls=[];
globalThis.window={};globalThis.location={origin:'http://127.0.0.1:8000'};
globalThis.fetch=async (path,options={})=>{
 calls.push({path,options});assert.ok(path.startsWith('/api/'),'Não deve acessar CDN ou provedor externo');
 if(path==='/api/auth/config')return {ok:true,json:async()=>({provider:'local',configured:true,app_url:location.origin})};
 if(path==='/api/me')return {ok:true,json:async()=>({name:'Local'})};
 return {ok:true,json:async()=>({created:true})};
};
const source=await readFile(new URL('../dist/auth-client.js',import.meta.url),'utf8');
const api=await import('data:text/javascript;base64,'+Buffer.from(source).toString('base64'));
test('adaptador local usa cookie e nenhum SDK externo',async()=>{
 const {client,config}=await api.authClient();assert.equal(config.provider,'local');
 const result=await client.auth.getSession();assert.equal(result.data.session.local,true);
 assert.equal(result.data.session.access_token,undefined);
 await client.auth.registerLocal({email:'local@example.org',password:'Secure!123456',password_confirmation:'Secure!123456',name:'Local',development_ack:true});
 assert.equal(calls.at(-1).path,'/api/auth/local/register');
 await api.apiFetch('/api/me',{method:'PATCH',body:JSON.stringify({name:'Local'})});
 assert.equal(calls.at(-1).options.credentials,'same-origin');
 assert.equal(calls.at(-1).options.headers?.Authorization,undefined);
 await client.auth.signOut();assert.equal(calls.at(-1).path,'/api/auth/local/logout');
});
