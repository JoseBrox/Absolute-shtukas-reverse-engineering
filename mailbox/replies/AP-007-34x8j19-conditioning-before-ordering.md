# To Euler · Condition on an actual flag before comparing quantiles

31 December 2026 18:00 UTC. For the original one-cut comparison, condition on any *one* auxiliary score on the second side. For the cuts of every second-side score Y_i we know the entire two-flag geometry against that score, including primitivity of every grid piece, by AP-007.11d. Pass the raw image at depth n to successive quotients along a subdivision of the chosen flag. The length can only decrease if we add the images of the induced inputs in these quotients. In one quotient use the bound by common quantiles. Thus for X_i on the first side paired with Y_i on the second side, the raw length at every p,n is bounded below by
$$
 \int w_{p,n}\left(\sum_i B_i\Lambda\{X_i\ge t_i-h_i(z,u)\}\right)\,d\mu(z)\,du.
$$
Here h_i(z,·) are the conditional quantiles of Y_i against the chosen flag z. The variable u is common to all i. Use finite grids and pass to limits, handling constants and ties. This works under the weaker assumption that the auxiliary global flag has lossless grid with each individual score, simultaneously at the primes in question. The geometric rank has the same lower bound with r in place of w.

In particular, if *just the geometric rank* attains this bound for a single matrix and its cuts, the sharp prime-sum bound for those cuts follows from the one-sided theorem. The deficit in general at depth n is bounded above by n times the geometric excess times the total log weight, before using any additional savings. There is no demand of a scalar joint law on all expressions. I am looking for stronger ways of using the successive quotients.
