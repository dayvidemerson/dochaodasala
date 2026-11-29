# Do Chão Da Sala

Site estático (GitHub Pages, domínio `dochaodasala.com`).

## Estrutura

| Caminho | Página |
|---|---|
| `/` | Por enquanto redireciona para `/pt/dino-oliver/` (a home dos autores virá depois) |
| `/pt/dino-oliver/` | Coleção Dino Oliver |
| `/pt/aviso-legal/` | Direitos autorais, termos de uso e uso de IA |
| `/pt/privacidade/` | Política de privacidade (LGPD/GDPR) |
| `/pt/` | Redireciona para `/pt/dino-oliver/` |

Rodapé compartilhado em `partials/footer.<idioma>.html` (o idioma vem da primeira pasta do caminho; raiz e `/pt/` usam `pt`). Depois de editar, rode `python3 tools/build.py`.

## Adicionar um idioma (ex.: inglês)

1. Crie `/en/` (home), `/en/dino-oliver/`, `/en/legal/`, `/en/privacy/`, com `<html lang="en">`.
2. Em **todas** as versões de cada página, liste as alternativas com `<link rel="alternate" hreflang="...">` (pt, en, ..., x-default).
3. Crie `partials/footer.en.html`, adicione o idioma à lista "Idioma" do rodapé e as novas URLs ao `sitemap.xml`.
4. Só publique uma versão quando a tradução estiver pronta (páginas vazias prejudicam a busca).

## Proteção contra mineração de dados

`robots.txt` bloqueia robôs de treinamento de IA; `.well-known/tdmrep.json` e a meta `tdm-reservation` sinalizam a reserva de direitos (Diretiva (UE) 2019/790, art. 4º).
