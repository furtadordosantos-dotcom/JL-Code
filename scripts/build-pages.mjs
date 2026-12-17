import { cp, mkdir, readFile, rm, writeFile } from 'node:fs/promises';
import { resolve } from 'node:path';

const root = resolve('.');
const output = resolve('dist');
const publicFiles = ['index.html','login.html','cadastro.html','esqueci-senha.html','redefinir-senha.html','planos.html','pagamento-aprovado.html','aluno.html','aluno.css','aluno.js','apostilas.html','exercicios.html','ia-gabriela.html','visualizar-apostila.html','prova-final.html','certificado.html','certificado-publico.html','validar-certificado.html','admin-certificados.html','termos.html','privacidade.html','google3ca9fdfaec002ea1.html','script.js','style.css','exercicios.css','prova-final.css','prova-final.js','ia-gabriela.css','login-aurora.css','login-aurora.js','_headers','site.webmanifest'];
const imageExtensions = /\.(png|jpe?g|webp|svg|ico)$/i;
await rm(output, { recursive: true, force: true });
await mkdir(output, { recursive: true });
for (const file of publicFiles) await cp(resolve(root, file), resolve(output, file));
for await (const entry of await (await import('node:fs/promises')).opendir(root)) {
  if (entry.isFile() && imageExtensions.test(entry.name)) await cp(resolve(root, entry.name), resolve(output, entry.name));
}
// Imagens dos agentes (Gabriela, Orion, Aurora) e da foto do login aurora: guardadas no
// repositório como base64 (assets/*.webp.b64) e materializadas como .webp
// no deploy, para a página carregar arquivos de imagem normais.
await mkdir(resolve(output, 'assets'), { recursive: true });
for (const name of ['gabriela', 'orion', 'aurora', 'aurora-login']) {
  const encoded = await readFile(resolve(root, 'assets', `${name}.webp.b64`), 'utf8');
  await writeFile(resolve(output, 'assets', `${name}.webp`), Buffer.from(encoded, 'base64'));
}
// Medalhas 3D da area do aluno: mesmo esquema (assets/medal-*.webp.b64 -> dist/assets/medal-*.webp).
// Se algum .b64 ainda nao estiver no repo, avisa e segue o build sem ele.
for (const name of ['medal-gold', 'medal-silver', 'medal-bronze', 'medal-neon']) {
  try {
    const encoded = await readFile(resolve(root, 'assets', `${name}.webp.b64`), 'utf8');
    await writeFile(resolve(output, 'assets', `${name}.webp`), Buffer.from(encoded, 'base64'));
  } catch {
    console.warn(`aviso: assets/${name}.webp.b64 nao encontrado; medalha nao materializada neste build`);
  }
}

 // Favicon profissional (recorte da logo JL Code): guardado como base64 em
 // assets/*.b64 e materializado na raiz do deploy, onde os navegadores procuram.
 for (const name of ['favicon.ico','favicon-16x16.png','favicon-32x32.png','apple-touch-icon.png','icon-192.png','icon-512.png','icon-maskable-512.png']) {
   const encoded = await readFile(resolve(root, 'assets', `${name}.b64`), 'utf8');
   await writeFile(resolve(output, name), Buffer.from(encoded, 'base64'));
 }
