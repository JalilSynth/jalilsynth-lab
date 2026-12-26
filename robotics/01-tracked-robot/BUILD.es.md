# Arma el robot

Un robot de unos 167 mm de largo, 114 mm de ancho y 205 mm de alto. Tiene dos orugas con eslabones de verdad, una liga como motor, una cabeza que gira al avanzar y dos brazos que puedes acomodar.

> **Este diseño no se ha impreso ni probado.** Pide a alguien con experiencia que lo revise antes de usarlo.
> No es para menores de 3 años: tiene piezas pequeñas que se pueden tragar. Un adulto corta el filamento, pega y revisa. Todos los que estén cerca usan lentes al cortar.

![El interior del robot: la liga va de un poste al frente al eje de atrás](images/inside.jpg)

## Qué necesitas

| Qué | Cuánto |
|---|---|
| PETG de 1.75 mm | unos 335 g (chasis, orugas, ruedas, ejes, cuello y brazos) |
| PLA o PETG de 1.75 mm | unos 125 g (cuerpo, cabeza y pasadores) |
| Ligas | dos de 80 x 1.6 mm, o una de 90 x 3 mm, y una chica para la cabeza |
| Pegamento para plástico | unas gotas |
| Plumón negro permanente | para los ojos |

Herramientas: pinzas de corte, pinzas de punta, regla, lima o lija y lentes de seguridad.

## Imprime primero la prueba

Imprime `print/TEST-FIRST.stl`: 4 eslabones, 1 eje y 1 rueda motriz. Empuja un pedazo de filamento por la bisagra con los dedos. El eslabón debe girar por su propio peso.

Si queda duro, el agujero debe ser mayor que sus 2.3 mm. Si baila, menor. Sube `source/eslabon.part` a Claude 3D Builds y pídele esa medida.

## Imprime las piezas

Los tres archivos `print/plate-*.3mf` traen todo el juego en camas de 256 x 256 mm. Para imprimir cada pieza de su color, usa `print/parts/`. Los archivos ya vienen acostados del lado correcto.

| Archivo | Pieza | Cuántas | Material | Paredes y relleno | Color en las imágenes |
|---|---|---|---|---|---|
| chassis | Chasis | 1 | PETG | 4 paredes, 20 % | verde |
| body | Cuerpo | 1 | PLA o PETG | 2 paredes, 10 % | verde |
| neck | Cuello | 1 | PETG | 4 paredes, 40 % | coral |
| head | Cabeza | 1 | PLA o PETG | 3 paredes, 10 %, capas de 0.16 mm | crema |
| axle | Eje | 6 | PETG | 4 paredes, 60 % | crema |
| sprocket | Rueda motriz | 2 | PETG | 4 paredes, 40 % | coral |
| road-wheel | Rueda de apoyo | 6 | PETG | 3 paredes, 15 % | verde |
| idler-wheel | Rueda tensora | 2 | PETG | 3 paredes, 15 % | verde |
| tension-bushing | Buje tensor | 2 | PETG | 4 paredes, 60 % | coral |
| upper-arm | Brazo | 2 | PETG | 4 paredes, 40 % | coral |
| forearm | Antebrazo con mano | 2 | PETG | 4 paredes, 40 % | crema |
| track-link | Eslabón | 44 | PETG | 3 paredes, 40 % | negro |

Está pensado para imprimirse sin soportes.

## Ármalo

1. **Corta el filamento.** 44 tramos de 26 mm para las orugas, 15 de 13 mm y 1 de 22 mm. Endereza cada uno y redondea las puntas con la lima. Corta apuntando hacia una caja, porque los pedacitos saltan.
2. **Mete los dos bujes tensores** por fuera. Pon las dos marcas hacia atrás: es la posición más floja.
3. **Pasa los tres ejes bajos.**
4. **Enrolla la liga chica** en el eje del centro, pegada a la pared, sobre unos 3 mm. Debe quedar 1 mm más alta que el eje. Esa liga hace girar la cabeza.
5. **Pasa el eje motriz y el eje de adelante.** El motriz va atrás, en el agujero alto, con su agujero corrido del mismo lado que el poste. El de adelante pasa por los dos bujes.
6. **Pon las seis ruedas de apoyo.** El lado plano del agujero coincide con el lado plano del eje, y el cubo va hacia el chasis.
7. **Pon las ruedas tensoras adelante y las motrices atrás.** Los lados planos alinean los dientes de las dos motrices.
8. **Asegura las ruedas.** Mete un tramo de 13 mm en cada agujero, por el lado redondo del eje, hasta que se atore. Pon una gota de pegamento donde entra. Jala cada rueda: ninguna debe salir.
9. **Arma las dos orugas.** Une 22 eslabones por oruga con los tramos de 26 mm. Empuja cada tramo con las pinzas hasta que se atore en el lado cerrado y quede al ras. Pon una gota de pegamento solo en la entrada. La bisagra debe seguir girando.
10. **Cierra y tensa las orugas.** Rodea las ruedas con las guías hacia adentro y mete el último pasador, con el lado cerrado hacia afuera. Presiona a la mitad del tramo de arriba: debe bajar entre 3 y 6 mm. Para tensar, saca la rueda tensora y gira los dos bujes lo mismo, un lado del octágono a la vez. Cuando quede bien, pega el último pasador y las ruedas tensoras.
11. **Para el cuello**, con el disco apoyado sobre la liga chica.
12. **Engancha la liga motriz.** Mete un tramo de 13 mm en el agujero corrido del eje motriz. Pasa la liga por la garganta del poste y por ese gancho.
13. **Baja el cuerpo.** El cuello sale por arriba y las dos pestañas atraviesan la cubierta. Mete un tramo de 13 mm en cada pestaña. Estos dos no se pegan: por aquí se abre para cambiar la liga.
14. **Pon los brazos.** El eje entra con el lado plano hacia abajo. Los hombros aprietan solos y los codos entran a presión: empuja derecho.
15. **Pinta los ojos y pon la cabeza.** Pinta de negro el fondo plano de cada ojo. Pon la cabeza en el cuello y asegúrala por la nuca con el tramo de 22 mm y una gota de pegamento.

## Hazlo andar

Jala cada pasador, rueda y brazo. Si algo está flojo, no lo uses.

Aprieta suave hacia abajo y ruédalo hacia atrás unos 50 cm. Son 4 vueltas del eje motriz, y no más de 4. Suéltalo en el piso. No acerques los dedos a las orugas, y guárdalo sin cuerda.

## ¿Te ve?

No. La cara está hundida, como el interior de una máscara, y tu cerebro insiste en leerla como una cara normal. A unos metros, con luz pareja y un ojo cerrado, parece que te sigue. En las imágenes de computadora se nota hasta unos 25° a cada lado. Es una ilusión óptica: este robot no tiene cámara ni sensores.
