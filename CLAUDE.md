# Pedro Design — site pedrodesign.store

Portfólio do Pedro (páginas sob medida) + painel privado em `/painel`. Hospedagem: Hostinger.

## Onde editar (sempre em `src/`, nunca nos arquivos da raiz)
A raiz do repositório (`index.html`, `assets/`, `painel/`, `support.js`…) é **gerada** por `src/build.py`. Editar ali é perdido no próximo build.

- `src/site/Main.tpl.html` — estrutura, CSS e lógica da página (template; `{{t.chave}}` = texto traduzido).
- `src/site/strings.py` — todos os textos nos **6 idiomas** (pt, en, es, fr, it, de). Os blocos `T.update({...})` no fim sobrescrevem os de cima; para mudar um texto, acrescente/edite no último bloco. Toda chave nova precisa dos 6 idiomas (`x(pt, en, es, fr, it, de)`).
- `src/painel/painel.tpl.html` — painel: Visitas, Nova proposta, Propostas, Financeiro (as abas Contatos e Projetos foram retiradas; o código ficou escondido). A proposta em PDF tem **1 página só**, no estilo do site (papel/preto/laranja, Mona Sans, logo `apresentacao/assets/logo-pd-preto-pdf.png`), sem etapas (o campo fica escondido) e sem 24h.
- `src/deploy/` — PHP do painel (`api.php`), login (`shim.html`), `.htaccess`, fontes, favicon, imagem de compartilhamento (`og.jpg`), 404, README.
- `src/media/` — imagens, áudios e logos. No template elas aparecem como `/_blob/<id>`; `src/media/map.txt` liga cada id ao arquivo (`id nome tipo`). Para usar uma imagem nova: copie para `src/media/`, invente um id de 32 caracteres hexadecimais, adicione a linha no `map.txt` e use `/_blob/<id>` no template.

## Comandos
```bash
python3 src/build.py   # monta o site e o painel na raiz
bash src/zip.sh        # gera pedrodesign-site.zip
```
Publicar: subir o zip na `public_html` da Hostinger (substituindo) e clicar em **Limpar cache**. Os dados do painel ficam em `../painel-data/` (fora da public_html) e não são apagados.

Prévia local: `php -S 127.0.0.1:8790` na raiz (o painel precisa de PHP).

## Páginas extras
`src/extra/<pasta>/` é publicado como está em `/<pasta>/` (ex.: `src/extra/meupet/` → pedrodesign.store/meupet/, com `/meupet/spa/` e `/meupet/vet/`). Continua no ar mesmo no modo em desenvolvimento. Use caminhos relativos dentro dessas páginas.

## Página inicial atual (apresentação)
Enquanto existir `src/EM_DESENVOLVIMENTO`, a página inicial (`/`) é a **página de apresentação** de `src/extra/apresentacao/index.html`: o build copia esse arquivo para a raiz trocando `assets/` por `/apresentacao/assets/`. `/apresentacao/` redireciona (301) para `/`. O painel continua; o site antigo (navy/dourado) fica guardado em `src/` sem ser publicado (`src/soon/` não é mais usado). Para voltar ao site antigo completo: apagar `src/EM_DESENVOLVIMENTO` e rodar o build.

Apresentação: fundo papel #EFEDE7, preto #0D0D0D, laranja #FF4F1A; fonte **Mona Sans** (títulos Black 900 em caixa alta, destaque em itálico Light 300 laranja); logo animada `assets/logo-animada-v5.js` (`data-logo-animada`, `data-loop`, `data-intervalo`, `data-globo`); 6 idiomas automáticos pelo idioma do aparelho (dicionário `T` no script). Arquivos de imagem/fonte ficam em cache por 1 ano: ao trocar um arquivo, salve com **nome novo**. Preço: páginas a partir de R$ 1.000.

## Site novo da Movex (prévia em /movex/)
`src/extra/movex/` publica a prévia do site novo da Movex (empresa onde o Pedro trabalha), seguindo a copy v6 do Ezequiel. Textos aqui são da **Movex** (usam "nós" e "landing pages"; as regras de primeira pessoa e "páginas" do Pedro não valem aqui). Regra da copy: **sem travessão**; títulos sem caixa alta e sem itálico; CTAs **verdes** (`.btn-go`, com brilho).
- `/movex/gestao-de-anuncios/` foi refeita (15/12) com a estrutura da prévia do Ezequiel (14 seções: hero com jornada, logos, onde o dinheiro se perde, diagnóstico com PDF, soluções em abas, IA, quem somos, como funciona, depoimentos, para quem é, parcerias, formulário, FAQ, CTA final) no padrão visual do Funil Start (mesmo CSS base, Sora 500/800, botões verdes `.btn-rg`). **Só formulário, nenhum WhatsApp**; todos os CTAs levam a `#form`. O formulário manda para `painel/api.php?a=movexlead` → `../painel-data/movex-leads.json` + e-mail de aviso (mesma config de e-mail do painel).
- `/movex/funil-start/` é a página do Funil Start de **antes da copy** (pedido do Pedro, 23/11): hero Velaris, painel Sem/Com Funil Start, planos, cronograma. A versão com a copy v6 está em `/movex/funilstart2/` (fora do menu).
- `/movex/projetos/` (filtros + prints reais `assets/proj-*.webp` que rolam no hover).
- `/movex/` (home) é a página de links feita a partir da prévia do Ezequiel (14/12): no computador 2 colunas (X da Movex desenhando, logo, título "Sua empresa vendendo mais pela internet.", selo "Atendendo todo o Brasil", selos Google/Meta + redes) e à direita 4 cards com miniatura (`assets/lk-*.webp`); WhatsApp só no botão flutuante (pedido do Ezequiel, 15/12); no celular tudo empilhado. Grafia: "Diagnóstico Grátis", "Agência de Performance". Estilo do Funil Start (fundo Velaris azul, Sora).
- Regras gerais das páginas da Movex (pedido do Pedro, 21/12): a logo do topo leva para a página de links (`../`) em todas as páginas, menos na própria de links; títulos e subtítulos com o mesmo tamanho em todas as seções, inclusive o topo (na gestão: `clamp(19px,5.9vw,44px)`; subtítulo 18px, 16px até 760px); título com no máximo 3 linhas em qualquer tela; nada de texto vazando de caixas (conferir de 320px a 1920px).
- **Migração para movex.ag (21/12):** `python3 src/tools/export-movex.py <pasta>` gera a versão da gestão pronta para o domínio da Movex (index.html na raiz + `assets/` só com o que a página usa, `robots.txt`, `sitemap.xml`; sem `noindex`, sem contador de visitas, canonical `https://movex.ag/`, sem o link do Funil Start). Formulário: `MX_WEBHOOK` = CRM da Movex `app.movex.ag/api/crm/formulario/f1a3dd…` (POST urlencoded, no-cors, sem CORS no servidor; campos com apelidos estilo Elementor com nome, wpp, email, empresa, insta, fat, inv, página, referrer e UTMs/gclid/fbclid) + `MX_BACKUP` (cópia no painel do Pedro). SEO com "Agência de Tráfego e Performance" no title, description, og/twitter e JSON-LD (ProfessionalService, Service, FAQPage).
- **Estrutura do movex.ag (pedido do Ezequiel, 21/12; vale sobre a nota acima):** `/` = página de links, `/gestao/`, `/funil-start/`, `/projetos/`, `assets/` comum. O export gera as quatro. `/diagnostico/` (Raio-X) já existe no servidor da Movex, não faz parte do pacote e não pode ser apagado.
- **Regra do Pedro (22/12):** alterações da Movex são feitas só aqui (prévia em pedrodesign.store/movex). No repositório `ezexavier/movex` (que publica o movex.ag), só quando o Pedro mandar; lá, partir dos arquivos de lá (têm GTM e formulário só no CRM), nunca sobrescrever com o export.
- Gestão, seção Diagnóstico (22/12): exemplo de PDF deslizando (sem giro) ligado à lista (`.dk`, imagens `dg-*-v2.webp` e `dg-*-cel-v2.webp`), com empresa, números e anúncios **fictícios**; nunca usar dados, marcas ou fotos reais nem publicar os PDFs dos clientes. Formulário branco (pedido do Ezequiel).
- CSS comum: `assets/movex.css`; JS comum: `assets/movex-ui.js` (barra de cookies `mx_ck`, revelação `.rv`). Fundo animado: `assets/velaris-v4.js`. WhatsApp da Movex: 55 45 99943-0100, uma mensagem pronta por página. Tudo com `noindex` até ir para movex.ag (canonical já aponta para movex.ag).

## Visitas (analytics próprio)
Contador anônimo `apresentacao/assets/pd-visitas-v2.js` (incluído na home, /links, bio e 404; `data-pagina` no `<html>` dá o nome da página) → `painel/api.php?a=t` → `analytics.php` grava em `../painel-data/visitas/AAAA-MM-DD.jsonl` (guarda 400 dias). Aba **Visitas** do painel lê `?a=visitas`. `?naocontar=1` (ou abrir o painel) para de contar o aparelho do Pedro. Conta **pessoas únicas** (id em cookie do domínio `.pedrodesign.store`); cada pessoa conta uma vez no período, no dia e na hora da primeira visita. Links com `?utm_source=` aparecem com esse nome em "De onde vieram".

## Regras do Pedro (obrigatórias)
- Textos sobre o trabalho dele: sempre **primeira pessoa do singular** ("trabalhou comigo", "eu entrego"), nunca "nós".
- Usar **"páginas"**, nunca "landing pages".
- Regra das 24h: a **primeira versão** (não a final) é entregue em 24h, contadas só quando **pagamento e briefing** estiverem ambos enviados.
- A cada atualização: revisar o site inteiro (computador e celular, os 6 idiomas) procurando erros e inconsistências e corrigir antes de entregar.
- Estilo do site antigo (guardado em `src/site/`): muito alto padrão, editorial, que transmite autoridade. Fundo azul-marinho (#06101F) com aurora animada discreta e granulado. Títulos em **Newsreader** (serifada, peso 400, destaque em itálico 300 dourado/marfim); textos em **Inter**. Acento **champanhe/dourado** (#D2B77E) nos botões e detalhes; texto marfim #EEEAE1. Nada de cores vibrantes/degradê colorido na interface (o logo usa a versão monocromática dourada `pedro-design-logo-mono.svg`). Seções numeradas "§ 01".
- Não falar de nota fiscal, empresa, CNPJ ou razão social no site nem na árvore de links.
- Logos dos clientes ficam nas cores originais.
- Árvore de links atual em `src/extra/links/index.html` (publicada em `/links/`, para a bio do Instagram), no estilo da apresentação; usa os arquivos de `/apresentacao/assets/`. (`src/links/` é a versão antiga, do site navy.)
- Contato: WhatsApp +55 45 97400-0755 · equipe@pedrodesign.com.
