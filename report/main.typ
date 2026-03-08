#set page(paper: "a4")
#set heading(numbering: "1.1")
#set text(
  font: "New Computer Modern",
  size: 11pt,
)
#set par(justify: true, first-line-indent: (amount: 12pt, all: true))
#let p = par.with(first-line-indent: 0pt)
#set list(indent: 10pt)
#set figure(placement: auto)


#include("Cover/cover.typ")

#counter(page).update(1)
#set page(numbering: "1")
