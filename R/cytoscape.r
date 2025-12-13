#!/usr/bin/env Rscript
options(repos = "https://cloud.r-project.org/")
if (!requireNamespace("BiocManager", quietly = TRUE))
    install.packages("BiocManager")
#BiocManager::install("RCy3")


library(RCy3)

nods_path = "nodes_math.csv"
edges_path = "edges_math.csv"
nodes <- data.frame(read.csv(nods_path))
edges <- data.frame(read.csv(edges_path))



createNetworkFromDataFrames(nodes, edges)
importVisualStyles("stylesheet.xml")

setVisualStyle("math")


layoutNetwork("preset")

exportImage("cytoscape_network", type="PDF", height=8.27, width=11.69, units="in")