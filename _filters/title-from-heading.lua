-- Give each page a title: its leading `#` heading, or else its label.
--
-- The notes are plain Markdown with no YAML title, so Quarto would title each page (and
-- browser tab) with its file name. When a page has no title, its first block, if a level-1
-- heading, becomes the title, and the page's label from `site-labels` (written to
-- _sidebar.yml by tools/build_site_nav.py) becomes the subtitle: "Notes: Claude Opus 5.5 ·
-- Dec 1". A page that doesn't open with a heading (Plaud's notes open with image links)
-- takes its label as the title instead.

local function page_label(meta)
  local labels = meta["site-labels"]
  if labels == nil or quarto.doc.input_file == nil or quarto.project.directory == nil then
    return nil
  end
  local rel = pandoc.path.make_relative(quarto.doc.input_file, quarto.project.directory)
  local label = labels[rel]
  if label == nil then
    return nil
  end
  return pandoc.utils.stringify(label)
end

function Pandoc(doc)
  if doc.meta.title ~= nil then
    return nil
  end
  local label = page_label(doc.meta)
  local first = doc.blocks[1]
  if first ~= nil and first.t == "Header" and first.level == 1 then
    doc.meta.title = pandoc.MetaInlines(first.content)
    doc.blocks:remove(1)
    if label ~= nil then
      doc.meta.subtitle = label
    end
  elseif label ~= nil then
    doc.meta.title = label
  else
    return nil
  end
  -- Quarto sets pagetitle from the file name before user filters run, so without this
  -- the browser tab would keep the file name.
  doc.meta.pagetitle = pandoc.utils.stringify(doc.meta.title)
  return doc
end
