"""El manual en español (Ayuda > Manual del usuario, F1): los mismos capítulos y temas que
manual.HELP_HTML, con los mismos ids y en el mismo orden (tests/test_help_window.py lo
comprueba). tests/test_i18n.py comprueba que nombra cada orden de los menús como el menú la
muestra en español."""

HELP_HTML_ES = """
<h1>Manual del usuario de KanzonasSVG</h1>
<p>KanzonasSVG convierte una imagen (un logotipo, un dibujo, un escaneo) en un archivo SVG:
formas en lugar de píxeles, nítidas a cualquier tamaño. Después puede editar el SVG en
Inkscape, Illustrator u otro editor vectorial, cortarlo en una máquina de corte o abrirlo en un
programa de CAD.</p>
<p>Elija un capítulo a la izquierda, o escriba en el cuadro de búsqueda de arriba (Ctrl+F) para
encontrar una palabra en todos los capítulos. El manual puede quedarse abierto mientras
trabaja.</p>

<h2 id="getting-started">Primeros pasos</h2>

<h3 id="making-an-svg">Hacer un SVG</h3>
<ol>
<li>Abra una imagen: <b>Archivo &gt; Abrir imagen...</b> (Ctrl+O), arrastre un archivo a la
ventana, o copie una imagen y use <b>Archivo &gt; Pegar imagen</b> (Ctrl+V).</li>
<li>KanzonasSVG elige los ajustes que convienen a la imagen (vea <a href="#auto-settings">Ajustes
automáticos</a>) y la traza. La imagen está a la izquierda y el SVG a la derecha.</li>
<li>Cambie cualquier ajuste de la derecha si quiere: el SVG se actualiza a medida que lo
hace.</li>
<li>Guárdelo: <b>Archivo &gt; Guardar como SVG...</b> (Ctrl+Mayús+S), o como archivo PDF, EPS,
DXF, PNG o JPG (vea <a href="#saving-a-file">Guardar un archivo</a>). O use <b>Archivo &gt; Copiar SVG</b>
(Ctrl+Mayús+C) y péguelo directamente en Inkscape u otro programa.</li>
</ol>

<h3 id="the-window">La ventana</h3>
<p>La imagen está a la izquierda y el SVG trazado a partir de ella en el centro; los dos se
acercan y se mueven juntos. Los ajustes están en el panel de la derecha. La barra encima de la
imagen y del SVG dice qué hace la herramienta activa y tiene sus controles. La barra de estado,
abajo, dice qué se trazó (cuántas formas y nodos, cuánto tardó) y qué eligieron los ajustes
automáticos.</p>

<h3 id="the-ribbon">La cinta y los menús</h3>
<p class="shortcut">Ctrl+F1</p>
<p class="where">La cinta, en la parte superior de la ventana; Ver &gt; Contraer la cinta</p>
<p>Los comandos están en la cinta, en tres pestañas: <b>Inicio</b> (abrir, guardar, Deshacer,
Ajustes automáticos y las herramientas), <b>Imagen</b> (las herramientas, las ediciones de color,
el recorte y el borrador) y <b>Ver</b> (zoom, lo que se muestra, ayuda). Los mismos comandos
están en los menús, con los mismos nombres (los de la cinta a veces son más cortos) y sus
atajos. Pase el ratón sobre un botón para ver qué hace; una flechita en el extremo derecho de un
grupo muestra los comandos de ese grupo que se usan menos.</p>
<p>Haga doble clic en una pestaña, o use <b>Ver &gt; Contraer la cinta</b> (Ctrl+F1), para
mostrar solo los nombres de las pestañas; haga clic en una pestaña para abrirla de nuevo.</p>

<h3 id="opening-pictures">Abrir imágenes</h3>
<p class="shortcut">Ctrl+O</p>
<p class="where">Pestaña Inicio, Archivo; menú Archivo</p>
<p><b>Archivo &gt; Abrir imagen...</b> abre una imagen PNG, JPEG, BMP, GIF, WebP, TIFF o ICO.
También puede arrastrar un archivo de imagen a la ventana, o copiar una imagen en otro programa y
usar <b>Archivo &gt; Pegar imagen</b> (Ctrl+V). Elegir o arrastrar varias imágenes (o una
carpeta) abre <a href="#convert-many-pictures">Convertir varias imágenes</a>.</p>
<p><b>Archivo &gt; Abrir reciente</b> (la flecha bajo <b>Abrir</b> en la cinta) muestra las
últimas 10 imágenes abiertas; <b>Vaciar la lista</b> la vacía.</p>

<h2 id="tracing">Trazar</h2>

<h3 id="auto-settings">Ajustes automáticos</h3>
<p class="shortcut">Ctrl+Mayús+A</p>
<p class="where">Pestaña Inicio, Trazar; Trazar &gt; Ajustes automáticos; el botón Ajustes
automáticos del panel de ajustes</p>
<p><b>Trazar &gt; Ajustes automáticos</b> elige los ajustes que convienen a la imagen en el modo
elegido: nunca cambia el <b>Modo</b> que usted eligió.</p>
<ul>
<li>En <b>Blanco y negro</b> y <b>Autotrace: línea central</b> pone el <b>Umbral</b> lo bastante
alto para conservar enteras las líneas finas (sus bordes suaves son más claros que su centro),
pero por debajo del área gris más oscura de la imagen, para que las zonas sombreadas queden
fuera. Con líneas claras sobre un fondo oscuro activa <b>Invertir</b>.</li>
<li>En los demás modos elige cuántos colores, grises o escalones: los mínimos a partir de los
cuales más ya no acercan visiblemente el SVG a la imagen. Un logotipo o una ilustración plana
recibe exactamente sus colores, hasta 64; una foto o una pintura, un número de hasta 16 que
mantiene el archivo razonable.</li>
<li>Activa <b>Suavizar</b> en una imagen con manchas de JPEG o ruido de escaneo, y pone
<b>Fondo</b> en <b>Quitar</b> cuando el fondo de la imagen es transparente, para que el del SVG
también lo sea.</li>
<li>Para <b>dibujos de líneas</b> (un plano, un dibujo o una captura de pantalla de uno: líneas
finas sobre un fondo liso) conserva los colores propios de las líneas, deja <b>Suavizar</b>
desactivado (borraría las líneas finas) y pone <b>Ampliar antes</b> en 4 veces, para que las
líneas de uno o dos píxeles se tracen como formas sólidas.</li>
<li>Devuelve los ajustes de curvas (<b>Motas</b>, <b>Suavizar esquinas</b>, <b>Optimizar</b>,
<b>Tolerancia</b>) a los valores que convienen a la imagen.</li>
</ul>
<p>Establece todos los ajustes menos <b>Ajustar formas</b>, que se queda como usted lo puso. La
barra de estado dice qué eligió. Cambie lo que quiera después: los ajustes automáticos no lo
deshacen.</p>

<h3 id="auto-settings-for-new-pictures">Ajustes automáticos para imágenes nuevas</h3>
<p class="where">Trazar &gt; Ajustes automáticos para imágenes nuevas; la flecha del grupo
Trazar de la pestaña Inicio</p>
<p><b>Trazar &gt; Ajustes automáticos para imágenes nuevas</b> (activado al principio) aplica los
ajustes automáticos a cada imagen que abre o pega, y elige también el modo:
<b>Blanco y negro</b> con su <b>Umbral</b> para un escaneo de líneas oscuras sobre una página
clara; si no,
uno de los modos de color. Desactívelo para conservar sus propios ajustes en cada imagen
nueva.</p>

<h3 id="modes">Modos</h3>
<p class="where">Modo, en la parte superior del panel de ajustes</p>
<ul>
<li><b>Colores</b>: la imagen en unos pocos colores planos, una capa por color. Lo mejor para
logotipos. <b>Colores</b>, debajo, fija cuántos (cuente también el fondo: un logotipo rojo sobre
blanco son 2).</li>
<li><b>Grises</b>: lo mismo en tonos de gris.</li>
<li><b>Escalones de brillo</b>: capas de gris según el brillo, de oscuro a claro.</li>
<li><b>Blanco y negro</b>: una forma negra para todo lo que es más oscuro que el
<b>Umbral</b>.</li>
<li><b>Bordes</b>: los contornos de las formas, encontrados por detección de bordes.</li>
<li><b>Autotrace: colores</b>: colores trazados con Autotrace en lugar de Potrace: curvas menos
numerosas y más sueltas.</li>
<li><b>Autotrace: línea central</b>: líneas sencillas por el centro de los trazos (escritura a
mano, dibujos de líneas) en lugar de contornos: lo que los programas de CAD y de corte esperan de
un dibujo (guardadas como DXF, son polilíneas abiertas). Solo lo que es más oscuro que el
<b>Umbral</b> (más claro, con <b>Invertir</b>) se convierte en líneas, así que las zonas grises
de un dibujo quedan fuera; las líneas conservan su color.</li>
</ul>
<p>Los dos modos de Autotrace trazan imágenes de hasta 65.535 píxeles de ancho y de alto (los
modos de Potrace no tienen ese límite), y <b>Ampliar antes</b> nunca pasa de ahí.</p>
<p class="tip">Una línea más fina que un píxel puede ser tan clara como una zona gris de la
imagen: entonces ningún Umbral conserva la línea y deja fuera el gris. Amplíe la imagen en un
editor de fotos, o borre la zona gris (vea <a href="#erasing">Borrar partes de la
imagen</a>).</p>

<h3 id="updating-the-svg">Actualizar el SVG</h3>
<p class="shortcut">F5</p>
<p class="where">Pestaña Inicio, Trazar; menú Trazar</p>
<p>Con <b>Trazar &gt; Actualizar automáticamente</b> activado (al principio), el SVG se traza de
nuevo cada vez que cambia un ajuste. Desactívelo para cambiar antes varios ajustes, y luego use
<b>Trazar &gt; Actualizar ahora</b> (F5).</p>
<p>Una imagen grande (de más de 3 megapíxeles) muestra primero una vista previa rápida, trazada
a partir de una copia más pequeña, mientras se traza la imagen entera; la barra de estado lo
dice, y guardar y <b>Copiar SVG</b> esperan al SVG de la imagen entera.</p>

<h2 id="settings">Ajustes</h2>

<h3 id="the-settings-panel">El panel de ajustes</h3>
<p class="where">El lado derecho de la ventana</p>
<p>El panel muestra los ajustes del modo elegido, en grupos. Junto a cada número está su
intervalo (como <i>0&#8211;1</i>), del menor al mayor; su información emergente también lo dice.
Los ajustes se guardan para la próxima vez.</p>
<p>La rueda del ratón desplaza el panel incluso sobre un número o una lista: estos cambian con
la rueda solo después de hacer clic en ellos.</p>

<h3 id="layers">Capas</h3>
<ul>
<li><b>Colores</b> (o <b>Grises</b>, <b>Escalones</b>): cuántos trazar, contando el fondo.</li>
<li><b>Suavizar</b>: iguala el ruido, las manchas de JPEG y la textura antes de elegir los
colores, manteniendo nítidos los bordes.</li>
<li><b>Apilar</b>: cada capa de color cubre también el área de las capas de encima, para que no
se vean huecos entre colores. Desactivado: las capas se colocan una al lado de otra.</li>
<li><b>Fondo</b>: <b>Conservar</b> traza el fondo como cualquier color. <b>Quitar</b> omite el
fondo de la imagen alrededor de la imagen: su parte transparente cuando su borde la tiene; si
no, el color que tiene la mayor parte de su borde, claro u oscuro. El SVG es transparente ahí, y
ese color dentro de las formas (el blanco dentro de las letras de un logotipo) se queda.
<b>Quitar, también dentro</b> omite ese color en todas partes, así que los huecos dentro de las
formas también son transparentes. (Escalones de brillo: se omite la capa de abajo. Autotrace
siempre omite el blanco, o con Quitar, el color del fondo, en todas partes.)</li>
</ul>

<h3 id="threshold">Umbral e Invertir</h3>
<p class="where">El grupo Escaneo (Blanco y negro, Autotrace: línea central)</p>
<ul>
<li><b>Umbral</b>: todo lo que es más oscuro se traza. En un dibujo con zonas grises,
<b>Ajustes automáticos</b> lo pone justo por debajo del gris.</li>
<li><b>Invertir</b>: traza las partes claras en lugar de las oscuras.</li>
</ul>

<h3 id="curves">Curvas</h3>
<ul>
<li><b>Motas</b>: elimina manchas de hasta este número de píxeles.</li>
<li><b>Suavizar esquinas</b>: 0 mantiene todas las esquinas en punta; más alto las
redondea.</li>
<li><b>Optimizar</b>: une segmentos de curva (archivos más pequeños); <b>Tolerancia</b> es cuánto
puede mover eso la curva.</li>
</ul>

<h3 id="snap-shapes">Ajustar formas</h3>
<p class="where">El grupo Curvas (no en los modos de Autotrace)</p>
<p><b>Ajustar formas</b> (desactivado al principio): los bordes casi rectos se vuelven rectas,
las líneas a menos de 1,5 grados de la horizontal o la vertical se vuelven exactamente
horizontales o verticales, y las formas redondas a menos de medio píxel de un círculo o de una
elipse (de ejes horizontal y vertical) se vuelven perfectas. Para máquinas de corte, láseres, CAD
y logotipos limpios: menos nodos, y las esquinas rectas siguen rectas.</p>
<p>Puede mover un borde hasta medio píxel e iguala un dibujo que era un poco irregular a
propósito, así que lo activa usted: los ajustes automáticos lo dejan como está.</p>

<h3 id="autotrace-settings">Ajustes de Autotrace</h3>
<p class="where">El grupo Autotrace (Autotrace: colores, Autotrace: línea central)</p>
<ul>
<li><b>Umbral de error</b>: cuánto puede alejarse una curva del contorno, en píxeles.</li>
<li><b>Pasadas de filtro</b>: cuánto se suavizan los contornos antes de ajustar las
curvas.</li>
<li><b>Conservar el grosor de las líneas</b> (línea central): da a cada línea el grosor que tiene
en la imagen (el grosor del trazo del SVG, con extremos redondeados; también en el PDF y el
EPS). Desactivado: líneas de un píxel.</li>
</ul>

<h3 id="enlarge-first">Ampliar antes</h3>
<p class="where">El grupo Tamaño</p>
<p><b>Ampliar antes</b> traza la imagen a 2 o 4 veces su tamaño, para curvas más suaves en
imágenes pequeñas. <b>Automático</b> hace 2 veces en imágenes de menos de 1000 píxeles. El SVG
conserva el tamaño de la imagen en todo caso. Una imagen nunca se amplía más allá de 40
megapíxeles (una imagen grande no gana nada con ello); la barra de estado dice cuánto se
amplió.</p>

<h3 id="reset-settings">Restablecer ajustes</h3>
<p class="where">Trazar &gt; Restablecer ajustes; el botón Restablecer ajustes bajo el panel; la
flecha del grupo Trazar de la pestaña Inicio</p>
<p><b>Trazar &gt; Restablecer ajustes</b> devuelve todos los ajustes a como empezaron, y borra
las ediciones de color.</p>

<h2 id="picture-and-colors">La imagen y sus colores</h2>

<h3 id="the-tools">Las herramientas</h3>
<p class="shortcut">Esc</p>
<p class="where">Pestañas Inicio e Imagen, Herramientas; menú Trazar</p>
<p>Lo que hace un clic o un arrastre sobre la imagen depende de la herramienta activa, una de
tres. Esc vuelve a <b>Seleccionar colores</b>.</p>
<ul>
<li><b>Trazar &gt; Seleccionar colores</b> (activa al principio): un clic en la imagen o en el
SVG selecciona el color trazado ahí, y un arrastre mueve la imagen (vea <a
href="#selecting-colors">Seleccionar colores</a>).</li>
<li><b>Trazar &gt; Recortar imagen</b> (Ctrl+R): arrastre sobre la parte de la imagen que quiere
trazar (vea <a href="#cropping">Recortar</a>).</li>
<li><b>Trazar &gt; Borrar en la imagen</b> (Ctrl+E): arrastre sobre la imagen para borrar lo que
no debe trazarse (vea <a href="#erasing">Borrar partes de la imagen</a>).</li>
</ul>

<h3 id="selecting-colors">Seleccionar colores</h3>
<p class="shortcut">Ctrl+clic</p>
<p class="where">El cuadro Colores del panel de ajustes (Colores, Grises, Autotrace:
colores)</p>
<p>El cuadro <b>Colores</b> muestra los colores con los que se traza el SVG, una muestra cada
uno. Haga clic en una muestra para seleccionar su color, y Ctrl+clic en más para seleccionarlos
también (Ctrl+clic en una seleccionada la deselecciona). Con la herramienta
<b>Seleccionar colores</b> activa, hacer clic en la imagen o en el SVG hace lo mismo con el
color trazado ahí;
la barra de estado dice qué color selecciona un clic ahí antes de hacerlo.</p>
<p>Los colores seleccionados se marcan en el SVG, todo lo demás atenuado, hasta que no
seleccione ninguno: <b>Colores &gt; No seleccionar ningún color</b>, o Esc.</p>

<h3 id="editing-colors">Cambiar, combinar y omitir colores</h3>
<p class="where">Pestaña Imagen, Colores; menú Colores; el cuadro Colores; la barra encima de la
imagen; clic derecho en una muestra, en la imagen o en el SVG</p>
<ul>
<li><b>Colores &gt; Cambiar color...</b> traza los colores seleccionados con otro color que
usted elige: las formas se quedan, solo cambia su color.</li>
<li><b>Colores &gt; Combinar colores...</b> traza dos o más colores seleccionados como un solo
color, en una sola capa: elija cuál de ellos en la lista que abre (el más grande primero), u
<b>Otro color...</b>. Los colores combinados se muestran como una sola muestra.</li>
<li><b>Colores &gt; Omitir</b> (Supr) los deja fuera: el SVG es transparente ahí. Su muestra
aparece tachada; selecciónela y use <b>Recuperar</b> para trazarla de nuevo, con su propio
color.</li>
<li><b>Colores &gt; Restablecer colores</b> deshace las ediciones de los colores seleccionados,
o de todos cuando no hay ninguno seleccionado.</li>
</ul>
<p class="tip">Para una imagen con demasiados tonos del mismo color, combine los tonos que no
necesita separados, en lugar de bajar el número de colores de toda la imagen.</p>

<h3 id="the-background-swatch">La muestra del fondo</h3>
<p>El fondo (el color alrededor de la imagen, o su parte transparente: lo que
<b>Fondo: Quitar</b> omite) tiene una muestra propia, con un marco discontinuo, aunque el mismo
color esté
también dentro de la imagen (el blanco dentro de una letra): editar uno deja el otro como está.
Hacer clic en el fondo selecciona su muestra, y hacer clic en ese color dentro de la imagen, la
otra. (Las opciones <code>--recolor</code> y <code>--leave-out</code> de la línea de comandos
cambian un color en todas partes, también en el fondo.)</p>

<h3 id="when-colors-change">Cuando se eligen de nuevo los colores</h3>
<p>La imagen en sí nunca cambia, y las ediciones de color son para la imagen que se muestra: una
imagen nueva empieza sin ellas, y <b>Trazar &gt; Restablecer ajustes</b> las borra. Se siguen
aplicando cuando se eligen de nuevo los colores (otro número de colores, Suavizar, un recorte,
Ajustes automáticos): cada edición va al color más cercano a aquel en el que se hizo (a menos de
24 niveles). Una edición que ya no corresponde a ningún color se conserva, y el cuadro Colores
lo dice; vuelve a aplicarse si ese color reaparece. La barra de estado dice cuántos colores
están editados.</p>

<h3 id="cropping">Recortar</h3>
<p class="shortcut">Ctrl+R, Ctrl+Mayús+R</p>
<p class="where">Pestañas Inicio e Imagen, Herramientas y Recortar; menú Trazar</p>
<p>Para trazar solo una parte de una imagen (el dibujo de una captura de pantalla, sin las barras
de herramientas del programa alrededor; un logotipo de varios):</p>
<ol>
<li>Use <b>Trazar &gt; Recortar imagen</b> (Ctrl+R).</li>
<li>Arrastre sobre esa parte en el lado izquierdo.</li>
</ol>
<p>Solo esa parte se muestra y se traza, y el SVG tiene su tamaño. Con
<b>Ajustes automáticos para imágenes nuevas</b> activado, los ajustes automáticos se eligen para
esa parte. Recorte de
nuevo para recortar más; Esc o <b>Cancelar</b> en la barra dejan de recortar antes de arrastrar.
<b>Trazar &gt; Quitar recorte</b> (Ctrl+Mayús+R) devuelve la imagen entera.</p>

<h3 id="erasing">Borrar partes de la imagen</h3>
<p class="shortcut">Ctrl+E, Ctrl+Mayús+E</p>
<p class="where">Pestañas Inicio e Imagen, Herramientas y Borrador; menú Trazar</p>
<p>Para dejar algo fuera del trazado (una marca de agua, una mancha, un texto junto a un
logotipo, una marca suelta):</p>
<ol>
<li>Use <b>Trazar &gt; Borrar en la imagen</b> (Ctrl+E). Un círculo bajo el ratón muestra el
borrador, tan grande como lo que borra.</li>
<li>Arrastre sobre lo que quiere dejar fuera en el lado izquierdo. Se vuelve transparente, como
el fondo de una imagen transparente, y el SVG se actualiza al soltar.</li>
<li>Pulse <b>Listo</b> en la barra, Ctrl+E de nuevo o Esc para dejar de borrar.</li>
</ol>
<p>Con <b>Fondo: Quitar</b> lo borrado se omite; con <b>Conservar</b>, se traza en blanco. El
control de <b>Tamaño</b> de la barra, <b>Trazar &gt; Borrador más pequeño</b> ([) y
<b>Trazar &gt; Borrador más grande</b> (]) cambian el tamaño del borrador; el botón central del
ratón
sigue moviendo la imagen.</p>
<p><b>Edición &gt; Deshacer</b> devuelve los trazos uno por uno, y
<b>Trazar &gt; Restaurar la imagen</b> (Ctrl+Mayús+E) devuelve todo lo borrado. El archivo de la
imagen nunca cambia; una
imagen nueva empieza sin nada borrado. Borrar funciona también con un recorte (se conserva al
recortar o al quitar el recorte).</p>

<h3 id="undo">Deshacer y Rehacer</h3>
<p class="shortcut">Ctrl+Z, Ctrl+Mayús+Z</p>
<p class="where">Pestaña Inicio, Edición; menú Edición</p>
<p><b>Edición &gt; Deshacer</b> vuelve al SVG anterior, tal como se trazó: sus ajustes,
ediciones de color, recorte y lo borrado. <b>Edición &gt; Rehacer</b> avanza de nuevo
(Ctrl+Mayús+Z; en Windows, también Ctrl+Y). Se puede volver a cualquier SVG trazado para la
imagen que se muestra; un cambio hecho después de Deshacer descarta lo que Rehacer habría
devuelto, y una imagen nueva empieza de cero.</p>

<h2 id="looking-at-the-result">Ver el resultado</h2>

<h3 id="shapes-and-nodes">Formas y nodos</h3>
<p>Encima del SVG: su tamaño, tal como se guarda, cuántas formas tiene y cuántos <b>nodos</b>
(los puntos por los que pasan sus contornos). La barra de estado dice lo mismo.</p>
<p class="tip">Una máquina de corte gira en cada nodo, y con menos nodos corta más limpio. Para
tener menos, suba <b>Tolerancia</b>, <b>Suavizar esquinas</b> o <b>Motas</b>, active
<b>Ajustar formas</b>, o use menos colores.</p>

<h3 id="show-colors-to-trace">Mostrar los colores a trazar</h3>
<p class="shortcut">Ctrl+T</p>
<p class="where">Pestaña Ver, Mostrar; menú Ver</p>
<p>El lado izquierdo muestra la imagen; <b>Ver &gt; Mostrar los colores a trazar</b> la muestra
con sus colores reducidos, tal como se trazará.</p>

<h3 id="show-outlines">Mostrar contornos</h3>
<p class="shortcut">Ctrl+L</p>
<p class="where">Pestaña Ver, Mostrar; menú Ver</p>
<p><b>Ver &gt; Mostrar contornos</b> muestra el SVG como sus contornos, líneas oscuras finas, con
sus nodos como cuadraditos azules (con un zoom del 150% o más, o cuando no hay más de 3.000):
para ver por dónde irá una máquina de corte, y qué cambian Ajustar formas, Tolerancia y
Motas.</p>

<h3 id="zooming">Acercar y mover</h3>
<p class="shortcut">Ctrl+0, Ctrl+1, Ctrl++, Ctrl+-</p>
<p class="where">Pestaña Ver, Zoom; menú Ver</p>
<p>Los dos lados se acercan y se mueven juntos. La rueda del ratón mueve la imagen arriba y
abajo (Mayús+rueda: a los lados), Ctrl+rueda hace zoom, y un arrastre la mueve.
<b>Ver &gt; Ajustar a la ventana</b> (Ctrl+0), <b>Ver &gt; Tamaño real</b> (Ctrl+1),
<b>Ver &gt; Acercar</b> (Ctrl++) y <b>Ver &gt; Alejar</b> (Ctrl+-) hacen lo mismo desde el
teclado.</p>

<h2 id="saving">Guardar</h2>

<h3 id="saving-a-file">Guardar un archivo</h3>
<p class="shortcut">Ctrl+Mayús+S, Ctrl+S</p>
<p class="where">Pestaña Inicio, Guardar; menú Archivo</p>
<p>Elija el tipo de archivo con su comando: <b>Archivo &gt; Guardar como SVG...</b>
(Ctrl+Mayús+S), <b>Archivo &gt; Guardar como PDF...</b>, <b>Archivo &gt; Guardar como EPS...</b>,
<b>Archivo &gt; Guardar como DXF...</b>, <b>Archivo &gt; Guardar como PNG...</b> o
<b>Archivo &gt; Guardar como JPG...</b>. Cada uno pregunta dónde, con la extensión del nombre ya
puesta (nunca la imagen que abrió: un PNG trazado de un PNG se ofrece con su nombre y -traced).
En la cinta, <b>Guardar como</b> guarda el tipo que muestra, y su flecha lista los seis;
entonces muestra el último usado.</p>
<p><b>Archivo &gt; Guardar...</b> (Ctrl+S) pregunta la primera vez (con el tipo guardado la
última vez), y luego guarda de nuevo en el mismo archivo.</p>

<h3 id="kinds-of-file">Qué tipo de archivo</h3>
<ul>
<li><b>SVG</b>: para editores vectoriales (Inkscape, Illustrator, Affinity), máquinas de corte
(Cricut Design Space, Silhouette Studio) y páginas web.</li>
<li><b>PDF</b> y <b>EPS</b>: una página del tamaño de la imagen, en sus colores, para imprentas,
rotulistas, Illustrator y programas que no leen SVG.</li>
<li><b>DXF</b>: para programas de CAD, láser, CNC y corte de vinilo (LightBurn, AutoCAD,
LibreCAD, Fusion): los contornos de cada forma como líneas (las curvas se convierten en tramos
rectos cortos, a menos de 0,025 mm de ellas), una capa por color.</li>
<li><b>PNG</b> y <b>JPG</b>: el trazado como imagen, dibujado como lo muestra el lado del SVG,
con bordes limpios, para programas y sitios que aceptan imágenes y no SVG (un documento, una
diapositiva, una subida a una web). Un PNG es transparente donde se omitió el fondo
(<b>Fondo</b>: <b>Quitar</b>, vea <a href="#the-settings-panel">El panel de ajustes</a>): una
forma rápida de quitarle el fondo a un logotipo. Un JPG no puede ser transparente, así que ahí
es blanco.</li>
</ul>
<p class="tip">Un DXF no puede guardar colores de relleno, solo contornos, y no dice su unidad:
está en milímetros, o en pulgadas cuando el <b>Ancho al guardar</b> está en pulgadas, así que
elija esa unidad cuando un programa la pida.</p>

<h3 id="groups-and-layers">Los colores como grupos y capas</h3>
<p>Cada color es un grupo propio, con el nombre de su color (una capa de Inkscape; en un DXF, una
capa como COLOR_B2002D): los programas que muestran los grupos listan los colores en lugar de
cientos de formas sueltas. (En los modos de Autotrace un color puede volver a aparecer encima de
otro, y recibe un segundo grupo, para que las formas sigan en su orden.)</p>

<h3 id="saved-width">Ancho al guardar</h3>
<p class="where">El grupo Tamaño del panel de ajustes</p>
<p><b>Ancho al guardar</b> fija el tamaño del archivo: <b>Píxeles de la imagen</b> conserva el
tamaño propio de la imagen, 96 píxeles por pulgada (como los cuentan los navegadores, Inkscape e
Illustrator), o dé un ancho en <b>Pulgadas</b> o <b>Milímetros</b> y el alto lo sigue. La línea
de debajo muestra el tamaño que tendrán los archivos. Un PNG o JPG tiene los píxeles de la
imagen o, con un ancho en pulgadas o milímetros, 300 píxeles por pulgada (la línea dice cuántos
píxeles son; como mucho 16.000 píxeles por lado y 64 megapíxeles, con menos por pulgada para un
tamaño mayor). Solo cambia lo que se guarda (y se copia),
no el trazado, y se conserva para la próxima vez.</p>

<h3 id="copy-svg">Copiar SVG</h3>
<p class="shortcut">Ctrl+Mayús+C</p>
<p class="where">Pestaña Inicio, Guardar; menú Archivo</p>
<p><b>Archivo &gt; Copiar SVG</b> pone el SVG en el portapapeles, con el ancho al guardar, para
pegarlo directamente en Inkscape, Illustrator u otro programa.</p>

<h2 id="many-pictures">Varias imágenes a la vez</h2>

<h3 id="convert-many-pictures">Convertir varias imágenes</h3>
<p class="shortcut">Ctrl+Mayús+O</p>
<p class="where">Pestaña Inicio, Archivo; menú Archivo</p>
<p><b>Archivo &gt; Convertir varias imágenes...</b> traza y guarda una lista de imágenes de una
vez. También se abre cuando elige varias imágenes en <b>Abrir imagen</b>, o arrastra varias
imágenes (o una carpeta) a la ventana.</p>
<ol>
<li>Añada imágenes con <b>Añadir imágenes...</b>, <b>Añadir una carpeta...</b> (las imágenes que
contiene, no los archivos SVG, PDF, EPS o DXF) o arrastrándolas a la lista.</li>
<li>Elija los <b>Ajustes</b>: <b>Ajustes automáticos para cada imagen</b> (cada una recibe los
ajustes que le convienen, como al abrirla, con <b>Ajustar formas</b> como usted lo puso), o
<b>Los ajustes que se ven ahora</b>, los mismos para todas (no las ediciones de color, que son
para la imagen que se muestra, ni su recorte).</li>
<li>Elija <b>Guardar como</b>: SVG, PDF, EPS, DXF, PNG o JPG, con el <b>Ancho al guardar</b>
fijado en Tamaño (todas las imágenes con ese ancho, o cada una con su propio tamaño en píxeles).
Un PNG guardado junto a una imagen PNG recibe su nombre con -traced, nunca el de la imagen.</li>
<li>Elija <b>Guardar en</b>: junto a cada imagen, con su nombre, o en una carpeta. Los archivos
que ya existen se saltan salvo que <b>Reemplazar los archivos que ya existen</b> esté
activado.</li>
<li>Pulse <b>Convertir</b>.</li>
</ol>
<p>La lista dice qué pasó con cada imagen: guardada, con sus formas y nodos; saltada; o por qué
falló (la siguiente se hace igualmente). <b>Detener</b> para en el acto (la imagen que se está
trazando no se guarda, y las demás no se hacen). <b>Abrir la carpeta</b> muestra los archivos.
La ventana sigue usable mientras trabaja.</p>

<h3 id="command-line">Línea de comandos</h3>
<p>El mismo trazado funciona desde un símbolo del sistema, para scripts y muchos archivos a la
vez (en Windows, <code>kanzonassvg-cli.exe</code> en la carpeta del programa). Ejecútelo con
<code>--help</code> para ver todas las opciones. Por ejemplo:</p>
<p><code>kanzonassvg-cli --colors 4 *.png -o svgs</code><br>
<code>kanzonassvg-cli logo.png -o logo.dxf --width 100mm</code><br>
<code>kanzonassvg-cli logo.jpg -o logo.png --background remove --width 4in</code></p>
<p>La extensión elige el tipo de archivo; <code>--format pdf</code> lo elige para muchos
archivos; <code>--width</code> admite <code>in</code> o <code>mm</code>. <code>--crop
X,Y,W,H</code> recorta; <code>--list-colors</code>, <code>--recolor FROM=TO</code> y
<code>--leave-out COLOR</code> editan colores. La línea de comandos siempre está en inglés.</p>

<h2 id="language">Idioma</h2>

<h3 id="choosing-the-language">Elegir el idioma</h3>
<p class="where">Ver &gt; Idioma</p>
<p><b>Ver &gt; Idioma</b>: <b>Automático (el del sistema)</b>, <b>English</b> o <b>Español</b>.
KanzonasSVG cambia la próxima vez que se abre: sus menús, ajustes, mensajes, este manual, y los
botones y cuadros de diálogo propios de Qt.</p>

<h2 id="updates">Actualizaciones y privacidad</h2>

<h3 id="checking-for-updates">Buscar actualizaciones</h3>
<p class="where">Menú Ayuda; pestaña Ver, Ayuda</p>
<p><b>Cuándo pregunta</b>: KanzonasSVG pregunta a GitHub si hay una versión más nueva la primera
vez que lo abre cada día (unos segundos después de abrirse), y a las 8 de la mañana si está
abierto, según la hora de su computadora; nunca en otro momento. <b>Ayuda &gt; Buscar
actualizaciones automáticamente</b> lo desactiva (activado al principio).</p>
<p><b>Suspendida a las 8</b>: si queda abierto de noche en una computadora suspendida a las 8,
pregunta como mucho una hora después de que se reactive.</p>
<p><b>Una versión más nueva</b>: no se abre ninguna ventana: un aviso en la barra de estado lo
dice, con botones:</p>
<ul>
<li><b>Novedades</b> muestra lo que cambió desde su versión (las notas están en inglés).</li>
<li><b>Actualizar ahora</b> la actualiza (vea <a href="#updating">Actualizar</a>).</li>
<li><b>Descargar</b> abre la página de la versión.</li>
<li><b>Omitir esta versión</b> deja de avisar de esa versión.</li>
<li><b>Más tarde</b> oculta el aviso.</li>
</ul>
<p><b>Nada más nuevo</b>: la barra de estado lo dice unos segundos.</p>
<p><b>Sin conexión con GitHub</b> (sin conexión, sin respuesta, o el límite de GitHub para su red
alcanzado): un aviso en la barra de estado lo dice con palabras sencillas y se queda hasta que lo
cierre o una búsqueda funcione. <b>Reintentar</b> pregunta en el acto. No lo vuelve a intentar por
su cuenta.</p>
<p><b>Ayuda &gt; Buscar actualizaciones...</b> pregunta en el acto y contesta en un cuadro: las
novedades desde su
versión (las notas de cada versión más nueva), con <b>Actualizar ahora</b>, <b>Descargar</b> y
<b>Más tarde</b>, o que tiene la última versión.</p>

<h3 id="updating">Actualizar</h3>
<p><b>Actualizar ahora</b> (este, no <b>Trazar &gt; Actualizar ahora</b>, F5, que vuelve a trazar
la imagen) descarga la versión nueva, la comprueba con la suma de verificación que GitHub publica
con la versión (no se instala nada si no coinciden), cierra KanzonasSVG, pone la versión nueva
en su lugar y lo abre de nuevo. Sus ajustes se conservan.</p>
<ul>
<li>Instalado con el instalador, ejecuta el instalador nuevo sobre este (instalado para todos
los usuarios, Windows pide antes permisos de administrador).</li>
<li>Descomprimido de KanzonasSVG-windows.zip, reemplaza los archivos del programa en esa
carpeta.</li>
<li>La AppImage de Linux reemplaza su archivo.</li>
<li>Ejecutado desde su código fuente, KanzonasSVG no tiene <b>Actualizar ahora</b>:
<b>Descargar</b> abre la página de la versión.</li>
</ul>
<p class="tip">KanzonasSVG no pregunta si quiere guardar al cerrarse, así que guarde su SVG antes
de actualizar.</p>
<p>Si el instalador nuevo no pudo terminar (Windows mantuvo en uso uno de sus archivos),
KanzonasSVG lo dice la próxima vez que se abre y ofrece ejecutar de nuevo el instalador, con sus
ventanas, que muestran lo que lo impide.</p>

<h3 id="privacy">Privacidad</h3>
<p>Sus imágenes nunca salen de su computadora: KanzonasSVG las traza por sí mismo. Solo se
conecta a internet para buscar actualizaciones, pidiendo a GitHub su lista de versiones, y no
envía nada sobre usted ni sobre sus imágenes. No se descarga ni se instala nada hasta que hace
clic en <b>Actualizar ahora</b>; desactive
<b>Ayuda &gt; Buscar actualizaciones automáticamente</b> y no se conecta en absoluto salvo que use
<b>Ayuda &gt; Buscar actualizaciones...</b>.</p>

<h3 id="about">Acerca de KanzonasSVG</h3>
<p class="where">Menú Ayuda; pestaña Ver, Ayuda</p>
<p><b>Ayuda &gt; Acerca de KanzonasSVG</b> muestra la versión, de dónde viene el trazado y la
licencia.</p>

<h2 id="shortcuts">Atajos de teclado</h2>
<table width="100%" border="1" cellpadding="4" cellspacing="0">
<tr><th align="left">Teclas</th><th align="left">Comando</th></tr>
<tr><td>Ctrl+O</td><td>Abrir imagen</td></tr>
<tr><td>Ctrl+Mayús+O</td><td>Convertir varias imágenes</td></tr>
<tr><td>Ctrl+V</td><td>Pegar imagen</td></tr>
<tr><td>Ctrl+S</td><td>Guardar</td></tr>
<tr><td>Ctrl+Mayús+S</td><td>Guardar como SVG</td></tr>
<tr><td>Ctrl+Mayús+C</td><td>Copiar SVG</td></tr>
<tr><td>Ctrl+Q</td><td>Salir (Linux; en Windows, Alt+F4 cierra la ventana)</td></tr>
<tr><td>Ctrl+Z</td><td>Deshacer</td></tr>
<tr><td>Ctrl+Mayús+Z, o Ctrl+Y en Windows</td><td>Rehacer</td></tr>
<tr><td>F5</td><td>Actualizar ahora (vuelve a trazar la imagen)</td></tr>
<tr><td>Ctrl+Mayús+A</td><td>Ajustes automáticos</td></tr>
<tr><td>Esc</td><td>Volver a Seleccionar colores; después, no seleccionar ningún color</td></tr>
<tr><td>Ctrl+clic</td><td>Seleccionar más colores (una muestra, la imagen o el SVG)</td></tr>
<tr><td>Supr</td><td>Omitir los colores seleccionados</td></tr>
<tr><td>Ctrl+R</td><td>Recortar imagen</td></tr>
<tr><td>Ctrl+Mayús+R</td><td>Quitar recorte</td></tr>
<tr><td>Ctrl+E</td><td>Borrar en la imagen</td></tr>
<tr><td>Ctrl+Mayús+E</td><td>Restaurar la imagen</td></tr>
<tr><td>[ y ]</td><td>Borrador más pequeño, Borrador más grande</td></tr>
<tr><td>Ctrl+T</td><td>Mostrar los colores a trazar</td></tr>
<tr><td>Ctrl+L</td><td>Mostrar contornos</td></tr>
<tr><td>Ctrl+0</td><td>Ajustar a la ventana</td></tr>
<tr><td>Ctrl+1</td><td>Tamaño real</td></tr>
<tr><td>Ctrl++ y Ctrl+-</td><td>Acercar, Alejar</td></tr>
<tr><td>Ctrl+rueda</td><td>Zoom</td></tr>
<tr><td>Rueda, Mayús+rueda</td><td>Mover la imagen arriba y abajo, a los lados</td></tr>
<tr><td>Ctrl+F1</td><td>Contraer la cinta</td></tr>
<tr><td>F1</td><td>Manual del usuario</td></tr>
</table>
<p>En el manual: Ctrl+F el cuadro de búsqueda; Intro o F3 el siguiente lugar encontrado,
Mayús+Intro o Mayús+F3 el anterior; Alt+Izquierda y Alt+Derecha atrás y adelante; Ctrl+más y
Ctrl+menos el tamaño del texto.</p>
"""
