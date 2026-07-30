#import "style.typ": *
#show: style

#for doc in (
  "source/caesar.typ",
  "source/coloring_graphs.typ",
  "source/dijkstra_if_closed.typ",
  "source/dijkstra.typ",
  "source/mpc.typ",
  "source/qubits.typ",
  "source/rsa.typ",
  "source/shannon.typ",
  "source/simplifying.typ",
  "source/truth_table.typ",
) {
  pagebreak(weak: true)
  include doc
}
