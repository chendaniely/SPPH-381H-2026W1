-- Turn GitHub alert blockquotes into Quarto callouts.
--
-- The notes prompt asks for warning boxes written as GitHub alerts:
--
--   > [!WARNING]
--   >
--   > Deleting a codespace deletes everything in it that isn't pushed.
--
-- GitHub renders these natively, but Quarto 1.11.6 shows the `[!WARNING]` marker as
-- literal text. This filter drops the marker and returns a `.callout-warning` div (and the
-- same for NOTE, TIP, IMPORTANT and CAUTION). User filters run before Quarto's own, so the
-- div becomes a callout. Any other blockquote is left alone.

local TYPES = {
  NOTE = "note", TIP = "tip", IMPORTANT = "important", WARNING = "warning", CAUTION = "caution",
}

local BREAKS = { SoftBreak = true, LineBreak = true, Space = true }

function BlockQuote(el)
  local first = el.content[1]
  if first == nil or (first.t ~= "Para" and first.t ~= "Plain") then
    return nil
  end
  local marker = first.content[1]
  if marker == nil or marker.t ~= "Str" then
    return nil
  end
  local kind = TYPES[marker.text:match("^%[!(%u+)%]$") or ""]
  if kind == nil then
    return nil
  end
  -- The marker, and the line break after it when the text follows on the next line.
  local rest = pandoc.List(first.content)
  rest:remove(1)
  if #rest > 0 and BREAKS[rest[1].t] then
    rest:remove(1)
  end
  local blocks = pandoc.List(el.content)
  if #rest > 0 then
    blocks[1] = pandoc.Para(rest)
  else
    blocks:remove(1)
  end
  return pandoc.Div(blocks, pandoc.Attr("", { "callout-" .. kind }))
end
