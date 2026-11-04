"""
Serie "Autores que inspiran StoiCom": un video corto por autor con quién es, su idea central y cómo aplicarla hoy.

Reglas: solo datos verificables sobre cada autor (obra, oficio), sin citas inventadas.
A los autores vivos no se les representa con su rostro: las imágenes son simbólicas, con la estética de la marca.
"""

from curated_plans import VideoPlan, Scene

AUTHOR_PLANS = {
    "seneca": VideoPlan(
        hook_text="SÉNECA SE JUZGABA CADA NOCHE",
        scenes=[
            Scene(narration="Séneca fue filósofo estoico y consejero de Nerón, en el centro del poder de Roma.", image_subject="Weathered white marble bust of the Roman philosopher Seneca, austere and composed, golden side light"),
            Scene(narration="Cada noche, antes de dormir, repasaba su día entero. Qué hice mal, qué hice bien, qué puedo corregir.", image_subject="Ancient oil lamp burning on a dark stone desk beside an open scroll at night"),
            Scene(narration="Sin castigarse y sin justificarse. Como un juez justo con su propio caso.", image_subject="Bronze scales of justice perfectly balanced in a beam of golden light, pitch black background"),
            Scene(narration="Hazlo hoy con tus conversaciones: tres minutos antes de dormir. Así entrenamos en StoiCom.", image_subject="Marble hand writing on a wax tablet by candlelight, chiaroscuro"),
        ],
        social_caption="Séneca repasaba su día cada noche como un juez justo: sin castigo y sin excusas. Tres minutos bastan. #seneca #estoicismo #autoconocimiento #habitos #comunicacion",
        reddit_title="El examen nocturno de Séneca aplicado a las conversaciones del día",
        reddit_body="Séneca describe una práctica sencilla: antes de dormir, revisar el propio día como un juez imparcial, sin indulgencia y sin castigo. Aplicado a la comunicación, sirve para notar dónde interrumpimos, dónde nos justificamos o qué dijimos de más. Bastan unos minutos y una pregunta: ¿qué conversación repetiría distinto? ¿Alguien tiene una rutina parecida al final del día?",
    ),
    "marco_aurelio": VideoPlan(
        hook_text="EL EMPERADOR QUE ESCRIBÍA SOLO PARA SÍ",
        scenes=[
            Scene(narration="Marco Aurelio fue emperador de Roma. Sus Meditaciones no eran un libro: eran notas para sí mismo.", image_subject="Imposing white marble bust of the emperor Marcus Aurelius with curly beard, golden key light, pitch black background"),
            Scene(narration="Una de sus ideas cambió la forma de enfrentar los problemas: lo que se interpone en el camino se convierte en el camino.", image_subject="Ancient stone road blocked by a large boulder, golden light falling on the obstacle"),
            Scene(narration="Esa conversación que estás evitando no es el obstáculo. Es exactamente lo que tienes que entrenar.", image_subject="Narrow stone passage in darkness opening into warm golden light at the end"),
            Scene(narration="Escríbela hoy, como él: para ti, sin público. En StoiCom la convertimos en práctica diaria.", image_subject="Marble hand resting on an ancient leather-bound notebook beside a candle, chiaroscuro"),
        ],
        social_caption="Marco Aurelio escribía para sí mismo, no para publicar. Y lo que se interpone en el camino se convierte en el camino. #marcoaurelio #estoicismo #meditaciones #disciplina #comunicacion",
        reddit_title="'Lo que se interpone en el camino se convierte en el camino' aplicado a conversaciones difíciles",
        reddit_body="En las Meditaciones, Marco Aurelio plantea que el impedimento a la acción puede convertirse en el material de la acción. Llevado a la comunicación: la conversación que más evitamos suele ser justo la que más necesitamos practicar. Escribir sobre ella antes, sin pensar en nadie más, ayuda a ordenarla. ¿Qué conversación llevan tiempo posponiendo?",
    ),
    "epicteto": VideoPlan(
        hook_text="NACIÓ ESCLAVO Y ENSEÑÓ A SER LIBRE",
        scenes=[
            Scene(narration="Epicteto nació esclavo. Después fue uno de los maestros estoicos más influyentes.", image_subject="Broken ancient iron shackles resting on a stone floor in a beam of golden light"),
            Scene(narration="Su lección central: unas cosas dependen de ti y otras no. Tus juicios dependen de ti. Lo que el otro piense, no.", image_subject="Two marble hands, one open and one closed, under a single golden key light, pitch black background"),
            Scene(narration="Antes de una conversación tensa, separa las dos listas. Tu tono, tus palabras y tu escucha. Lo demás, suéltalo.", image_subject="Ancient wax tablet divided into two columns of carved marks, warm amber light"),
            Scene(narration="Ahí empieza la calma que el otro percibe. Eso entrenamos en StoiCom.", image_subject="Serene white marble bust of the philosopher Epictetus in calm stillness, golden rim light"),
        ],
        social_caption="Epicteto nació esclavo y enseñó que lo único verdaderamente tuyo son tus juicios. Antes de hablar, separa lo que depende de ti. #epicteto #estoicismo #control #comunicacion #calma",
        reddit_title="La dicotomía del control de Epicteto antes de una conversación tensa",
        reddit_body="Epicteto empieza su Enquiridión distinguiendo entre lo que depende de nosotros y lo que no. Antes de una conversación difícil puede servir hacer esa lista literalmente: tono, palabras y escucha por un lado; la reacción del otro por el otro. Concentrarse en la primera columna suele bajar la ansiedad. ¿Les funciona separar así lo que controlan?",
    ),
    "chris_voss": VideoPlan(
        hook_text="NEGOCIABA SECUESTROS PARA EL FBI",
        scenes=[
            Scene(narration="Chris Voss fue negociador de secuestros del FBI y escribió Rompe la barrera del no.", image_subject="Old black rotary telephone on a dark wooden table under a single harsh golden lamp, tense atmosphere, no people"),
            Scene(narration="Su método se llama empatía táctica: no es estar de acuerdo, es demostrar que entiendes lo que el otro siente.", image_subject="Two empty chairs facing each other across a small table in a dark room, warm golden light between them"),
            Scene(narration="Dos herramientas para hoy: repite sus últimas palabras como pregunta, y nombra la emoción que notas. Luego calla.", image_subject="Ancient bronze mirror reflecting a candle flame on a dark stone table"),
            Scene(narration="Si funciona con un secuestrador, funciona en tu próxima reunión. En StoiCom lo practicamos cada semana.", image_subject="Wooden conference table with a single burning candle in a dark room, golden dust in the air"),
        ],
        social_caption="Chris Voss negociaba secuestros para el FBI. Su clave: demostrar que entiendes lo que el otro siente, aunque no estés de acuerdo. #chrisvoss #negociacion #empatia #comunicacion #liderazgo",
        reddit_title="La empatía táctica de Chris Voss fuera de una negociación de rehenes",
        reddit_body="Chris Voss, exnegociador del FBI, llama empatía táctica a demostrar que uno entiende la perspectiva y la emoción del otro sin necesariamente estar de acuerdo. Sus herramientas más simples son repetir las últimas palabras de la otra persona en tono de pregunta y nombrar la emoción que se percibe, seguidas de silencio. ¿Alguien las ha usado en el trabajo o en la familia?",
    ),
    "carmine_gallo": VideoPlan(
        hook_text="LO QUE TIENEN LAS MEJORES CHARLAS TED",
        scenes=[
            Scene(narration="Carmine Gallo analizó cientos de charlas TED y escribió Hable como en TED.", image_subject="Empty ancient stone amphitheater stage under a single golden spotlight, pitch black background"),
            Scene(narration="Una de sus ideas: las grandes charlas son cortas. Dieciocho minutos como máximo, porque la atención se agota.", image_subject="Ancient hourglass with golden sand on a stone pedestal, dark background"),
            Scene(narration="Y se apoyan en tres ideas, no en diez. El cerebro recuerda tres cosas con facilidad.", image_subject="Three marble columns standing in a row under warm golden light, black background"),
            Scene(narration="En tu próxima presentación, recorta hasta quedarte con tres puntos. Así lo entrenamos en StoiCom.", image_subject="Marble sculptor's chisel resting beside three carved stone tablets, chiaroscuro"),
        ],
        social_caption="Carmine Gallo estudió las mejores charlas TED: cortas y con tres ideas, no con diez. Recorta tu próxima presentación. #carminegallo #oratoria #presentaciones #comunicacion #ted",
        reddit_title="La regla de tres y los 18 minutos de 'Hable como en TED'",
        reddit_body="En Hable como en TED, Carmine Gallo recoge patrones de charlas exitosas, entre ellos limitar la duración a unos 18 minutos y organizar el mensaje alrededor de tres ideas principales, porque es lo que la audiencia retiene con facilidad. ¿Cuántos puntos suelen tener sus presentaciones y cuántos recuerda la gente al final?",
    ),
    "julian_treasure": VideoPlan(
        hook_text="LOS SIETE PECADOS AL HABLAR",
        scenes=[
            Scene(narration="Julian Treasure es experto en sonido y dio una de las charlas TED más vistas sobre cómo hablar para que te escuchen.", image_subject="Ancient bronze lyre with vibrating strings in dramatic chiaroscuro"),
            Scene(narration="Habla de siete hábitos que hacen que la gente deje de escucharte: chismear, juzgar, la negatividad, quejarse, las excusas, exagerar y el dogmatismo.", image_subject="Seven ancient bronze oil lamps in a row, most of them extinguished, one still burning, dark background"),
            Scene(narration="Elige uno de los siete y vigílalo hoy en cada conversación.", image_subject="Close-up of a single candle flame steady in complete darkness, golden dust"),
            Scene(narration="No hace falta hablar más bonito. Hace falta dejar de restar. Eso entrenamos en StoiCom.", image_subject="Ancient marble ear sculpture lit by a warm golden beam, pitch black background"),
        ],
        social_caption="Julian Treasure resume siete hábitos que hacen que dejen de escucharte. Elige uno y vigílalo hoy. #juliantreasure #comunicacion #oratoria #escucha #ted",
        reddit_title="Los siete hábitos que, según Julian Treasure, hacen que la gente deje de escucharte",
        reddit_body="En su charla TED sobre cómo hablar para que la gente quiera escuchar, Julian Treasure enumera siete hábitos: chismear, juzgar, la negatividad, quejarse, poner excusas, exagerar o mentir, y el dogmatismo. Su propuesta es que mejorar la comunicación empieza más por quitar que por añadir. ¿Cuál de los siete les cuesta más dejar?",
    ),
    "brene_brown": VideoPlan(
        hook_text="SER CLARO ES SER AMABLE",
        scenes=[
            Scene(narration="Brené Brown es investigadora y lleva años estudiando la vergüenza y la vulnerabilidad.", image_subject="Ancient open book on a dark stone table lit by a single warm candle"),
            Scene(narration="De su trabajo sale una idea incómoda: ser claro es ser amable. Ser ambiguo, aunque parezca suave, no lo es.", image_subject="Clear glass vessel of water catching a sharp beam of golden light, black background"),
            Scene(narration="Esa conversación que suavizas tanto que el otro no entiende el mensaje lo deja sin información para mejorar.", image_subject="Thick fog drifting over an ancient stone path at night, faint golden light behind it"),
            Scene(narration="Hoy di una cosa difícil con claridad y con respeto, en una sola frase. Así entrenamos en StoiCom.", image_subject="Marble hand extended openly in a gentle firm gesture, chiaroscuro"),
        ],
        social_caption="Brené Brown lo dice directo: ser claro es ser amable. Suavizar tanto que no se entiende deja al otro sin información. #brenebrown #liderazgo #comunicacion #vulnerabilidad #feedback",
        reddit_title="'Ser claro es ser amable': la idea de Brené Brown sobre conversaciones difíciles",
        reddit_body="Brené Brown, que investiga la vergüenza y la vulnerabilidad, insiste en que la ambigüedad no es amabilidad: cuando suavizamos demasiado un mensaje difícil, la otra persona se queda sin la información que necesita. La alternativa es decirlo claro y con respeto. ¿Les ha pasado recibir un feedback tan suavizado que no entendieron qué había que cambiar?",
    ),
    "charles_duhigg": VideoPlan(
        hook_text="TU FORMA DE HABLAR ES UN HÁBITO",
        scenes=[
            Scene(narration="Charles Duhigg es periodista y escribió El poder de los hábitos.", image_subject="Ancient bronze mechanism with interlocking gears in warm amber light, dark background"),
            Scene(narration="Explica que cada hábito es un bucle: una señal, una rutina y una recompensa.", image_subject="Circular ancient stone carving with three symbols around it, lit by golden light"),
            Scene(narration="Interrumpir es un hábito. La señal: una idea en tu cabeza. La rutina: hablar encima. La recompensa: el alivio de soltarla.", image_subject="Marble face with lips slightly parted about to speak, tense chiaroscuro"),
            Scene(narration="Cambia solo la rutina: misma señal, pero respiras y esperas. Así se construye un hábito nuevo en StoiCom.", image_subject="Calm marble statue mid-breath in complete stillness, golden rim light"),
        ],
        social_caption="Charles Duhigg explica cada hábito como señal, rutina y recompensa. Interrumpir también lo es. Cambia la rutina, no la señal. #charlesduhigg #habitos #comunicacion #escucha #disciplina",
        reddit_title="Aplicar el bucle señal-rutina-recompensa de Duhigg al hábito de interrumpir",
        reddit_body="En El poder de los hábitos, Charles Duhigg describe los hábitos como un bucle de señal, rutina y recompensa, y propone cambiar la rutina manteniendo la señal. Interrumpir encaja bien en ese modelo: la señal es tener algo que decir, la rutina es hablar encima y la recompensa es el alivio. Sustituir la rutina por respirar y esperar es un experimento sencillo. ¿Alguien lo ha intentado?",
    ),
}
