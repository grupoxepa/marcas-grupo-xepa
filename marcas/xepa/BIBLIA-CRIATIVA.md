# XEPA — Bíblia da Inevitabilidade / protocolo de produção v0.2
Estado: referência Ano 2 decidida; protocolo de produção em validação; não equivale a aprovação das artes de teste.
Leia primeiro [KV-ANO-2-REFERENCIA.md](KV-ANO-2-REFERENCIA.md).

## Autoridade
1. KV Ano 2 e cardápio original: identidade e elementos gráficos.
2. Acervo original de Thobias Daneluz: ilustração e Xepinha, segundo orientação do próprio artista relatada por Lierson.
3. Site atual: referência digital, preservar implementação existente.
4. Carrossel do cachorro e cartaz de Natal aprovados por Lierson: linguagem editorial viva.
5. Experimentos: nunca promovidos a padrão sem aprovação.
Acervo privado de produção: pasta de origem fornecida pelo responsável. Não publique fontes, originais não autorizados ou fotos privadas em Git público ou serviços externos sem autorização apropriada.

## Tipografia: gate obrigatório
PDF Ano 2 incorpora Harmond SemiBold Condensed e Brandon Grotesque Light. Arquivos OTF correspondentes identificados no Drive. Harmond: manchetes, títulos, preços; Brandon Light: corpo, descrição, textos auxiliares. Shackleton Condensed: família complementar de selos, não incorporada no PDF Ano 2.
Em 26/12/2026, sete OTF Shackleton Test recebidos e inspecionados: Condensed, Condensed Italic, Narrow, Narrow Italic, Regular, Wide, Wide Italic. Todos têm 66 entradas no cmap e não contêm os caracteres portugueses acentuados testados (áàâãéêíóôõúüç e maiúsculas); o Condensed também não tem !?:;. Nenhum apresenta campo de licença nos metadados examinados. Isso não prova ausência de licença, mas impede assumir licença ou cobertura integral. Lierson autorizou o uso dos arquivos Shackleton do acervo em 26/12/2026. A versão Condensed renomeada no Drive foi lida e confirma o nome interno Shackleton Test Condensed. Usar Shackleton nas provas internas e em selos curtos quando houver cobertura integral dos caracteres, sem remover acentos ou modificar a fonte. Ex.: FOGO, MENU, DESDE 2023 (verificar glyphs antes de renderizar). Se algum caractere faltar, compor o selo inteiro em Harmond, registrar a substituição e preservar a ortografia. Para publicação, verificar direitos aplicáveis; autorização interna não substitui licença do titular.
Pré-render: verificar licença aplicável, família/peso real carregados, cobertura Unicode integral do texto e ausência de fallback. Não extrair fonte do PDF, não redesenhar logo, não incluir binários comerciais no Git público.

## Cores e linguagem
RGB derivados do PDF: verde #008F6B, musgo #334A37, creme #F6F1E3, branco #FFFFFF, claro sobre verde #E9F4F1, assinatura #00956F; filetes #00906B observados nos vetores. Confirmar cores-mestre de impressão nos originais; não modificar o CSS do site neste trabalho. Não autorizar rosa/salmão com base apenas em arquivo histórico.
Fundo claro, manchetes monumentais, hierarquia clara, moldura de cantos em degrau, faixas verdes e contraste de escala. Colagem assimétrica, recortes de papel e fitas somente quando ajudam a narrativa; evitar repetir o mesmo template. Textura tátil discreta. Foto real de produto/pessoa/local quando se afirma ser XEPA. Usar logo e grafismos originais. Priorizar poses existentes de Xepinha, não inventar anatomia.
Feed 1080x1350; stories e reels 1080x1920. Proporções e margens ajustadas por peça, testar legibilidade no celular e áreas de interface. Cada slide narrativo tem imagem própria quando houver fotos, sem repetir crop. Gancho na capa, desenvolvimento, encerramento e CTA quando fizer sentido.
Motion: composição em camadas, recortes revelados, entrada tipográfica por máscaras, carimbos e paralaxe discreta; usar HyperFrames/FFmpeg quando disponíveis, fontes e logo originais; evitar efeitos genéricos e excesso de movimento.

## Midjourney e pipeline
Gerar ativos isolados e estudos, não confiar texto, logo, identidade exata ou fotos documentais ao gerador. Usar referências autorizadas do acervo Ano 2 e do Thobias (sem misturar artistas genéricos). Preparar prompts por perfil editorial/cartaz/gravura; fotografia documental vem do acervo. Verificar modelo e parâmetros suportados na documentação atual antes de fixar receita. Registrar versão, referências, prompt, parâmetros, seed quando disponível, saídas e avaliação. Nada de códigos de estilo inventados. Sem automação não autorizada de interação com o serviço.
Claude: ler este protocolo, selecionar assets aprovados, escrever copy, montar layout editável e renderizar em resolução final, conferir fontes/cores/logo/acentos/anatomia; bloquear publicação quando falhar. Não usar dados antigos do cardápio como informação comercial atual.

## Provas mínimas antes de liberar escala
| ID | Prova | Verificação |
|---|---|---|
| P01 | Carrossel curiosidade gastronômica | 3–5 slides, hierarquia, fotos originais, continuidade |
| P02 | Cartaz lançamento | produto verdadeiro, destaque, informação precisa |
| P03 | Manifesto tipográfico | reconhecimento sem logo, escala e respiro |
| P04 | História humana em colagem | fotografia real, recortes, diversidade de composição |
| P05 | Cartaz ilustrado Xepinha | anatomia/traço comparados ao acervo original |
| P06 | Motion editorial 15 s | legibilidade, ritmo, identidade e áudio licenciado |
Comparar versões do mesmo brief variando um parâmetro de cada vez, então testar em novos assuntos. Provas geradas não equivalem a aprovadas. XEPA Score proposto >=90/100: fidelidade 20, tipografia/composição 15, reconhecimento sem logo 20, originalidade 15, acabamento 10, clareza 10, território 10. Veto independente de pontuação: logo redesenhado, fonte errada/fallback, anatomia quebrada, erro factual/ortográfico, direitos não confirmados. Registrar aprovação humana de Lierson e, para novos derivados de ilustração quando necessário, revisão do Thobias. Testar reconhecimento sem logo com público, medir e registrar amostra e resultado; não presumir desempenho.

## Pendências para v1.0
- Validar fontes no ambiente real do robô; Shackleton disponível para provas com cobertura limitada. Confirmar direitos aplicáveis antes da publicação; versão completa desejável, não bloqueia provas internas.
- Pasta do acervo Thobias confirmada por Lierson; inventário inicial em [INVENTARIO-ACERVO.md](INVENTARIO-ACERVO.md). Inspecionar visualmente e validar autoria e permissões por ativo; catalogar originais e derivados separadamente.
- Verificar logo vetorial/PNG, molduras, faixas, texturas e referências limpas, registrar caminhos privados e hashes dos ativos.
- Produzir e aprovar P01–P06; calibrar perfis Midjourney com resultados reais; registrar galeria de aprovados e reprovados.
- Definir assinatura sonora/licenças, implementar componentes motion e verificar renders.
- Revisar tokens históricos e skill com a direção criativa antes de promover a main. Manter site atual intacto.
