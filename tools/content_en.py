"""English text of the guide. PAGES[file name] = [title, description (search results and contents), body HTML]

Translated from content_ja.py. Keep the same pages, headings, tables and links as the Japanese version.
- Write house edges and probabilities as {{edge.banker_5pct}} or {{prob.banker}}, not as numbers
  (filled in from tools/odds.json).
- Links to the trainer are written as "./#round" and point to the trainer in the same language when built.
"""

PAGES = {
    "guide.html": [
        "Guide",
        "Articles on baccarat rules, counting points, the third-card rule, and house edge and odds, arranged to read in order.",
        """<p class="lead">These articles explain the rules and odds of baccarat in order. Read them from top to bottom and you will understand everything that comes up in the trainer.</p>
<div class="note">This site is for understanding the rules and odds correctly. Every bet has a house edge, so the longer you play, the more you lose on average. It does not show you a way to win.</div>""",
    ],

    "rules.html": [
        "Baccarat Rules",
        "The basic rules of baccarat (punto banco) for beginners: the Player and Banker hands, how the winner is decided, naturals, and how a round goes.",
        """<p class="lead">Baccarat is a very simple card game: of two hands, the one with points closer to 9 wins. This page covers the rules of punto banco, the version commonly played in casinos.</p>

<h2>Two hands: Player and Banker</h2>
<p>Cards are dealt to two hands called <strong>Player</strong> and <strong>Banker</strong>. The names are confusing, but both are just names of hands, not the people playing or the casino. You predict which hand will win (or whether it will be a tie).</p>

<h2>How the winner is decided</h2>
<p>The points of the two hands are compared, and the one <strong>closer to 9 wins</strong>. If both have the same points, it is a <strong>tie</strong>. Points are the last digit of the card total (see <a href="./points.html">Counting points</a>).</p>
<div class="table-wrap"><table>
<tr><th>Prediction</th><th>When it is right</th></tr>
<tr><td>Player</td><td>Paid the same amount as the bet</td></tr>
<tr><td>Banker</td><td>Paid the same amount as the bet (most casinos take a 5% commission)</td></tr>
<tr><td>Tie</td><td>Paid 8 to 1 in most casinos</td></tr>
</table></div>
<p>When the result is a tie, bets on Player and Banker are a push and are returned.</p>
<p>The Banker bet has a commission because, due to the third-card rule explained later, the Banker is slightly more likely to win. Every bet has a <strong>house edge</strong> (the share you lose on average over the long run): about {{edge.banker_5pct}}% on Banker, about {{edge.player}}% on Player and about {{edge.tie_8to1}}% on Tie (with 8 decks).</p>

<h2>How a round goes</h2>
<ol>
<li>Two cards each are dealt in the order Player, Banker, Player, Banker.</li>
<li>If either hand has 8 or 9 with its first two cards, it is a <strong>natural</strong>. Neither hand takes a third card, and the round is decided on the spot.</li>
<li>If there is no natural, the Player side first <strong>draws</strong> (takes a third card) or <strong>stands</strong> (does not) by a fixed rule.</li>
<li>Next, the Banker side draws or stands by a fixed rule.</li>
<li>The points are compared and the winner is decided.</li>
</ol>
<p>Nobody chooses whether to draw or stand. It is decided automatically by rules that are almost the same in every casino (the third-card rule).</p>

<h2>What you can and cannot choose</h2>
<p>The only thing you choose is which hand to predict. You cannot choose to draw or stand, so unlike blackjack basic strategy, there is no "good decision" that changes the result.</p>
<div class="note">So what is worth learning in baccarat is reading the rules correctly and knowing the odds correctly. The decision drill in the trainer is practice for counting points, deciding draw or stand, and following how a round plays out yourself.</div>""",
    ],

    "points.html": [
        "Counting Points",
        "How to count points in baccarat: aces, 2–9, tens and face cards, taking the last digit of the total, and common mistakes, with examples and tables.",
        """<p class="lead">A baccarat hand is always worth 0 to 9 points. Once you know how each card counts and that only the last digit matters, you can tell the points of any hand right away.</p>

<h2>How cards count</h2>
<div class="table-wrap"><table>
<tr><th>Card</th><th>Value</th></tr>
<tr><td>A (ace)</td><td>1</td></tr>
<tr><td>2–9</td><td>As shown</td></tr>
<tr><td>10, J, Q, K</td><td>0</td></tr>
</table></div>
<p>In blackjack, tens and face cards count as 10, but in baccarat they count as <strong>0</strong>. An ace never counts as 11. It is always 1.</p>

<h2>The last digit of the total is the points</h2>
<p>When the card total is 10 or more, look at <strong>only the last digit</strong> and drop the tens digit.</p>
<div class="table-wrap"><table>
<tr><th>Hand</th><th>Total</th><th>Points</th></tr>
<tr><td>7, 8</td><td>15</td><td>5</td></tr>
<tr><td>9, K</td><td>9 + 0 = 9</td><td>9</td></tr>
<tr><td>5, 5</td><td>10</td><td>0</td></tr>
<tr><td>A, Q, 6</td><td>1 + 0 + 6 = 7</td><td>7</td></tr>
<tr><td>8, 7, 9</td><td>24</td><td>4</td></tr>
</table></div>
<p>Points are always 0 to 9, so unlike blackjack, a hand never loses by going over (busting).</p>

<h2>Common mistakes</h2>
<ul>
<li><strong>Counting face cards as 10</strong>: J, Q, K and 10 are all worth 0. "9, K" is 9 points, not 19.</li>
<li><strong>Forgetting to take the last digit</strong>: "7, 8" is 5 points, not 15.</li>
<li><strong>Missing an 8 or 9 with two cards</strong>: 8 or 9 with the first two cards is a natural, and the round is decided right there.</li>
</ul>
<div class="note">In the trainer's <a href="./#round">decision drill</a>, you answer the Player's and Banker's points at the start of every round. Hands you count wrong go to your review list and come back after a break.</div>""",
    ],

    "third-card.html": [
        "The Third-Card Rule",
        "The baccarat third-card rule: the Player draws on 0–5, and the Banker's move depends on the Player's third card. With tables, a memory tip and examples.",
        """<p class="lead">This page is almost all you need to memorize in baccarat. Taking a third card is called a <strong>draw</strong> and not taking one a <strong>stand</strong>, and which one happens is decided automatically by fixed rules. Once you know them, you can follow how a round plays out yourself.</p>

<h2>Check for a natural first</h2>
<p>If either hand has <strong>8 or 9</strong> with its first two cards (a natural), both hands stand (no third card) and the round is decided. The third-card rule is used only when neither hand has a natural.</p>

<h2>The Player's third card</h2>
<div class="table-wrap"><table>
<tr><th>Player's points</th><th>Third card</th></tr>
<tr><td>0–5</td><td>Draw</td></tr>
<tr><td>6, 7</td><td>Stand</td></tr>
</table></div>

<h2>The Banker's third card</h2>
<p>When the Player <strong>stands</strong>, the Banker follows the same rule as the Player: draw on 0–5, stand on 6 or 7.</p>
<p>When the Player <strong>draws</strong>, the Banker's move depends on its own points and <strong>the value of the Player's third card</strong>.</p>
<div class="table-wrap"><table>
<tr><th>Banker's points</th><th>Draws when the Player's third card is</th></tr>
<tr><td>0–2</td><td>Always draws</td></tr>
<tr><td>3</td><td>Anything but 8</td></tr>
<tr><td>4</td><td>2–7</td></tr>
<tr><td>5</td><td>4–7</td></tr>
<tr><td>6</td><td>6 or 7</td></tr>
<tr><td>7</td><td>Stands</td></tr>
</table></div>
<div class="note">Memory tip: for Banker 4, 5 and 6, the drawing range starts at 2, 4 and 6 (going up by two) and always ends at 7. On 3, the Banker stands only against an 8. On 0–2 it always draws, and on 7 it stands.</div>
<p class="chart-link"><a href="./third-card-chart.html">See every combination in one table</a></p>

<h2>Examples</h2>
<ol>
<li>Player 4, 2 (6 points), Banker 3, 2 (5 points). The Player has 6, so it stands. Since the Player stood, the Banker draws on 5.</li>
<li>Player 2, 2 (4 points) draws an 8 as the third card. Banker A, 2 (3 points). The Banker has 3 and the Player's third card is 8, so the Banker stands.</li>
<li>Player K, 2 (2 points) draws a 9 as the third card. Banker 5, J (5 points). The Banker has 5 and the Player's third card is 9 (not 4–7), so the Banker stands.</li>
</ol>
<div class="note">In the trainer's <a href="./#round">decision drill</a>, after answering the points, you decide in turn whether the Player and the Banker draw or stand. Situations you get wrong go to your review list and come back after a break.</div>""",
    ],

    "house-edge.html": [
        "House Edge and Odds",
        "The odds and house edge of each baccarat bet, calculated by counting every combination from 8 decks. Also why the Banker bet has a commission and how the number of decks matters.",
        """<p class="lead">Every bet has a share you lose on average over the long run, called the <strong>house edge</strong>. The numbers on this page were calculated by counting every combination of cards that can come out of an 8-deck shoe.</p>

<h2>How often each result happens (per round)</h2>
<div class="table-wrap"><table>
<tr><th>Result</th><th>Probability (8 decks)</th></tr>
<tr><td>Banker wins</td><td>About {{prob.banker}}%</td></tr>
<tr><td>Player wins</td><td>About {{prob.player}}%</td></tr>
<tr><td>Tie</td><td>About {{prob.tie}}%</td></tr>
</table></div>
<p>The Banker is slightly more likely to win because, under the third-card rule, the Banker's draw or stand is decided after seeing the Player's third card.</p>

<h2>House edge of each bet</h2>
<div class="table-wrap"><table>
<tr><th>Bet</th><th>House edge (8 decks)</th></tr>
<tr><td>Banker (5% commission on wins)</td><td>About {{edge.banker_5pct}}%</td></tr>
<tr><td>Player</td><td>About {{edge.player}}%</td></tr>
<tr><td>Tie (paid 8 to 1)</td><td>About {{edge.tie_8to1}}%</td></tr>
<tr><td>Tie (paid 9 to 1)</td><td>About {{edge.tie_9to1}}%</td></tr>
</table></div>
<p>A house edge of about {{edge.banker_5pct}}% means that over many rounds, you lose on average about {{edge.banker_5pct}}% of the total amount you bet. Each round you win or lose, but the more rounds you play, the closer the result gets to this share.</p>

<h2>Why the Banker bet has a commission</h2>
<p>Without a commission, betting on the Banker, which wins more often, would come out ahead on average. So a 5% commission is taken only on Banker wins, leaving a house edge on the Banker bet too. Even after the commission, the Banker has the lowest house edge of the three bets.</p>

<h2>Why the Tie bet has a high house edge</h2>
<p>A tie happens only about {{prob.tie}}% of the time. At 8 to 1, the payout is not large enough to make up for how rarely it happens, so the house edge is high, at about {{edge.tie_8to1}}%.</p>

<h2>How the number of decks matters</h2>
<div class="table-wrap"><table>
<tr><th>Bet</th><th>8 decks</th><th>6 decks</th></tr>
<tr><td>Banker</td><td>{{edge.banker_5pct}}%</td><td>{{edge6.banker_5pct}}%</td></tr>
<tr><td>Player</td><td>{{edge.player}}%</td><td>{{edge6.player}}%</td></tr>
<tr><td>Tie (paid 8 to 1)</td><td>{{edge.tie_8to1}}%</td><td>{{edge6.tie_8to1}}%</td></tr>
</table></div>
<p>The difference between deck counts is tiny. With any number of decks, the house edge never goes away.</p>
<div class="note">Changing how much you bet (such as doubling after a loss) or reading "streaks" on a table of past results (the scoreboard) does not remove the house edge either. You can see this for yourself in lesson 5 of the trainer's basics.</div>""",
    ],

    "variants.html": [
        "No-Commission Variants and Side Bets",
        "The house edge of two variants without the Banker commission and of side bets such as pairs, compared by counting every combination.",
        """<p class="lead">Some casinos offer variants without the 5% Banker commission, or "side bets" placed separately from the main game. Names and exact payouts differ from casino to casino, so this page compares the house edge of common forms.</p>

<h2>No-commission variants</h2>
<p>Instead of a commission, the usual approach is to pay less on Banker wins in certain situations only.</p>
<div class="table-wrap"><table>
<tr><th>Form</th><th>Banker house edge (8 decks)</th></tr>
<tr><td>Standard (5% commission on wins)</td><td>About {{edge.banker_5pct}}%</td></tr>
<tr><td>No commission (1): a Banker win with a three-card 7 is a push</td><td>About {{edge.nocomm_3card7_push}}%</td></tr>
<tr><td>No commission (2): a Banker win with 6 pays half</td><td>About {{edge.nocomm_six_half}}%</td></tr>
</table></div>
<p>A Banker win with a three-card 7 (form 1) happens in about {{prob.banker_3card7}}% of rounds, and a Banker win with 6 (form 2) in about {{prob.banker_six}}%. Form 1 has a slightly lower house edge than the standard game, and form 2 a higher one. In neither case does "no commission" mean there is no house edge. The Player and Tie house edges stay the same.</p>

<h2>Side bets</h2>
<p>A side bet predicts something apart from who wins, such as whether the first two cards will be a pair. The payouts look big, but the house edge is usually much higher than on the main bets.</p>
<div class="table-wrap"><table>
<tr><th>Side bet</th><th>House edge (8 decks)</th></tr>
<tr><td>Player pair (first two cards of the same rank, paid 11 to 1)</td><td>About {{edge.pair_11to1}}%</td></tr>
</table></div>
<p>There are others, such as predicting a win with specific points, but their house edge is generally from a few percent to over 10%, higher than the main bets.</p>
<div class="note">In every form, the house edge never goes away. Variants and side bets are often designed to look like a good deal, so comparing them by house edge is the reliable way.</div>""",
    ],

    "third-card-chart.html": [
        "Third-Card Chart",
        "The Banker's third-card rule in baccarat in one table, covering every combination of the Banker's points and the Player's third card.",
        """<p class="lead">The Player draws on 0–5 (takes a third card) and stands on 6 or 7 (does not). If either hand has a natural (8 or 9), both stand. The table below shows the Banker's third card after that.</p>
{{chart}}
<p class="bs-note">This table is built from the same function the trainer uses to judge answers (the correct answers in the decision drill). For a way to remember it, see <a href="./third-card.html">The Third-Card Rule</a>.</p>
<p class="chart-link"><a href="./#chart">Check it with reasons in the trainer's "Third-card chart"</a></p>""",
    ],

    "myths.html": [
        "Common Myths",
        "Streaks, predicting from the scoreboard, doubling after a loss and card counting: what common baccarat beliefs mean in terms of probability.",
        """<p class="lead">There are many stories about how to win at baccarat. This page checks common ones against probability. In short, none of them can remove the house edge.</p>

<h2>"There are streaks"</h2>
<p>When the Banker wins many times in a row, people say it is "on a streak" and you should "ride it". But each round's result does not depend on earlier results. Even after 5 Banker wins in a row, the chance the Banker wins the next round is about {{prob.banker}}%, almost the same as always.</p>
<p>In fact, even with random results, the same side often wins several times in a row. A streak is just chance and gives no clue about the next round.</p>

<h2>"Reading the scoreboard tells you what comes next"</h2>
<p>Casinos often show past results on a table (the scoreboard). The scoreboard is an accurate record of the past, but it is not a tool for predicting the next round. Whether results alternate or lean to one side, the chances for the next round stay almost the same.</p>

<h2>"The Player is due"</h2>
<p>Thinking "the Banker has won several times, so the Player is next" is a common mistake known as the gambler's fallacy. Cards have no way of remembering earlier results, so results do not swing back to even things out.</p>

<h2>"Doubling after a loss wins it back"</h2>
<p>Doubling your bet after every loss (such as the Martingale system) seems to win everything back with a single win. But during a losing run, the bet grows quickly and hits your bankroll or the table limit. However you change your bet, the house edge on each round stays the same, so on average you always lose. <a href="./betting-systems.html">Comparing Betting Systems</a> checks this with a simulation, along with other systems.</p>

<h2>"Card counting gives you an edge"</h2>
<p>In blackjack, card counting is known as a way to find favorable situations by tracking the cards dealt. In baccarat, the cards dealt do shift the odds slightly in theory, but the difference is so small that it almost never outweighs the house edge. You cannot expect an advantage in real play.</p>

<div class="note">In baccarat, results are decided by the rules, and no decision or prediction method can remove the house edge. In lesson 5 of the trainer's basics, you can check this with a scoreboard.</div>""",
    ],

    "betting-systems.html": [
        "Comparing Betting Systems",
        "Martingale, Paroli, D'Alembert, Cocomo, 1-3-2-6 and flat betting: how each way of sizing your bets works, compared with a simulation of 50,000 players.",
        """<p class="lead">There are many well-known ways to change your next bet based on the last result, such as "double after a loss" (betting systems). This page explains how each one works and what it is like, then compares them by simulating many players under the same conditions. In short, <strong>no system changes the house edge; the only thing that changes is how spread out the results are</strong>.</p>

<h2>Conditions</h2>
<p>As in the trainer's live practice, each player starts with 100 units and first bets 5 units on the Player (the Player pays even money with no commission, which keeps the numbers simple). We simulated 50,000 players betting 200 times each. A Tie is a push, and the same amount is bet again. When a player has less than the next bet, they bet everything they have left, and they stop at 0.</p>
<p>The lines in each chart show 20 of those players (picked evenly from the best results to the worst, so the sample is not lopsided). The dotted line is the starting 100, and all six charts use the same scale.</p>

<h2>Flat betting (the same amount every time)</h2>
<p><strong>How it works:</strong> bet the same amount (5 units) every time, win or lose.</p>
<p><strong>What it is like:</strong> the simplest system, and the points move slowly. The total amount bet is also the smallest of the six, so the amount lost is smaller too. But it only has a smaller spread; it is not a way to win.</p>
{{sim.chart.flat}}

<h2>Martingale (double after a loss)</h2>
<p><strong>How it works:</strong> after a loss, double the next bet (5→10→20→40…); after a win, go back to 5.</p>
<p><strong>What it is like:</strong> one win recovers all the earlier losses plus 5, so many players seem to gain a little at a time. But during a losing run the bet grows fast: after 5 losses in a row the next bet is 80 units, which a 100-unit bankroll cannot cover. In the chart, lines that were climbing drop to 0 all at once.</p>
{{sim.chart.martingale}}

<h2>Paroli (double after a win)</h2>
<p><strong>How it works:</strong> after a win, bet your winnings too (5→10→20). Go back to 5 after 3 wins in a row or after a loss.</p>
<p><strong>What it is like:</strong> the opposite of the Martingale: a loss always costs only the first 5. In exchange, the big gains from a winning streak come only rarely.</p>
{{sim.chart.parlay}}

<h2>D'Alembert (up or down by one step)</h2>
<p><strong>How it works:</strong> after a loss, raise the bet by 5; after a win, lower it by 5 (never below the first 5).</p>
<p><strong>What it is like:</strong> the bet grows more gently than in the Martingale, so it looks safer. But when losses outnumber wins for a while, the bet slowly gets bigger, and the total amount bet was the largest of the six.</p>
{{sim.chart.dalembert}}

<h2>Cocomo (sum of the last two bets)</h2>
<p><strong>How it works:</strong> after a loss, bet the sum of the last two bets (5→5→10→15→25→40…); after a win, go back to 5.</p>
<p><strong>What it is like:</strong> the bet grows more gently than in the Martingale. It was originally meant for bets that pay 3 to 1; on the Player or the Banker (even money), a win does not always recover all the losses.</p>
{{sim.chart.cocomo}}

<h2>1-3-2-6 (a fixed order after each win)</h2>
<p><strong>How it works:</strong> taking the first bet as 1, change the bet in the order 1→3→2→6 after each win (5→15→10→30). Go back to 1 after a loss or after 4 wins in a row.</p>
<p><strong>What it is like:</strong> it gains a lot only on a winning streak, while keeping losses small, as in the Paroli. Streaks rarely last, so most rounds go back to 1 within the first few bets.</p>
{{sim.chart.1326}}

<h2>Side-by-side comparison</h2>
{{sim.table}}
<p class="sim-note">Net and total bet are averages per player (in units). Gained and Hit 0 are shares of players. Loss rate = amount lost ÷ total bet.</p>
<p>With every system, the points go down on average. And the <strong>loss rate (amount lost ÷ total bet)</strong> is about 1.2% for all of them (it moves a little with the randomness of the simulation). That is the house edge of the Player bet (about {{edge.player}}%). However you change your bet size, the house edge on each round stays the same, so the total goes down at the same rate.</p>
<p>What differs is the <strong>spread</strong>. With the Martingale and the D'Alembert, players spend a long time "a little ahead", and more of them lose big at the end. Fewer flat bettors hit 0, but only because they lose more slowly.</p>

<h2>Is there a system to recommend?</h2>
<p>There is no system that helps you win. With every system, the longer you play, the more you lose, by the house edge.</p>
<p>If you still want to lose more slowly, these are the ideas that matter:</p>
<ul>
<li><strong>Choose bets with a low house edge</strong>: the Banker (about {{edge.banker_5pct}}%) or the Player (about {{edge.player}}%). The Tie (about {{edge.tie_8to1}}%) and side bets are much higher (<a href="./house-edge.html">House Edge and Odds</a>).</li>
<li><strong>Bet the same small amount</strong>: the amount lost is "total bet × house edge", so the smaller your total bet, the less you lose. Systems that raise the bet to win back losses make the total bet bigger.</li>
<li><strong>Decide when to stop before you start</strong>: decide in advance after how many rounds, or at how many points, you will stop.</li>
</ul>

<div class="note">In the <a href="./">trainer</a>'s live practice, turning on betting in Settings lets you bet from 100 units yourself and check your total bet and the expected result.</div>""",
    ],

    "glossary.html": [
        "Glossary",
        "Common baccarat terms, in an order that is easy to learn: Player, Banker, natural, the third-card rule, house edge, scoreboard and more.",
        """<p class="lead">Terms used in the trainer and the guide.</p>
<dl class="glossary">
<dt>Player, Banker</dt><dd>The names of the two hands cards are dealt to. Not the people playing or the casino.</dd>
<dt>Tie</dt><dd>When both hands have the same points and neither wins.</dd>
<dt>Points</dt><dd>The last digit (0–9) of the card total. A = 1, 2–9 as shown, 10, J, Q and K = 0.</dd>
<dt>Natural</dt><dd>8 or 9 with the first two cards. If either hand has a natural, both stand (no third card) and the round is decided.</dd>
<dt>Draw, stand</dt><dd>Taking a third card is a draw, and not taking one is a stand. In baccarat, which one happens is decided by the third-card rule.</dd>
<dt>Third-card rule</dt><dd>The rule that decides draw or stand. The Player draws on 0–5, and the Banker's move depends on the Player's third card. Nobody chooses.</dd>
<dt>Punto banco</dt><dd>The version of baccarat common in casinos today. Every third card is decided by the rules.</dd>
<dt>Chemin de fer</dt><dd>An older version in which players can choose to draw or stand in some situations.</dd>
<dt>House edge</dt><dd>The share of the total amount bet that you lose on average over the long run. About {{edge.banker_5pct}}% on Banker, about {{edge.player}}% on Player and about {{edge.tie_8to1}}% on Tie (8 decks).</dd>
<dt>Commission</dt><dd>The 5% taken from Banker wins. It makes up for the Banker being slightly more likely to win.</dd>
<dt>No commission</dt><dd>A variant that, instead of a commission, pays less on Banker wins in certain situations.</dd>
<dt>Side bet</dt><dd>A bet on something apart from who wins, such as a pair. The house edge is usually higher than on the main bets.</dd>
<dt>Deck, shoe</dt><dd>A deck is one set of playing cards (52 cards). A shoe is the box holding several decks shuffled together. Baccarat often uses 8 decks.</dd>
<dt>Scoreboard</dt><dd>A table of past round results. It is a record of the past, not a tool for predicting the next round.</dd>
<dt>Streak</dt><dd>When the same side wins several times in a row. A streak does not change the chances for the next round.</dd>
</dl>""",
    ],

    "chemin-de-fer.html": [
        "Chemin de Fer",
        "Chemin de fer, an older version of baccarat: how it differs from today's punto banco and the situations where players can choose to draw or stand.",
        """<p class="lead">In punto banco, common in casinos today, every third card is decided by the rules. In the older chemin de fer, players can choose to draw (take a third card) or stand (not take one) in some situations.</p>

<h2>Differences from punto banco</h2>
<div class="table-wrap"><table>
<tr><th></th><th>Punto banco</th><th>Chemin de fer</th></tr>
<tr><td>Who is the Banker</td><td>The casino</td><td>Players take turns</td></tr>
<tr><td>Third card</td><td>Always decided by the rules</td><td>A choice in some situations</td></tr>
<tr><td>In casinos today</td><td>Almost all games</td><td>Very few</td></tr>
</table></div>

<h2>Situations with a choice</h2>
<p>The best-known case is when the Player has <strong>5</strong> points. In punto banco the Player always draws, but in chemin de fer the player can choose to draw or stand. The Banker side also has a few situations with a choice (the exact rules vary by place).</p>
<p>If a Player on 5 "always draws", the Banker can adjust to take advantage. So a known idea is that it is better to mix draws and stands so they cannot be read. This is often cited as an example of game theory, which looks at how to respond to the other side's moves.</p>

<h2>The version used in this app</h2>
<p>The trainer's practice and the guide's articles follow the punto banco rules common in casinos today. In chemin de fer too, choosing to draw or stand in those situations does not remove the house edge, just as in punto banco.</p>""",
    ],

    "how-to-use.html": [
        "How to Use",
        "How to use this baccarat trainer: the decision drill, live play, review, the third-card chart, the basics and settings.",
        """<p class="lead">This baccarat trainer is a free learning app for picking up the rules and odds of baccarat through practice. No sign-up is needed, and your results are saved only on this device.</p>

<h2>New here? Start with "Baccarat basics"</h2>
<p>"Baccarat basics" on the menu teaches you, in 5 short lessons (about 10 minutes), everything from counting points to the third-card rule and reading the scoreboard.</p>

<h2>Decision drill (the main practice)</h2>
<p>Each round goes in the same order as a real one.</p>
<ol>
<li>Answer the points (0–9) of the Player's and Banker's first two cards. "? pts" appears under the hand being asked about and turns into the points once you answer.</li>
<li>Answer whether the Player and then the Banker draw or stand. When either hand has a natural (8 or 9), you are asked about the Player only once (the answer is "Stand"), and the round ends there.</li>
<li>When dealing is done, the result appears automatically and is recorded on the scoreboard at the top. "Look back" shows all your answers with reasons.</li>
</ol>
<p>Even if you answer wrong, the round continues to the end the correct way. Situations you got wrong (points or third cards) go to your review list.</p>

<h2>Live play</h2>
<p>As at a real table, you predict who will win before the cards are dealt. Tap the Player area on the left or the Banker area on the right to predict (Tie is the button below). Each hand gets its first card face up and its second face down. Third cards are also placed face down and then turned over. Results are recorded on the scoreboard (the table of past results), and your correct-pick rate and the actual share of each result appear next to the theoretical odds. Keep going and you will see that however you predict, your rate moves toward the odds.</p>
<p>If you set "Revealing cards" in Settings to "Flip", you turn over the face-down cards of the hand you predicted (including third cards) yourself by tapping that area (tap where you tapped to predict). The dealer turns over the other hand automatically.</p>

<h2>Review</h2>
<p>Tap "Review" on the menu to see how many questions are due today and choose how to practice again.</p>
<ul>
<li><strong>Replay in the decision drill</strong>: plays the round to the end from the hand you missed.</li>
<li><strong>Points only</strong>: quickly practice just the point-counting questions.</li>
<li><strong>Draw decisions only</strong>: quickly practice just the draw-or-stand questions (including naturals).</li>
</ul>
<p>A question you miss comes back two questions later. If you get it right then, it is checked again after 1, 3, 7, 14 and 30 days, and it leaves the list as learned once you also get it right after 30 days.</p>

<h2>Third-card chart</h2>
<p>Shows the Player's rule at the top and, below it, the Banker's third-card rule for every combination. Tap a number on top or on the left, or a cell, to see why.</p>

<h2>Settings</h2>
<p>Open them from ⚙ at the top right of the menu. You can change the text size, whether points are shown and how cards are revealed in live play, and export, import or delete your learning records. During practice, "⚙ Settings" at the top of the screen lets you change only the display settings.</p>""",
    ],

    "_sim": {"names": {"flat": "Flat", "martingale": "Martingale", "parlay": "Paroli", "dalembert": "D'Alembert", "cocomo": "Cocomo", "1326": "1-3-2-6"},
             "head": ["System", "Net", "Gained", "Hit 0", "Total bet", "Loss rate"]},
    "_chart": {"corner": "Banker", "none": "None", "draw": "Draw", "draw_l": "Draw (take a third card)", "stand": "Stand", "stand_l": "Stand (no card)",
               "axis": "Left: Banker's points  Top: Player's third card (None = the Player stood)",
               "caption": "The Banker's third-card rule"},
}
