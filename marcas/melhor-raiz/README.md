# EM BUSCA DO MELHOR RAIZ — KV audiovisual v1
Manual de produção para edição recorrente assistida por IA. Nome oficial: EM BUSCA DO MELHOR RAIZ. Apresentador: Lierson. Conceito: encontrar alguém na rua, oferecer rango grátis e deixar a pessoa julgar se é raiz ou não. A rua julga.
## Uso
Clone ou atualize o repositório, disponibilize o acervo local autorizado e invoque /kv-melhor-raiz no Claude Code ou forneça MASTERPROMPT.md a um agente com acesso aos arquivos e ao Hyperframes.
- BRAND-BOOK.md: identidade e tom.
- EDITING-BIBLE.md: narrativa, cortes, B-rolls e legendas.
- MOTION-INSERTS.md: biblioteca conceitual e regras sonoras.
- HYPERFRAMES.md: implementação e QA.
- episode.schema.json: contrato de entrada.
- MASTERPROMPT.md: execução recorrente.
## Status
v1 é a especificação de produção, não uma biblioteca renderizada. O KV pessoal do Lierson, logo atualizado, vinheta UOL e acervo PODRÃO devem ser fornecidos localmente e validados. Este repositório é público: não subir brutos, rostos, contratos, fontes licenciadas ou materiais UOL sem autorização. Não confundir a identidade antiga PODRÃO com o nome atual. Não inferir cores ou tipografias oficiais na ausência do KV. Versões aprovadas devem ser identificadas por manifesto e hash.

## Biblioteca RAIZ EDITING SYSTEM
Leia `marcas/melhor-raiz/library/README.md`, `catalog.json`, `SOUND.md` e o manifesto de exemplo dentro de `library/`. Reutilize `components.js` e `components.css` com adaptador temporal do Hyperframes instalado. Há 53 presets iniciais compartilhando primitivas; inspecione e adapte ao KV oficial, valide a renderização e legibilidade. Não confunda preview com arte final. A vinheta oficial é obrigatória, mas o render aprovado depende do MOV RAIZ correto, locução e KV local. Não simule esses assets. Use apenas recursos motivados pelo conteúdo; não aplique todos os presets em um episódio.


## Regra prioritária de entrada
Leia `marcas/melhor-raiz/FOLDER-WORKFLOW.md`. Esta regra prevalece sobre qualquer orientação anterior conflitante: apenas o caminho da pasta é obrigatório, os vídeos numerados têm ordem soberana e o agente executa todo o restante. Não antecipar clipes para criar hook nem solicitar briefing redundante.
