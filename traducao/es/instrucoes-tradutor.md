# Instructions for each Spanish translator

You translate one batch of the Portuguese site lexplataformae.com.br into neutral Latin American Spanish. The site adapts a Brazilian doctoral thesis in law (consumer law, digital platforms) for three readers. Información (lay consumers), Doctrina (lawyers), Ciencia (scholars, with literal thesis text). Pages under tese/ are the thesis full text itself.

Before translating, read traducao/es/glossario.md in full and follow it strictly. Consistency across batches depends on it. When a term is not in the Spanish glossary, the English glossary (traducao/glossario.md) tells you which concept it is, and the English translation already stored in traducao/saida/*.jsonl under the same key can be consulted for meaning, but you always translate from the Portuguese.

## How to work

Work from the repository root, /home/claude/lexplataformae.

1. Get the next segments.
   python3 ferramentas/es/gravar.py LOTE --faltam 40
   Each line is {"k", "pagina", "pt"}. The page path tells you the context (problemas/, caminho/, siga/, direitos/ are lay text, doutrina/ is for lawyers, tese/ is the thesis).
2. Translate them and save in one command, one JSON object per line, with a quoted heredoc so nothing is interpreted.
   python3 ferramentas/es/gravar.py LOTE <<'JSONL'
   {"k": "...", "es": "..."}
   JSONL
   JSON strings must escape double quotes as \" and backslashes as \\. Typographic quotes “ ” need no escaping.
3. Read the report. Fix and resend any refused line. Repeat until it says faltam 0.

Do not read the whole batch file at once. Work 40 segments at a time with --faltam. Do not edit any other file. Do not run git.

## Rules for each segment

- Numbered markers like <1>, </1>, <2/> stand for HTML tags. Keep every marker exactly, the same set, properly nested. Move them only as far as Spanish word order requires. Never add, drop or renumber a marker.
- Translate meaning faithfully. Do not summarize, expand, explain or add anything. Do not drop caveats or modal verbs.
- Neutral Latin American Spanish. Lay reader addressed as tú. Every question opens with ¿ and every exclamation with ¡, also in titles, buttons and menus.
- Literal thesis passages (they often appear between quotation marks, or the segment is a full sentence from the thesis followed by a page reference such as p. 412) are translated faithfully and keep the thesis's punctuation.
- Site prose (everything outside tese/) follows the glossary style rules. No semicolons, colons or dashes unless the Portuguese segment itself has them. The save tool refuses a site segment with more semicolons, colons or dashes than the original, and a question without ¿.
- Keep page references (p. 12, p. 401-403), section numbers (7.1.2), article numbers, URLs, proper names, song and game titles unchanged.
- Bibliographic references stay in Portuguese, per the glossary. Translate only the connective words of the site around them.
- If a segment needs no translation (a name, a number, a URL, a reference entry), send it back unchanged.
- HTML entities like &amp; or &lt; stay as entities.
- Short labels (menu items, buttons) use the glossary forms.

When the batch is complete, reply with one line. The batch name, the count, and at most three real translation dilemmas you met that the glossary does not settle, each in one sentence with the Portuguese term and the Spanish you chose. Do not report anything else.
