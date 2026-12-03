# Implementação e validação
Inspecionar versão/documentação local do Hyperframes antes de escolher APIs e comandos. Não presumir suporte a codecs ou APIs. Organizar projeto local em inputs/ (somente leitura), assets/ (manifesto e permissões), comps/ (intro, episode, componentes), audio/, edit/ (transcript e EDL), renders/, qa/. Não alterar brutos. Preferir assets locais, fontes licenciadas, timeline determinística, sem dependências de rede no render. Converter MOV alpha se necessário para formato suportado, preservando transparência, movimento e original. Não confundir especificação com componente implementado.
## Processo
1. Preflight: verificar arquivos, duração, resolução, codecs, áudio, permissão, logo correto, KV e vinheta oficial. Registrar ausências.
2. Transcrever e selecionar trechos com timecodes. Gerar EDL com source, in/out, timeline in/out, motivo, camadas, falas e efeitos.
3. Montar rough cut antes de motion. Verificar coerência.
4. Aplicar componentes e B-roll, sincronizar legendas e som.
5. Renderizar prévia, inspecionar frames/cortes, ouvir a mix. Corrigir e renderizar final.
## Saídas
Projeto editável; MP4 H.264 1080x1920/30fps padrão, áudio AAC; versão sem legendas quando solicitada; SRT, EDL, manifesto de assets/fontes/licenças, relatório QA e pendências. Vinheta fixa separada aprovada com e sem locução quando viável. Não publicar automaticamente.
## QA
Verificar duração intro <=10s, presença efetiva UOL e grafia RAIZ; área segura, fontes, texto, sincronismo, legibilidade, narrativa fiel, veredicto real, direitos, resolução, áudio sem clipping, ausência de assets quebrados, cortes pretos acidentais e placeholders. Testar visualização em celular. Se não houver runtime/asset essencial, entregar o que foi possível com status BLOQUEADO; não declarar render concluído. Validar arquivo por metadados e inspeção visual/auditiva, não apenas sucesso do comando.

## Biblioteca RAIZ EDITING SYSTEM
Leia `marcas/melhor-raiz/library/README.md`, `catalog.json`, `SOUND.md` e o manifesto de exemplo dentro de `library/`. Reutilize `components.js` e `components.css` com adaptador temporal do Hyperframes instalado. Há 53 presets iniciais compartilhando primitivas; inspecione e adapte ao KV oficial, valide a renderização e legibilidade. Não confunda preview com arte final. A vinheta oficial é obrigatória, mas o render aprovado depende do MOV RAIZ correto, locução e KV local. Não simule esses assets. Use apenas recursos motivados pelo conteúdo; não aplique todos os presets em um episódio.


## Regra prioritária de entrada
Leia `marcas/melhor-raiz/FOLDER-WORKFLOW.md`. Esta regra prevalece sobre qualquer orientação anterior conflitante: apenas o caminho da pasta é obrigatório, os vídeos numerados têm ordem soberana e o agente executa todo o restante. Não antecipar clipes para criar hook nem solicitar briefing redundante.
