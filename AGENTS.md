# Susidlc website maintenance

This is the active static susidlc.com website project. Follow the owner's latest instructions and preserve the approved visual style, song links, credits, and reader interactions. Publish only when the owner approves the current revision.

Homepage detail preferences: the main introductory paragraph has no dot. Both update banners use the same gold yellow dot. Discover and the two update banners have no arrows; arrows elsewhere remain part of the approved design.

Pan de Cada Día and Music use the shared `home-gold-header.css` and `home-gold-header.js` for the same desktop and mobile header as Home. Include these after section and language assets on all landing, album, contents and reading pages in Spanish and English. Use `pan-mobile-compact.css` or `music-mobile-compact.css` for the respective compact mobile introductions. Keep reading text, credits, videos and track controls intact. The local `.development/pan-mobile-preview.html` review shell is not a publication file. Poemas enters through `/quiz`, then its localized `/es/poemas/` or `/en/poemas/` route; include these pages and their assets when preparing an interactive local preview.

## Homepage updates are part of content updates

Whenever the owner supplies a new music release, song, chapter, reading, or video, update its destination content and the corresponding homepage banner together. The other banner keeps its latest content. Routine spacing, typo, styling, and credit corrections do not replace a content announcement unless the owner asks.

- Music releases: maintain `.development/music-catalog.json`, including `latestRelease`. The homepage music banner derives its album title and local link from that catalog. The normal music build also refreshes the homepage banners.
- A different Music content announcement can use `music.source: "custom"` in `site-updates.json` with `title`, optional `subtitle`, `status`, and a local `url`. Switch back to `latestRelease` for the next album release.
- Pan de Cada Día: after adding the actual page/video, update `panDeCadaDia` in `.development/site-updates.json` with its chapter/title, Morada/subtitle, and local page URL. Never announce a chapter that is only an example or has not been added.
- Run `python3 .development/build-home-updates.py` after content changes. It replaces only the marked homepage update block, preserves the surrounding homepage, and validates both local destinations.
- Before any publication run `python3 .development/build-home-updates.py --check`. Include the updated `index.html` and changed sources in that same publication.
- Preview the affected page and homepage banners together before requesting publication approval. Do not ask again when the owner has already approved publication for that revision.

The owner can give updates in ordinary English or Spanish with the album/chapter name, content, and links or attachments. Do the catalog/page/banner work as part of that request; do not require a special form. See `.development/home-updates.md` for examples and the current sources.

Older architecture and maintenance notes describe earlier site revisions. Current approved pages, source data, these instructions, and the owner's latest requests take precedence over those obsolete descriptions.

## Consistent site navigation

Every public site header, including the Poemas gateway, interactive journey, and all ES/EN pages, must contain Música/Music, Poemas/Poems, Pan de Cada Día, and Morpheus in that order. Use localized section URLs and `/quiz` for Poemas. Preserve each section’s approved header colors. Poemas uses `poems-standard-header.css` with the shared portrait, gold wordmark, gold active/hover underline and 899px mobile breakpoint; retain its rose background. Before preview/publication, run `python3 .development/check-navigation.py` (or `--ref` with reviewed `--overlay` files for a clean release candidate). Update existing static headers and generators together when menu options change.

## Plantilla de próximos estrenos musicales

La plantilla aprobada para cada próximo álbum en Música es el **boleto de estreno**, clase `release-ticket`. Mantener el cuerpo amarillo #fff2cc, la perforación con muescas, el día destacado y la portada cuadrada a la derecha sobre el fondo tomado de ese mismo arte. La versión móvil coloca la fecha debajo del título. La referencia publicada es SDLC_12, en `assets/sdlc-release.css` y las páginas localizadas de Música. Para cada nuevo estreno, actualizar los datos en el catálogo, la fecha, el arte, el enlace del listón de Inicio y las dos versiones de idioma. Al retirar un aviso, conservar su plantilla y generador.

Redactar Updates de forma concisa y precisa. El titular identifica qué cambió; el detalle identifica la obra y su parte cuando haga falta contexto. Usar nombres comprensibles sin conocer siglas internas. Para el video de Interior Castle, separar el libro y la segunda morada con un guion corto rodeado de espacios. Los estados se escriben como hechos, por ejemplo «New section», y la insignia amarilla (#ffe599) se reserva para el estreno de una sección. En inglés el nombre de la sección es Daily Bread; en español, Pan de Cada Día. Conservar los identificadores reales de redes sociales.
