## Day 9

### Something like a depth-limited search

* basically there's n bits of uncertainty, n cuts to make in the shortest path.
* making a cut does not necessarily reduce uncertainty.
* a cut is only useful if one of the states is eliminated.
* start with a heuristic for good first cuts.
* a good first cut made second is just as good.
* any time there is a good first cut we loop
* if no good first cuts are found, start with two cut pairs
  * whichever cut pair has eliminated the most states, start searches from there
  *

* you have a board with n binary decisions left to make d = (d_1, d_2, d_3..., d_n)
* try all n possibility branches.
  * If decision d_i has only one valid branch
      * replace the board with the valid state
      * n = n - 1
      * rotate d so that it starts with d_i+1
      * start over
* (none of the n possibility pairs has only one valid branch)
* you have a set of boards with n binary decisions left to make
* 
* try all n(n-1)/2 2-cut possibilities
    * option a: All cuts in a helpful cut pair are counted,
    * we just 