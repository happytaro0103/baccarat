"""解説ガイドのスペイン語の本文。

content_ja.py・content_en.py と同じページ・見出し・表・リンク。
- 控除率・確率は {{edge.banker_5pct}}・{{prob.banker}} のように書く（tools/odds.json の数字が入る）。
- トレーナーへのリンク（./#round など）は、生成時に同じ言語のトレーナーへのリンクになる。
"""

PAGES = {
    "guide.html": [
        "Guía",
        "Artículos sobre las reglas del baccarat, cómo contar los puntos, la regla de la tercera carta, y la ventaja de la casa y las probabilidades, para leer en orden.",
        """<p class="lead">Estos artículos explican en orden las reglas y las probabilidades del baccarat. Si los lees de arriba abajo, entenderás todo lo que aparece en el entrenador.</p>
<div class="note">Este sitio sirve para entender correctamente las reglas y las probabilidades. Toda apuesta tiene ventaja de la casa, así que cuanto más juegas, más pierdes en promedio. No enseña ninguna forma de ganar.</div>""",
    ],

    "rules.html": [
        "Reglas del baccarat",
        "Las reglas básicas del baccarat (punto banco) para principiantes: las manos del Jugador y la Banca, cómo se decide quién gana, el natural y cómo va una ronda.",
        """<p class="lead">El baccarat es un juego de cartas muy sencillo: de dos manos, gana la que tiene los puntos más cercanos a 9. Esta página resume las reglas del punto banco, la versión habitual en los casinos.</p>

<h2>Dos manos: Jugador y Banca</h2>
<p>Las cartas se reparten a dos manos llamadas <strong>Jugador</strong> y <strong>Banca</strong>. Los nombres confunden, pero ambos son solo nombres de manos, no las personas que juegan ni el casino. Tú predices qué mano ganará (o si habrá empate).</p>

<h2>Cómo se decide quién gana</h2>
<p>Se comparan los puntos de las dos manos y gana la <strong>más cercana a 9</strong>. Si las dos tienen los mismos puntos, es <strong>empate</strong>. Los puntos son la última cifra de la suma de las cartas (ver <a href="./points.html">Cómo contar los puntos</a>).</p>
<div class="table-wrap"><table>
<tr><th>Predicción</th><th>Si aciertas</th></tr>
<tr><td>Jugador</td><td>Se paga lo mismo que lo apostado</td></tr>
<tr><td>Banca</td><td>Se paga lo mismo que lo apostado (la mayoría de los casinos cobra una comisión del 5 %)</td></tr>
<tr><td>Empate</td><td>Se paga 8 a 1 en la mayoría de los casinos</td></tr>
</table></div>
<p>Cuando el resultado es empate, las apuestas al Jugador y a la Banca no ganan ni pierden y se devuelven.</p>
<p>La Banca paga comisión porque, por la regla de la tercera carta que se explica más adelante, tiene un poco más de probabilidad de ganar. Toda apuesta tiene <strong>ventaja de la casa</strong> (la parte que pierdes en promedio a la larga): aprox. {{edge.banker_5pct}} % en Banca, aprox. {{edge.player}} % en Jugador y aprox. {{edge.tie_8to1}} % en Empate (con 8 barajas).</p>

<h2>Cómo va una ronda</h2>
<ol>
<li>Se reparten dos cartas a cada mano en el orden Jugador, Banca, Jugador, Banca.</li>
<li>Si una de las manos tiene 8 o 9 con sus dos primeras cartas, es un <strong>natural</strong>. Ninguna mano toma tercera carta y la ronda se decide en el acto.</li>
<li>Si no hay natural, primero el Jugador <strong>pide</strong> (toma una tercera carta) o <strong>se planta</strong> (no la toma) según una regla fija.</li>
<li>Después, la Banca pide o se planta según una regla fija.</li>
<li>Se comparan los puntos y se decide quién gana.</li>
</ol>
<p>Nadie elige si pedir o plantarse. Se decide automáticamente con reglas casi iguales en todos los casinos (la regla de la tercera carta).</p>

<h2>Lo que puedes elegir y lo que no</h2>
<p>Lo único que eliges es qué mano predecir. No puedes elegir pedir o plantarte, así que, a diferencia de la estrategia básica del blackjack, no hay «buenas decisiones» que cambien el resultado.</p>
<div class="note">Por eso, lo que vale la pena aprender en el baccarat es leer bien las reglas y conocer bien las probabilidades. La práctica de jugadas del entrenador sirve para contar los puntos, decidir si se pide o se planta, y seguir tú mismo cómo se desarrolla una ronda.</div>""",
    ],

    "points.html": [
        "Cómo contar los puntos",
        "Cómo contar los puntos en el baccarat: el as, del 2 al 9, los dieces y las figuras, quedarse con la última cifra de la suma y los errores frecuentes, con ejemplos y tablas.",
        """<p class="lead">Una mano de baccarat siempre vale de 0 a 9 puntos. Si sabes cuánto vale cada carta y que solo cuenta la última cifra, puedes saber enseguida los puntos de cualquier mano.</p>

<h2>Cuánto vale cada carta</h2>
<div class="table-wrap"><table>
<tr><th>Carta</th><th>Valor</th></tr>
<tr><td>A (as)</td><td>1</td></tr>
<tr><td>2–9</td><td>Lo que indican</td></tr>
<tr><td>10, J, Q, K</td><td>0</td></tr>
</table></div>
<p>En el blackjack, los dieces y las figuras valen 10, pero en el baccarat valen <strong>0</strong>. El as nunca vale 11: siempre vale 1.</p>

<h2>La última cifra de la suma son los puntos</h2>
<p>Cuando la suma de las cartas es 10 o más, mira <strong>solo la última cifra</strong> y descarta las decenas.</p>
<div class="table-wrap"><table>
<tr><th>Mano</th><th>Suma</th><th>Puntos</th></tr>
<tr><td>7, 8</td><td>15</td><td>5</td></tr>
<tr><td>9, K</td><td>9 + 0 = 9</td><td>9</td></tr>
<tr><td>5, 5</td><td>10</td><td>0</td></tr>
<tr><td>A, Q, 6</td><td>1 + 0 + 6 = 7</td><td>7</td></tr>
<tr><td>8, 7, 9</td><td>24</td><td>4</td></tr>
</table></div>
<p>Los puntos siempre son de 0 a 9, así que, a diferencia del blackjack, una mano nunca pierde por pasarse.</p>

<h2>Errores frecuentes</h2>
<ul>
<li><strong>Contar las figuras como 10</strong>: J, Q, K y 10 valen 0. «9, K» son 9 puntos, no 19.</li>
<li><strong>Olvidar quedarse con la última cifra</strong>: «7, 8» son 5 puntos, no 15.</li>
<li><strong>No ver un 8 o un 9 con dos cartas</strong>: 8 o 9 con las dos primeras cartas es un natural, y la ronda se decide ahí mismo.</li>
</ul>
<div class="note">En la <a href="./#round">práctica de jugadas</a> del entrenador, respondes los puntos del Jugador y de la Banca al principio de cada ronda. Las manos que cuentes mal pasan a tu lista de repaso y vuelven a salir unos días después.</div>""",
    ],

    "third-card.html": [
        "La regla de la tercera carta",
        "La regla de la tercera carta del baccarat: el Jugador pide con 0–5 y lo que hace la Banca depende de la tercera carta del Jugador. Con tablas, un truco para recordarla y ejemplos.",
        """<p class="lead">Esta página es casi todo lo que hay que memorizar en el baccarat. Tomar una tercera carta se llama <strong>pedir</strong>, y no tomarla, <strong>plantarse</strong>; lo que ocurre se decide automáticamente con reglas fijas. Si las conoces, puedes seguir tú mismo cómo se desarrolla una ronda.</p>

<h2>Primero, comprueba si hay natural</h2>
<p>Si una de las manos tiene <strong>8 o 9</strong> con sus dos primeras cartas (natural), las dos se plantan (sin tercera carta) y la ronda queda decidida. La regla de la tercera carta solo se usa cuando ninguna mano tiene natural.</p>

<h2>La tercera carta del Jugador</h2>
<div class="table-wrap"><table>
<tr><th>Puntos del Jugador</th><th>Tercera carta</th></tr>
<tr><td>0–5</td><td>Pide</td></tr>
<tr><td>6, 7</td><td>Se planta</td></tr>
</table></div>

<h2>La tercera carta de la Banca</h2>
<p>Cuando el Jugador <strong>se planta</strong>, la Banca sigue la misma regla que el Jugador: pide con 0–5 y se planta con 6 o 7.</p>
<p>Cuando el Jugador <strong>pide</strong>, lo que hace la Banca depende de sus puntos y del <strong>valor de la tercera carta del Jugador</strong>.</p>
<div class="table-wrap"><table>
<tr><th>Puntos de la Banca</th><th>Pide si la tercera carta del Jugador es</th></tr>
<tr><td>0–2</td><td>Siempre pide</td></tr>
<tr><td>3</td><td>Cualquiera menos 8</td></tr>
<tr><td>4</td><td>2–7</td></tr>
<tr><td>5</td><td>4–7</td></tr>
<tr><td>6</td><td>6 o 7</td></tr>
<tr><td>7</td><td>Se planta</td></tr>
</table></div>
<div class="note">Truco: con Banca 4, 5 y 6, el rango en que pide empieza en 2, 4 y 6 (de dos en dos) y siempre termina en 7. Con 3, la Banca solo se planta ante un 8. Con 0–2 siempre pide y con 7 se planta.</div>
<p class="chart-link"><a href="./third-card-chart.html">Ver todas las combinaciones en una tabla</a></p>

<h2>Ejemplos</h2>
<ol>
<li>Jugador 4, 2 (6 puntos), Banca 3, 2 (5 puntos). El Jugador tiene 6, así que se planta. Como el Jugador se plantó, la Banca pide con 5.</li>
<li>Jugador 2, 2 (4 puntos) saca un 8 como tercera carta. Banca A, 2 (3 puntos). La Banca tiene 3 y la tercera carta del Jugador es 8, así que se planta.</li>
<li>Jugador K, 2 (2 puntos) saca un 9 como tercera carta. Banca 5, J (5 puntos). La Banca tiene 5 y la tercera carta del Jugador es 9 (no está entre 4 y 7), así que se planta.</li>
</ol>
<div class="note">En la <a href="./#round">práctica de jugadas</a> del entrenador, después de responder los puntos, decides por turnos si el Jugador y la Banca piden o se plantan. Las situaciones que falles pasan a tu lista de repaso y vuelven a salir unos días después.</div>""",
    ],

    "house-edge.html": [
        "Ventaja de la casa y probabilidades",
        "Las probabilidades y la ventaja de la casa de cada apuesta del baccarat, calculadas contando todas las combinaciones con 8 barajas. También por qué la Banca paga comisión y cómo influye el número de barajas.",
        """<p class="lead">Toda apuesta tiene una parte que pierdes en promedio a la larga, llamada <strong>ventaja de la casa</strong>. Las cifras de esta página se calcularon contando todas las combinaciones de cartas que pueden salir de un sabot de 8 barajas.</p>

<h2>Con qué frecuencia sale cada resultado (por ronda)</h2>
<div class="table-wrap"><table>
<tr><th>Resultado</th><th>Probabilidad (8 barajas)</th></tr>
<tr><td>Gana la Banca</td><td>Aprox. {{prob.banker}} %</td></tr>
<tr><td>Gana el Jugador</td><td>Aprox. {{prob.player}} %</td></tr>
<tr><td>Empate</td><td>Aprox. {{prob.tie}} %</td></tr>
</table></div>
<p>La Banca tiene un poco más de probabilidad de ganar porque, según la regla de la tercera carta, decide si pide o se planta después de ver la tercera carta del Jugador.</p>

<h2>Ventaja de la casa de cada apuesta</h2>
<div class="table-wrap"><table>
<tr><th>Apuesta</th><th>Ventaja de la casa (8 barajas)</th></tr>
<tr><td>Banca (comisión del 5 % sobre las ganancias)</td><td>Aprox. {{edge.banker_5pct}} %</td></tr>
<tr><td>Jugador</td><td>Aprox. {{edge.player}} %</td></tr>
<tr><td>Empate (paga 8 a 1)</td><td>Aprox. {{edge.tie_8to1}} %</td></tr>
<tr><td>Empate (paga 9 a 1)</td><td>Aprox. {{edge.tie_9to1}} %</td></tr>
</table></div>
<p>Una ventaja de la casa de aprox. {{edge.banker_5pct}} % significa que, tras muchas rondas, pierdes en promedio aprox. el {{edge.banker_5pct}} % del total apostado. En cada ronda ganas o pierdes, pero cuantas más rondas juegas, más se acerca el resultado a ese porcentaje.</p>

<h2>Por qué la Banca paga comisión</h2>
<p>Sin comisión, apostar a la Banca, que gana más a menudo, saldría ganando en promedio. Por eso se cobra un 5 % solo cuando gana la Banca, de modo que esa apuesta también tenga ventaja de la casa. Incluso con la comisión, la Banca tiene la menor ventaja de la casa de las tres apuestas.</p>

<h2>Por qué el Empate tiene una ventaja de la casa alta</h2>
<p>El empate solo sale aprox. el {{prob.tie}} % de las veces. A 8 a 1, el pago no compensa lo poco que sale, así que la ventaja de la casa es alta: aprox. {{edge.tie_8to1}} %.</p>

<h2>Cómo influye el número de barajas</h2>
<div class="table-wrap"><table>
<tr><th>Apuesta</th><th>8 barajas</th><th>6 barajas</th></tr>
<tr><td>Banca</td><td>{{edge.banker_5pct}} %</td><td>{{edge6.banker_5pct}} %</td></tr>
<tr><td>Jugador</td><td>{{edge.player}} %</td><td>{{edge6.player}} %</td></tr>
<tr><td>Empate (paga 8 a 1)</td><td>{{edge.tie_8to1}} %</td><td>{{edge6.tie_8to1}} %</td></tr>
</table></div>
<p>La diferencia según el número de barajas es mínima. Con cualquier número de barajas, la ventaja de la casa nunca desaparece.</p>
<div class="note">Cambiar cuánto apuestas (por ejemplo, doblar después de perder) o leer «rachas» en la tabla de resultados anteriores (el marcador) tampoco elimina la ventaja de la casa. Puedes comprobarlo tú mismo en la lección 5 del inicio del entrenador.</div>""",
    ],

    "variants.html": [
        "Variantes sin comisión y apuestas laterales",
        "La ventaja de la casa de dos variantes sin la comisión de la Banca y de apuestas laterales como la pareja, comparadas contando todas las combinaciones.",
        """<p class="lead">Algunos casinos ofrecen variantes sin la comisión del 5 % de la Banca, o «apuestas laterales» aparte del juego principal. Los nombres y los pagos exactos cambian de un casino a otro, así que aquí se compara la ventaja de la casa de las formas habituales.</p>

<h2>Variantes sin comisión</h2>
<p>En lugar de cobrar comisión, lo habitual es pagar menos en algunas victorias de la Banca.</p>
<div class="table-wrap"><table>
<tr><th>Forma</th><th>Ventaja de la casa de la Banca (8 barajas)</th></tr>
<tr><td>Normal (comisión del 5 % sobre las ganancias)</td><td>Aprox. {{edge.banker_5pct}} %</td></tr>
<tr><td>Sin comisión (1): si la Banca gana con un 7 de tres cartas, es empate</td><td>Aprox. {{edge.nocomm_3card7_push}} %</td></tr>
<tr><td>Sin comisión (2): si la Banca gana con 6, se paga la mitad</td><td>Aprox. {{edge.nocomm_six_half}} %</td></tr>
</table></div>
<p>La victoria de la Banca con un 7 de tres cartas (forma 1) ocurre en aprox. el {{prob.banker_3card7}} % de las rondas, y la victoria con 6 (forma 2) en aprox. el {{prob.banker_six}} %. La forma 1 tiene una ventaja de la casa algo menor que la normal, y la forma 2, mayor. En ningún caso «sin comisión» significa que no haya ventaja de la casa. Las ventajas del Jugador y del Empate no cambian.</p>

<h2>Apuestas laterales</h2>
<p>Una apuesta lateral predice algo aparte de quién gana, como si las dos primeras cartas formarán pareja. Los pagos parecen grandes, pero la ventaja de la casa suele ser mucho mayor que en las apuestas principales.</p>
<div class="table-wrap"><table>
<tr><th>Apuesta lateral</th><th>Ventaja de la casa (8 barajas)</th></tr>
<tr><td>Pareja del Jugador (dos primeras cartas del mismo valor, paga 11 a 1)</td><td>Aprox. {{edge.pair_11to1}} %</td></tr>
</table></div>
<p>Hay otras, como predecir una victoria con ciertos puntos, pero su ventaja de la casa suele estar entre unos pocos puntos y más del 10 %, por encima de las apuestas principales.</p>
<div class="note">En cualquier forma, la ventaja de la casa nunca desaparece. Las variantes y las apuestas laterales suelen estar pensadas para parecer un buen negocio, así que lo fiable es compararlas por su ventaja de la casa.</div>""",
    ],

    "third-card-chart.html": [
        "Tabla de la tercera carta",
        "La regla de la tercera carta de la Banca del baccarat en una sola tabla, con todas las combinaciones de los puntos de la Banca y la tercera carta del Jugador.",
        """<p class="lead">El Jugador pide con 0–5 (toma una tercera carta) y se planta con 6 o 7 (no la toma). Si una de las manos tiene un natural (8 o 9), las dos se plantan. La tabla de abajo muestra la tercera carta de la Banca después de eso.</p>
{{chart}}
<p class="bs-note">Esta tabla se genera con la misma función que usa el entrenador para corregir (las respuestas correctas de la práctica de jugadas). Para un truco para recordarla, ver <a href="./third-card.html">La regla de la tercera carta</a>.</p>
<p class="chart-link"><a href="./#chart">Compruébala con los motivos en la «Tabla de la tercera carta» del entrenador</a></p>""",
    ],

    "myths.html": [
        "Mitos frecuentes",
        "Las rachas, predecir con el marcador, doblar después de perder y contar cartas: qué dicen las probabilidades sobre las creencias habituales del baccarat.",
        """<p class="lead">Hay muchas historias sobre cómo ganar al baccarat. Esta página comprueba las más comunes con las probabilidades. En resumen, ninguna puede eliminar la ventaja de la casa.</p>

<h2>«Hay rachas»</h2>
<p>Cuando la Banca gana muchas veces seguidas, se dice que «está en racha» y que hay que «seguirla». Pero el resultado de cada ronda no depende de los anteriores. Incluso después de 5 victorias seguidas de la Banca, la probabilidad de que gane la siguiente ronda es aprox. del {{prob.banker}} %, casi la misma de siempre.</p>
<p>De hecho, incluso con resultados al azar, es frecuente que el mismo lado gane varias veces seguidas. Una racha es pura casualidad y no da ninguna pista sobre la siguiente ronda.</p>

<h2>«Leyendo el marcador se sabe qué viene»</h2>
<p>Los casinos suelen mostrar los resultados anteriores en una tabla (el marcador). El marcador es un registro fiel del pasado, pero no sirve para predecir la próxima ronda. Tanto si los resultados se alternan como si se inclinan hacia un lado, las probabilidades de la próxima ronda siguen casi iguales.</p>

<h2>«Ya le toca al Jugador»</h2>
<p>Pensar «la Banca ha ganado varias veces, así que ahora le toca al Jugador» es un error frecuente conocido como la falacia del jugador. Las cartas no tienen forma de recordar los resultados anteriores, así que los resultados no se compensan para equilibrarse.</p>

<h2>«Doblando después de perder se recupera todo»</h2>
<p>Doblar la apuesta después de cada derrota (como el sistema Martingala) parece recuperarlo todo con una sola victoria. Pero en una mala racha la apuesta crece muy rápido y choca con tu dinero disponible o con el límite de la mesa. Cambies como cambies la apuesta, la ventaja de la casa en cada ronda sigue igual, así que en promedio siempre pierdes. En <a href="./betting-systems.html">Comparar sistemas de apuesta</a> lo comprobamos con una simulación, junto con otros sistemas.</p>

<h2>«Contar cartas da ventaja»</h2>
<p>En el blackjack, el conteo de cartas es conocido como una forma de encontrar situaciones favorables siguiendo las cartas que salen. En el baccarat, en teoría las cartas que salen también cambian un poco las probabilidades, pero la diferencia es tan pequeña que casi nunca supera la ventaja de la casa. No se puede esperar una ventaja jugando de verdad.</p>

<div class="note">En el baccarat, los resultados los deciden las reglas, y ninguna decisión ni forma de predecir elimina la ventaja de la casa. En la lección 5 del inicio del entrenador puedes comprobarlo con un marcador.</div>""",
    ],

    "betting-systems.html": [
        "Comparar sistemas de apuesta",
        "Martingala, Paroli, D'Alembert, Cocomo, 1-3-2-6 y apuesta fija: cómo funciona cada forma de decidir cuánto apostar, comparada con una simulación de 50.000 jugadores.",
        """<p class="lead">Hay muchas formas conocidas de cambiar la siguiente apuesta según el resultado anterior, como «doblar después de perder» (sistemas de apuesta). Esta página explica cómo funciona cada una y cómo se comporta, y luego las compara simulando muchos jugadores en las mismas condiciones. En resumen, <strong>ningún sistema cambia la ventaja de la casa; lo único que cambia es cuánto se dispersan los resultados</strong>.</p>

<h2>Condiciones</h2>
<p>Como en la práctica real del entrenador, cada jugador empieza con 100 unidades y primero apuesta 5 unidades al Jugador (el Jugador paga 1 a 1 sin comisión, lo que simplifica las cuentas). Simulamos 50.000 jugadores que apuestan 200 veces cada uno. El empate se anula y se vuelve a apostar la misma cantidad. Si a un jugador le falta para la siguiente apuesta, apuesta todo lo que le queda, y se detiene al llegar a 0.</p>
<p>Las líneas de cada gráfico muestran a 20 de esos jugadores (elegidos de forma pareja desde el mejor resultado hasta el peor, para que la muestra no esté sesgada). La línea de puntos es el 100 inicial, y los seis gráficos usan la misma escala.</p>

<h2>Apuesta fija (siempre la misma cantidad)</h2>
<p><strong>Cómo funciona:</strong> apuesta siempre la misma cantidad (5 unidades), ganes o pierdas.</p>
<p><strong>Cómo se comporta:</strong> es el sistema más sencillo y los puntos se mueven despacio. El total apostado también es el menor de los seis, así que lo que se pierde es menor. Pero solo tiene menos dispersión; no es una forma de ganar.</p>
{{sim.chart.flat}}

<h2>Martingala (doblar después de perder)</h2>
<p><strong>Cómo funciona:</strong> tras perder, dobla la siguiente apuesta (5→10→20→40…); tras ganar, vuelve a 5.</p>
<p><strong>Cómo se comporta:</strong> una victoria recupera todas las pérdidas anteriores y suma 5, así que muchos jugadores parecen ganar poco a poco. Pero en una racha de derrotas la apuesta crece muy rápido: tras 5 derrotas seguidas la siguiente apuesta es de 80 unidades, que con 100 no se puede cubrir. En el gráfico, líneas que subían caen a 0 de golpe.</p>
{{sim.chart.martingale}}

<h2>Paroli (doblar después de ganar)</h2>
<p><strong>Cómo funciona:</strong> tras ganar, apuesta también lo ganado (5→10→20). Vuelve a 5 tras 3 victorias seguidas o tras una derrota.</p>
<p><strong>Cómo se comporta:</strong> es lo contrario de la Martingala: una derrota siempre cuesta solo los primeros 5. A cambio, las grandes ganancias de una racha llegan muy pocas veces.</p>
{{sim.chart.parlay}}

<h2>D'Alembert (subir o bajar un paso)</h2>
<p><strong>Cómo funciona:</strong> tras perder, sube la apuesta 5; tras ganar, bájala 5 (nunca por debajo de los 5 iniciales).</p>
<p><strong>Cómo se comporta:</strong> la apuesta crece más despacio que en la Martingala, así que parece más segura. Pero cuando las derrotas superan a las victorias durante un tiempo, la apuesta va creciendo, y el total apostado fue el mayor de los seis.</p>
{{sim.chart.dalembert}}

<h2>Cocomo (suma de las dos apuestas anteriores)</h2>
<p><strong>Cómo funciona:</strong> tras perder, apuesta la suma de las dos apuestas anteriores (5→5→10→15→25→40…); tras ganar, vuelve a 5.</p>
<p><strong>Cómo se comporta:</strong> la apuesta crece más despacio que en la Martingala. Se pensó para apuestas que pagan 3 a 1; en el Jugador o la Banca (1 a 1), ganar no siempre recupera todas las pérdidas.</p>
{{sim.chart.cocomo}}

<h2>1-3-2-6 (un orden fijo tras cada victoria)</h2>
<p><strong>Cómo funciona:</strong> tomando la primera apuesta como 1, cambia la apuesta en el orden 1→3→2→6 tras cada victoria (5→15→10→30). Vuelve a 1 tras una derrota o tras 4 victorias seguidas.</p>
<p><strong>Cómo se comporta:</strong> solo gana mucho en una racha de victorias, y mantiene las pérdidas pequeñas, como el Paroli. Las rachas duran poco, así que casi siempre se vuelve a 1 en las primeras apuestas.</p>
{{sim.chart.1326}}

<h2>Comparación</h2>
{{sim.table}}
<p class="sim-note">El neto y lo apostado son promedios por jugador (en unidades). «Ganaron» y «En 0» (llegaron a 0) son porcentajes de jugadores. Pérdida = cantidad perdida ÷ total apostado.</p>
<p>Con todos los sistemas, los puntos bajan en promedio. Y la <strong>pérdida sobre el total apostado</strong> es de un 1,2% aproximadamente en todos (varía un poco por el azar de la simulación). Es la ventaja de la casa de la apuesta al Jugador (alrededor del {{edge.player}}%). Cambies como cambies la apuesta, la ventaja de la casa de cada mano es la misma, así que el total baja en la misma proporción.</p>
<p>Lo que cambia es la <strong>dispersión</strong>. Con la Martingala y el D'Alembert, los jugadores pasan mucho tiempo «un poco por encima», y más de ellos pierden mucho al final. Con la apuesta fija llegan menos a 0, pero solo porque pierden más despacio.</p>

<h2>¿Hay algún sistema recomendable?</h2>
<p>No hay ningún sistema que ayude a ganar. Con todos, cuanto más se juega, más se pierde, según la ventaja de la casa.</p>
<p>Si aun así quieres perder más despacio, estas son las ideas que importan:</p>
<ul>
<li><strong>Elegir apuestas con poca ventaja de la casa</strong>: la Banca (alrededor del {{edge.banker_5pct}}%) o el Jugador (alrededor del {{edge.player}}%). El empate (alrededor del {{edge.tie_8to1}}%) y las apuestas laterales son mucho más altas (<a href="./house-edge.html">Ventaja de la casa y probabilidades</a>).</li>
<li><strong>Apostar siempre la misma cantidad pequeña</strong>: lo que se pierde es «total apostado × ventaja de la casa», así que cuanto menor es el total apostado, menos se pierde. Los sistemas que suben la apuesta para recuperar pérdidas hacen mayor el total apostado.</li>
<li><strong>Decidir cuándo parar antes de empezar</strong>: decide de antemano tras cuántas manos, o con cuántos puntos, vas a parar.</li>
</ul>

<div class="note">En la práctica real del <a href="./">entrenador</a>, si activas las apuestas en los ajustes, puedes apostar tú mismo desde 100 unidades y comprobar el total apostado y el resultado teórico.</div>""",
    ],

    "glossary.html": [
        "Glosario",
        "Términos habituales del baccarat, en un orden fácil de aprender: Jugador, Banca, natural, regla de la tercera carta, ventaja de la casa, marcador y más.",
        """<p class="lead">Términos que se usan en el entrenador y en la guía.</p>
<dl class="glossary">
<dt>Jugador, Banca</dt><dd>Los nombres de las dos manos a las que se reparten cartas. No son las personas que juegan ni el casino.</dd>
<dt>Empate</dt><dd>Cuando las dos manos tienen los mismos puntos y ninguna gana.</dd>
<dt>Puntos</dt><dd>La última cifra (0–9) de la suma de las cartas. A = 1, del 2 al 9 lo que indican, 10, J, Q y K = 0.</dd>
<dt>Natural</dt><dd>8 o 9 con las dos primeras cartas. Si una mano tiene natural, las dos se plantan (sin tercera carta) y la ronda queda decidida.</dd>
<dt>Pedir, plantarse</dt><dd>Tomar una tercera carta es pedir, y no tomarla es plantarse. En el baccarat, lo que ocurre lo decide la regla de la tercera carta.</dd>
<dt>Regla de la tercera carta</dt><dd>La regla que decide si se pide o se planta. El Jugador pide con 0–5, y lo que hace la Banca depende de la tercera carta del Jugador. Nadie elige.</dd>
<dt>Punto banco</dt><dd>La versión del baccarat habitual en los casinos de hoy. Todas las terceras cartas las deciden las reglas.</dd>
<dt>Chemin de fer</dt><dd>Una versión más antigua en la que los jugadores pueden elegir pedir o plantarse en algunas situaciones.</dd>
<dt>Ventaja de la casa</dt><dd>La parte del total apostado que pierdes en promedio a la larga. Aprox. {{edge.banker_5pct}} % en Banca, aprox. {{edge.player}} % en Jugador y aprox. {{edge.tie_8to1}} % en Empate (8 barajas).</dd>
<dt>Comisión</dt><dd>El 5 % que se cobra de las victorias de la Banca. Compensa que la Banca tenga un poco más de probabilidad de ganar.</dd>
<dt>Sin comisión</dt><dd>Una variante que, en lugar de comisión, paga menos en algunas victorias de la Banca.</dd>
<dt>Apuesta lateral</dt><dd>Una apuesta sobre algo aparte de quién gana, como una pareja. Su ventaja de la casa suele ser mayor que la de las apuestas principales.</dd>
<dt>Baraja, sabot</dt><dd>Una baraja es un juego de naipes (52 cartas). El sabot es la caja que contiene varias barajas mezcladas. En el baccarat se suelen usar 8 barajas.</dd>
<dt>Marcador</dt><dd>Una tabla con los resultados de las rondas anteriores. Es un registro del pasado, no una herramienta para predecir la próxima ronda.</dd>
<dt>Racha</dt><dd>Cuando el mismo lado gana varias veces seguidas. Una racha no cambia las probabilidades de la próxima ronda.</dd>
</dl>""",
    ],

    "chemin-de-fer.html": [
        "Chemin de fer",
        "El chemin de fer, una versión antigua del baccarat: en qué se diferencia del punto banco actual y las situaciones en que se puede elegir pedir o plantarse.",
        """<p class="lead">En el punto banco, habitual en los casinos de hoy, todas las terceras cartas las deciden las reglas. En el chemin de fer, más antiguo, se puede elegir pedir (tomar una tercera carta) o plantarse (no tomarla) en algunas situaciones.</p>

<h2>Diferencias con el punto banco</h2>
<div class="table-wrap"><table>
<tr><th></th><th>Punto banco</th><th>Chemin de fer</th></tr>
<tr><td>Quién es la Banca</td><td>El casino</td><td>Los jugadores, por turnos</td></tr>
<tr><td>Tercera carta</td><td>Siempre la deciden las reglas</td><td>Se elige en algunas situaciones</td></tr>
<tr><td>En los casinos de hoy</td><td>Casi todas las mesas</td><td>Muy pocas</td></tr>
</table></div>

<h2>Situaciones en que se puede elegir</h2>
<p>El caso más conocido es cuando el Jugador tiene <strong>5</strong> puntos. En el punto banco siempre pide, pero en el chemin de fer se puede elegir pedir o plantarse. La Banca también tiene algunas situaciones en que se puede elegir (las reglas exactas cambian según el lugar).</p>
<p>Si un Jugador con 5 «siempre pide», la Banca puede adaptarse para sacar ventaja. Por eso se conoce la idea de que conviene mezclar pedir y plantarse para que no se pueda adivinar. Se suele citar como ejemplo de teoría de juegos, que estudia cómo responder a las jugadas del otro.</p>

<h2>La versión que usa esta aplicación</h2>
<p>La práctica del entrenador y los artículos de la guía siguen las reglas del punto banco, habitual en los casinos de hoy. En el chemin de fer, como en el punto banco, elegir pedir o plantarse en esas situaciones no elimina la ventaja de la casa.</p>""",
    ],

    "how-to-use.html": [
        "Cómo usar",
        "Cómo usar este entrenador de baccarat: la práctica de jugadas, la práctica en vivo, el repaso, la tabla de la tercera carta, el inicio y los ajustes.",
        """<p class="lead">Este entrenador de baccarat es una aplicación gratuita para aprender practicando las reglas y las probabilidades del baccarat. No hace falta registrarse, y tus resultados solo se guardan en este dispositivo.</p>

<h2>Si eres nuevo, empieza por «Baccarat desde cero»</h2>
<p>«Baccarat desde cero», en el menú, te enseña en 5 lecciones cortas (unos 10 minutos) desde cómo contar los puntos hasta la regla de la tercera carta y cómo leer el marcador.</p>

<h2>Práctica de jugadas (la práctica principal)</h2>
<p>Cada ronda sigue el mismo orden que una real.</p>
<ol>
<li>Responde los puntos (0–9) de las dos primeras cartas del Jugador y de la Banca. Debajo de la mano por la que se pregunta aparece «? pts», que se convierte en los puntos al responder.</li>
<li>Responde si el Jugador y luego la Banca piden o se plantan. Cuando una mano tiene natural (8 o 9), solo se pregunta una vez por el Jugador (la respuesta es «Se planta») y la ronda termina ahí.</li>
<li>Al terminar de repartir, el resultado aparece automáticamente y se anota en el marcador de arriba. «Revisar» muestra todas tus respuestas con sus motivos.</li>
</ol>
<p>Aunque falles, la ronda sigue hasta el final de la forma correcta. Las situaciones que falles (puntos o terceras cartas) pasan a tu lista de repaso.</p>

<h2>Práctica en vivo</h2>
<p>Como en una mesa real, predices quién ganará antes de repartir. Toca la zona del Jugador a la izquierda o la de la Banca a la derecha para predecir (el Empate es el botón de abajo). Cada mano recibe su primera carta boca arriba y la segunda boca abajo. Las terceras cartas también se colocan boca abajo y luego se descubren. Los resultados se anotan en el marcador (la tabla de resultados anteriores), y tu porcentaje de aciertos y la proporción real de cada resultado aparecen junto a las probabilidades teóricas. Si sigues jugando, verás que, predigas como predigas, tu porcentaje se acerca a las probabilidades.</p>
<p>Si en Ajustes pones «Cómo se descubren las cartas» en «Voltear», das la vuelta tú mismo a las cartas boca abajo de la mano que predijiste (también a las terceras cartas) tocando esa zona (toca donde tocaste para predecir). El crupier descubre la otra mano automáticamente.</p>

<h2>Repaso</h2>
<p>Toca «Repaso» en el menú para ver cuántas preguntas tienes para hoy y elegir cómo volver a practicar.</p>
<ul>
<li><strong>Repetir en la práctica de jugadas</strong>: juega la ronda hasta el final desde la mano que fallaste.</li>
<li><strong>Solo puntos</strong>: practica rápidamente solo las preguntas de contar puntos.</li>
<li><strong>Solo decisiones de carta</strong>: practica rápidamente solo las preguntas de pedir o plantarse (incluidos los naturales).</li>
</ul>
<p>Una pregunta que fallas vuelve a salir dos preguntas después. Si entonces la aciertas, se comprueba de nuevo después de 1, 3, 7, 14 y 30 días, y sale de la lista como aprendida cuando también la aciertas a los 30 días.</p>

<h2>Tabla de la tercera carta</h2>
<p>Muestra arriba la regla del Jugador y, debajo, la regla de la tercera carta de la Banca para todas las combinaciones. Toca un número de arriba o de la izquierda, o una casilla, para ver el motivo.</p>

<h2>Ajustes</h2>
<p>Se abren desde ⚙, arriba a la derecha del menú. Puedes cambiar el tamaño del texto, si se muestran los puntos y cómo se descubren las cartas en la práctica en vivo, y exportar, importar o borrar tu registro de aprendizaje. Durante la práctica, «⚙ Ajustes» en la parte de arriba de la pantalla permite cambiar solo los ajustes de pantalla.</p>""",
    ],

    "_sim": {"names": {"flat": "Apuesta fija", "martingale": "Martingala", "parlay": "Paroli", "dalembert": "D'Alembert", "cocomo": "Cocomo", "1326": "1-3-2-6"},
             "head": ["Sistema", "Neto", "Ganaron", "En 0", "Apostado", "Pérdida"]},
    "_chart": {"corner": "Banca", "none": "No", "draw": "Pide", "draw_l": "Pide (toma una tercera carta)", "stand": "Se planta", "stand_l": "Se planta (no toma carta)",
               "axis": "Izquierda: puntos de la Banca  Arriba: tercera carta del Jugador (No = el Jugador se plantó)",
               "caption": "La regla de la tercera carta de la Banca", "dmark": "P", "smark": "S"},
}
