# RK-2 track B PREREG_AMEND3: witness certification precision (written after observing an uncertified-ball failure)

PREREG 62a6aadd, AMEND1 447770f8, AMEND2 ca6f2e95 stay binding. conjecture1_proved = False.

Observed (D2 run, out/witness/, ~14:25): for all 11 E members with a float crossing <= 2.5, every Arb certification at prec 512 of
the N = 128 minimiser returned a quotient ball [+/- ~2e36] (certified = False). The cause is the copied wcert.arch_integral: the
Clenshaw sum of the degree-254 polynomial loses all bits at prec 512 (W1's own EP5 object gives the same ball, so it is not the
datum registration). At prec 1024 the same g gives Q/||g||^2 = -4.964212571e-4 for EP5 at L = 1.514531 (a development check).
A ball of radius 2e36 is NOT a certificate of either sign, so nothing was decided by the failed run.

Change: D2 certifies at prec 1024 (instead of 512). Everything else (scan, N, bisection, the +0.005 tries, the 2.5 cap) is unchanged.
The 5 extension members with no float crossing <= 2.5 at N = 64 (D = -88, -91, -115, -148, -187) stay without windows (P3 miss, OPEN).
