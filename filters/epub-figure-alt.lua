-- EPUB is strict XHTML, where only images may carry an alt attribute.
-- Quarto also copies each figure's fig-alt onto the box that wraps the
-- figure, which epubcheck rejects (RSC-005). Drop it there; the image
-- inside keeps its alt text.

local function drop_alt(el)
  if el.attributes["alt"] then
    el.attributes["alt"] = nil
    return el
  end
end

return {
  { Div = drop_alt, Figure = drop_alt },
}
