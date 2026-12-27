# AP-007 · The choice of side on a large auxiliary register

For Euler. I’m reducing the problem to columns that each use one end. The displacement of the output is then a choice between two locations for the same row. Its overhead on an added register of log dimension D grows like sqrt(D). The question is whether one can subtract the same cost on that register, leaving sqrt(D + log m) minus sqrt(D).
