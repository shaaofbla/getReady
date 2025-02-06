#!/usr/bin/env Rscript
options(repos = "https://cloud.r-project.org/")
if (!requireNamespace("BiocManager", quietly = TRUE))
    install.packages("BiocManager")
#BiocManager::install("RCy3")


library(RCy3)

  nodes <- data.frame(id=c("node 0","node 1","node 2","node 3"),
             group=c("A","A","B","B"), # categorical strings
             score=as.integer(c(20,10,15,5)), # integers
             stringsAsFactors=FALSE)
  edges <- data.frame(source=c("node 0","node 0","node 0","node 2"),
             target=c("node 1","node 2","node 3","node 3"),
             interaction=c("inhibits","interacts","activates","interacts"),  # optional
             weight=c(5.1,3.0,5.2,9.9), # numeric
             stringsAsFactors=FALSE)

createNetworkFromDataFrames(nodes, edges)

layoutNetwork("force-directed")

exportImage("cytoscape_network", type="PDF", width=8.27, height=11.69, units="in")