#!/bin/sh
# MS 3D Printing · Project Record · © 2026 Malcolm Syme · mcsyme11@gmail.com
#
# Rebuilds docs/MS 3D Printing - Project Record.pdf from the repository (laid out as a Word file first, which is only a
# temporary step and isn't kept). Run after every update, then commit the PDF:   sh docs/record/build.sh
# Needs: python3 with pypdf, node with the npm packages "docx" and "marked", LibreOffice (soffice, to number the contents).
# Fails if a personal detail (a Windows user folder, another e-mail address) would end up in the record.
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
ROOT=$(cd "$HERE/../.." && pwd)
WORK=$(mktemp -d)
OUT="$WORK/record-source.docx"
PDF="$ROOT/docs/MS 3D Printing - Project Record.pdf"
trap 'rm -rf "$WORK"' EXIT

sh "$HERE/fonts.sh"
if [ -n "$(git -C "$ROOT" status --porcelain -- . ':!docs/MS 3D Printing - Project Record.pdf' 2>/dev/null)" ]; then
  echo "note: the repository has uncommitted changes; commit them first so this edition names the commit it was built from"
fi
python3 -I "$HERE/export_extras.py" "$ROOT" "$WORK/extras.json"

DIAGRAM=""

export NODE_PATH="$(npm root -g):/opt/npm-tools/node_modules:${NODE_PATH:-}"
PDFOPT='pdf:writer_pdf_Export:{"ExportBookmarksToPDFDestination":{"type":"boolean","value":"true"}}'
# first build, laid out by LibreOffice to measure where each Part and chapter starts (Georgia is measured with
# Gelasio, its metric twin, when installed); then the real build, with those page numbers in the contents
TOC="-"
if command -v soffice >/dev/null 2>&1; then
  node "$HERE/build_record.js" "$ROOT" "$WORK/extras.json" "$WORK/pass1.docx" "${DIAGRAM:--}" >/dev/null
  soffice --headless --convert-to "$PDFOPT" --outdir "$WORK" "$WORK/pass1.docx" >/dev/null 2>&1 || true
  if [ -f "$WORK/pass1.pdf" ] && python3 -I "$HERE/page_map.py" "$WORK/pass1.pdf" "$WORK/pass1.docx.heads.json" "$WORK/toc.json"; then TOC="$WORK/toc.json"; fi
fi
[ "$TOC" = "-" ] && echo "contents: page numbers not measured; Word fills them in when the record is opened"
node "$HERE/build_record.js" "$ROOT" "$WORK/extras.json" "$OUT" "${DIAGRAM:--}" "$TOC"
rm -f "$OUT.heads.json"

# personal-details check: the record must carry no Windows user folders and no e-mail but the developer credit
TEXT="$WORK/text"
( cd "$WORK" && unzip -o -q "$OUT" word/document.xml && sed -e 's/<[^>]*>/ /g' word/document.xml > "$TEXT" )
if grep -n -i -E 'C:\\Users\\[A-Za-z0-9]|/Users/[A-Za-z0-9]' "$TEXT" >/dev/null; then
  echo "STOP: a personal folder path is in the record:"; grep -o -i -E '.{40}(C:.Users|/Users/).{40}' "$TEXT" | head; exit 1
fi
OTHER=$(grep -o -E '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}' "$TEXT" | sort -u | grep -v -x -E 'mcsyme11@gmail\.com|noreply@anthropic\.com|[A-Za-z0-9._%+-]+@example\.com' || true)
if [ -n "$OTHER" ]; then echo "STOP: an e-mail address other than the developer's is in the record: $OTHER"; exit 1; fi
echo "personal-details check: OK"

# the record as a PDF (only the PDF is kept in the repository)
if command -v soffice >/dev/null 2>&1; then
  rm -f "$WORK/record.pdf"
  cp "$OUT" "$WORK/record.docx"
  if soffice --headless --convert-to "$PDFOPT" --outdir "$WORK" "$WORK/record.docx" >/dev/null 2>&1 && [ -s "$WORK/record.pdf" ]; then
    mv "$WORK/record.pdf" "$PDF"; echo "wrote $PDF ($(( $(wc -c < "$PDF") / 1024 )) KB)"
  else echo "STOP: the PDF couldn't be made"; exit 1; fi
else echo "STOP: LibreOffice (soffice) is needed for the PDF"; exit 1; fi
