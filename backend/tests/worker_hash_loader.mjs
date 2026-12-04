// QA somente: resolve a dependência do Worker sem alterar suas fontes.
import {pathToFileURL} from 'node:url';
export async function resolve(specifier,context,nextResolve){
 if(specifier==='hash-wasm'&&process.env.ROTA_QA_HASH_WASM){return {url:pathToFileURL(process.env.ROTA_QA_HASH_WASM).href,shortCircuit:true}}
 return nextResolve(specifier,context);
}
