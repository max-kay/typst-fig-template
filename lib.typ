#let load_figure(
  name,
  dir: "generated",
  img_width: auto,
  fig_placement: none,
  fig_kind: auto,
  caption: none,
  ..img_args
) = {
  let img_path = dir + "/" + name + ".svg"
  let txt_path = dir + "/" + name + ".txt"

  let fig_caption = if caption != none {
    caption
  } else {
    eval(read(txt_path), mode: "markup")
  }
  figure(
    image(img_path, width: img_width, ..img_args),
    caption: fig_caption,
    placement: fig_placement,
    kind: fig_kind,
  )
}
