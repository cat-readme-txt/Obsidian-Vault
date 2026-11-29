function Pandoc(doc)
  local blocks = pandoc.List()
  local open = false
  for _, b in ipairs(doc.blocks) do
    if b.t == 'Header' then
      if open then
        blocks:insert(pandoc.RawBlock('latex', '\\end{minipage}\\par\\vspace{0.08in}'))
        open = false
      end
      if b.level == 3 and pandoc.utils.stringify(b.content):match('^M%d%d') then
        blocks:insert(pandoc.RawBlock('latex', '\\noindent\\begin{minipage}{\\linewidth}'))
        open = true
      end
    elseif b.t == 'RawBlock' and b.format == 'tex' and b.text:match('newpage') and open then
      blocks:insert(pandoc.RawBlock('latex', '\\end{minipage}\\par\\vspace{0.08in}'))
      open = false
    end
    blocks:insert(b)
  end
  if open then blocks:insert(pandoc.RawBlock('latex','\\end{minipage}')) end
  return pandoc.Pandoc(blocks, doc.meta)
end
