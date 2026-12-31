# Independent check of the fixed-margin null in base R. Different algorithm (keyword trades between two records) and seed.
# Usage, from the repository folder: Rscript scripts/null_model_check.R
inc <- read.csv("bibliometrics/keyword_incidence.csv", stringsAsFactors = FALSE)
lab <- read.csv("bibliometrics/keyword_labels.csv", stringsAsFactors = FALSE); terms <- sort(unique(inc$term_code)); L0 <- split(match(inc$term_code, terms), factor(inc$record_code, levels = 1:223)); L0 <- L0[lengths(L0) > 0]
freq <- tabulate(unlist(L0), length(terms)); keep <- which(freq >= 5); s <- match(match(lab$term_code[lab$term == "self-regulated learning"], terms), keep); n <- length(L0)
stat <- function(L) { M <- matrix(0L, length(L), length(terms)); for (i in seq_along(L)) M[i, L[[i]]] <- 1L
  C <- crossprod(M[, keep]); diag(C) <- 0; c(srl_degree = sum(C[s, ] > 0), srl_strength = sum(C[s, ]), links = sum(C[upper.tri(C)] > 0)) }
trade <- function(L, k) { for (q in seq_len(k)) { ij <- sample.int(n, 2); a <- L[[ij[1]]]; b <- L[[ij[2]]]; ua <- setdiff(a, b); ub <- setdiff(b, a)
  if (length(ua) && length(ub)) { sh <- intersect(a, b); p <- c(ua, ub); p <- p[sample.int(length(p))]; L[[ij[1]]] <- c(sh, p[seq_along(ua)]); L[[ij[2]]] <- c(sh, p[-seq_along(ua)]) } }; L }
set.seed(372); B <- 5000; L <- trade(L0, 5 * n); out <- matrix(0, B, 3, dimnames = list(NULL, names(stat(L0))))
for (b in seq_len(B)) { L <- trade(L, n); out[b, ] <- stat(L) }
stopifnot(all(tabulate(unlist(L), length(terms)) == freq), all(lengths(L) == lengths(L0)))   # both margins preserved
res <- rbind(observed = stat(L0), null_mean = colMeans(out), apply(out, 2, quantile, c(.025, .975))); print(round(res, 4)); write.csv(res, "outputs/null_model_R.csv"); print(R.version.string)
