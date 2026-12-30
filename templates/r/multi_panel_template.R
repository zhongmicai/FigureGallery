# Reusable publication-style ggplot2 multi-panel template

library(ggplot2)
library(patchwork)

okabe_ito <- c(
  "#E69F00", "#56B4E9", "#009E73", "#F0E442",
  "#0072B2", "#D55E00", "#CC79A7", "#000000"
)

set.seed(42)
df <- data.frame(
  group = rep(c("A", "B", "C"), each = 30),
  value = c(rnorm(30, 0, 1), rnorm(30, 1, 1), rnorm(30, 2, 1))
)

p1 <- ggplot(df, aes(group, value, fill = group)) +
  geom_boxplot(outlier.shape = NA, alpha = 0.6, width = 0.7) +
  geom_jitter(width = 0.15, size = 1.2, alpha = 0.7) +
  scale_fill_manual(values = okabe_ito) +
  theme_classic(base_size = 8) +
  labs(x = "Group", y = "Measurement")

t <- data.frame(
  time = seq(0, 10, length.out = 100),
  response = sin(seq(0, 10, length.out = 100))
)

p2 <- ggplot(t, aes(time, response)) +
  geom_line(linewidth = 0.8, color = okabe_ito[5]) +
  theme_classic(base_size = 8) +
  labs(x = "Time", y = "Response")

combined <- p1 + p2 +
  plot_annotation(tag_levels = "A") &
  theme(plot.tag = element_text(face = "bold", size = 9))

ggsave("example_multi_panel.pdf", combined, width = 7.2, height = 3,
       units = "in", device = cairo_pdf)
ggsave("example_multi_panel.svg", combined, width = 7.2, height = 3,
       units = "in")
