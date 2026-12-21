# danielbrito.me

Site estático em Jekyll, publicado pelo GitHub Pages a cada push.

- Notícia nova: `_data/news.yml`
- Publicação nova: `_data/publications.yml`
- Trabalhos em destaque e demo de áudio: `_data/work.yml` (áudios em `assets/audio/`)
- Links do perfil: `_data/links.yml`
- Bio e formação: `index.html`
- Post: `_posts/AAAA-MM-DD-slug.md`, com `title` e `lang` no cabeçalho

Ver localmente: `bundle install && bundle exec jekyll serve`
Conferir links e conteúdo: `bundle exec jekyll build && python3 check.py`
