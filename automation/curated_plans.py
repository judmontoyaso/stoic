"""
Guiones y planes curados para los días 11 al 40 de StoiCom.
Diseñados para alta retención, hooks psicológicos virales y formato de 25-30 segundos.

Los días 21-30 se escribieron a partir de las lecciones reales de lessons.py
(fuentes: Solà Pastor, Robbins, Martell, Howes, Séneca, Plan 90 días), siguiendo
las skills `redaccion` y `marketing` del proyecto.
"""

from pydantic import BaseModel

class Scene(BaseModel):
    narration: str
    image_subject: str

class VideoPlan(BaseModel):
    hook_text: str
    scenes: list[Scene]
    social_caption: str
    reddit_title: str
    reddit_body: str

CURATED_PLANS = {
    11: VideoPlan(
        hook_text="HABLAR PLANO TE HACE INVISIBLE",
        scenes=[
            Scene(narration="El cerebro humano se desconecta de cualquier sonido monótono.", image_subject="Extreme close-up of a white marble Greek philosopher's ear and jawline, deep shadows, amber key light"),
            Scene(narration="Si hablas siempre en el mismo tono, tus ideas desaparecen.", image_subject="Ancient Greek bronze lyre with vibrating strings in dramatic chiaroscuro"),
            Scene(narration="Hoy grábate dos minutos exagerando graves y agudos como si contaras un secreto.", image_subject="Side profile of a marble statue speaking into dark void, warm golden rim light"),
            Scene(narration="Te vas a sentir ridículo, pero afuera suena como autoridad. Día once de noventa.", image_subject="Regal weathered white marble bust looking upward with austere authority, black background")
        ],
        social_caption="La monotonía vocal es la forma más rápida de que te ignoren en reuniones. Entrena tu voz con el día 11 de StoiCom. #comunicacion #oratoria #liderazgo #estoicismo #voz",
        reddit_title="¿Por qué la gente pierde el interés cuando hablas? El hábito de la melodía vocal",
        reddit_body="El cerebro del oyente se habitúa a los estímulos constantes y deja de procesarlos. En oratoria clásica y negociación, la modulación vocal no es adorno: es el interruptor que mantiene activa la atención. ¿Han probado grabar sus conversaciones y medir si hablan en línea plana?"
    ),
    12: VideoPlan(
        hook_text="CÓMO APAGAR EL TEMBLOR DE VOZ",
        scenes=[
            Scene(narration="Cuando te tiembla la voz, no es falta de práctica ni cobardía.", image_subject="Trembling candlelight casting flickering golden shadows on a weathered classical marble hand"),
            Scene(narration="Tus pulmones se quedan sin aire por puro estrés social.", image_subject="Stone sculpture of a man clutching his chest in emotional turmoil, pitch black background"),
            Scene(narration="Antes de hablar hoy, inhala en cuatro segundos y exhala despacio en seis. Tres veces.", image_subject="Extreme macro of a calm stoic face breathing in stillness, golden dust in light beam"),
            Scene(narration="La exhalación larga apaga el pánico. Primero dominas tu cuerpo; luego tus palabras. Día doce de noventa.", image_subject="Imperturbable white marble statue of Marcus Aurelius in serene majesty, dark background")
        ],
        social_caption="El temblor de voz no se quita repasando notas: se apaga regulando el nervio vago. Técnica de respiración 4-6 del día 12. #nervios #hablarenpublico #comunicacion #oratoria #estoico",
        reddit_title="La técnica fisiológica para apagar el temblor de voz antes de una junta importante",
        reddit_body="Tony Robbins y los entrenadores de élite lo repiten: el estado fisiológico precede a las palabras. La exhalación más larga que la inhalación estimula el nervio vago y le comunica al sistema nervioso autónomo que no hay amenaza. ¿Qué técnica física usan ustedes antes de hablar bajo presión?"
    ),
    13: VideoPlan(
        hook_text="TRES FRASES QUE DESTRUYEN TU RESPETO",
        scenes=[
            Scene(narration="Deja de decir estas tres frases: estoy abrumado, seguro lo digo mal, no sirvo para esto.", image_subject="Ancient Roman parchment with dark wet ink staining the surface, chiaroscuro golden light"),
            Scene(narration="Las palabras habituales no describen tu experiencia: la están fabricando.", image_subject="Weathered marble face with subtle cracked fissures, pitch black backdrop"),
            Scene(narration="Hoy cambia tu diálogo interno: no estás abrumado, estás ordenando prioridades.", image_subject="Ancient golden kintsugi repairing the cracks of a marble stone with luminous gold"),
            Scene(narration="Quien cuida sus palabras protege su propia mente. Día trece de noventa.", image_subject="Noble Roman philosopher bust with dignified serene gaze, illuminated by warm amber side light")
        ],
        social_caption="Tu vocabulario no reporta tus emociones: las intensifica. Aprende a reprogramar tus etiquetas verbales con el día 13. #mentalidad #psicologia #estoicismo #hablarbien #crecimiento",
        reddit_title="Vocabulario transformacional: cómo tres palabras habituales sabotean tu autoridad",
        reddit_body="En psicología del rendimiento, cambiar la etiqueta verbal de una emoción altera su intensidad biológica. Decir 'estoy ordenando prioridades' produce una respuesta neuroquímica radicalmente diferente a 'estoy colapsado'. ¿Han cazado muletillas mentales en su diálogo interno?"
    ),
    14: VideoPlan(
        hook_text="LA PRUEBA QUE TU EGO NO PUEDE NEGAR",
        scenes=[
            Scene(narration="Hace dos semanas te grabaste tres minutos hablando en frío.", image_subject="Ancient hourglass with glowing golden sand running through the glass, dark background"),
            Scene(narration="Hoy vas a repetir el mismo tema y poner las dos grabaciones lado a lado.", image_subject="Two classical Roman busts facing each other in contrasting shadow and golden light"),
            Scene(narration="Cuenta tus muletillas, mira tus hombros y escucha tus silencios.", image_subject="Extreme close-up of piercing stone eyes staring forward with razor sharpness, dark mood"),
            Scene(narration="Tu mente siempre duda, pero dos videos separados por catorce días son una prueba irrefutable. Día catorce de noventa.", image_subject="Victorious austere marble statue standing firm in pitch black space with golden halo lighting")
        ],
        social_caption="Tu autoduda discute con opiniones, pero se rinde ante la evidencia visual de 14 días. Retro de la semana 2. #progreso #disciplina #estoicismo #habitos #crecimientopersonal",
        reddit_title="Por qué comparar dos videos tuyos separados por 14 días vence al síndrome del impostor",
        reddit_body="La percepción subjetiva siempre miente: el cerebro se acostumbra a los pequeños cambios diarios y cree que no avanza. Grabar una línea base y contrastarla dos semanas después es la prueba objetiva más honesta. ¿Suelen llevar métricas visuales de sus habilidades blandas?"
    ),
    15: VideoPlan(
        hook_text="LA PREGUNTA QUE SALVA CONVERSACIONES",
        scenes=[
            Scene(narration="El error que más destruye conversaciones es dar consejos cuando solo pedían desahogo.", image_subject="Two ancient philosophers in thoughtful conversation under deep shadows and golden light"),
            Scene(narration="En tu próxima charla haz esta pregunta: ¿buscas que te ayude o que te escuche?", image_subject="Carved stone hand extended in a gentle, firm gesture of patience, chiaroscuro"),
            Scene(narration="Y guarda silencio. Si pidió escucha, tu única tarea es atender sin juzgar.", image_subject="Extreme close-up of a marble statue's lips sealed in thoughtful noble silence"),
            Scene(narration="Callar tus soluciones es dominar al ego. Día quince de noventa.", image_subject="Serene classical marble bust in deep contemplation, dark background, golden candlelight")
        ],
        social_caption="Preguntar qué tipo de conversación espera la otra persona evita el 90% de los conflictos de pareja y trabajo. Día 15 de StoiCom. #empatia #escuchaactiva #relaciones #comunicacion #liderazgo",
        reddit_title="La pregunta explícita de 6 palabras que evita la mayoría de las discusiones",
        reddit_body="Charles Duhigg lo demuestra en sus estudios sobre supercomunicadores: la gente entra a una conversación buscando apoyo práctico, emocional o social. Mezclarlos arruina el vínculo. Preguntar '¿quieres que te escuche o que lo resolvamos?' desarma cualquier fricción. ¿Lo aplican en su día a día?"
    ),
    16: VideoPlan(
        hook_text="YA NO ESCUCHAS A LA OTRA PERSONA",
        scenes=[
            Scene(narration="Tú no escuchas a quien tienes enfrente: escuchas la etiqueta que le pusiste.", image_subject="Classical Greek theatrical mask split between deep shadow and warm candlelight"),
            Scene(narration="Adivinas lo que va a decir y preparas tu respuesta mientras todavía habla.", image_subject="Stone bust half hidden behind heavy dark fabric, only eyes visible in golden beam"),
            Scene(narration="Hoy desactiva tus juicios. Atiende únicamente a los hechos de hoy.", image_subject="Clean weathered Roman marble column standing solid under dramatic amber key light"),
            Scene(narration="Te sorprenderá cuánto llevabas sin oír de verdad. Día dieciséis de noventa.", image_subject="Profile of a classical philosopher looking intently ahead, pitch black background")
        ],
        social_caption="Escuchamos a través de filtros históricos que editan el mensaje antes de que llegue a la conciencia. Ejercicio del día 16. #psicologia #escucha #relaciones #sesgos #estoicismo",
        reddit_title="Filtros de escucha: por qué creemos que la gente 'siempre dice lo mismo'",
        reddit_body="Julian Treasure explica que acumulamos capas de expectativas sobre las personas cercanas hasta que dejamos de escuchar lo que dicen hoy y solo escuchamos el archivo mental que tenemos de ellas. Desactivar ese filtro una sola reunión cambia todo. ¿Cómo limpian sus filtros mentales?"
    ),
    17: VideoPlan(
        hook_text="CÓMO DESARMAR A ALGUIEN AGRESIVO",
        scenes=[
            Scene(narration="Cuando alguien te ataque molesto, jamás te justifiques.", image_subject="Ancient Greek bronze shield bearing battle scratches in dramatic chiaroscuro"),
            Scene(narration="Los negociadores del FBI usan esta regla: valida su emoción en una frase.", image_subject="Calm sculpted hands resting peacefully on a marble plinth, warm amber illumination"),
            Scene(narration="Parece que esta situación te está frustrando mucho.", image_subject="Extreme close-up of classical Roman statue with an empathetic and observant gaze"),
            Scene(narration="Al sentirse comprendido, su cerebro baja la guardia. Validar no es ceder: es mandar. Día diecisiete de noventa.", image_subject="Austere marble bust of Seneca radiating absolute mental control and composure, black backdrop")
        ],
        social_caption="Validar la emoción del otro no es darle la razón: es desarmar su amígdala antes de negociar. Técnica de Chris Voss en el día 17. #negociacion #chrisvoss #comunicacion #liderazgo #manejoemocional",
        reddit_title="La técnica del FBI para calmar a alguien hostil sin dar tu brazo a torcer",
        reddit_body="Chris Voss llama a esto 'etiquetado táctico'. Nombrar la emoción negativa del otro ('parece que te sientes ignorado') desactiva la respuesta de pelea en su cerebro. La gente suele cometer el error de responder al ataque con lógica o defensa. ¿Han probado etiquetar emociones en el trabajo?"
    ),
    18: VideoPlan(
        hook_text="EL SILENCIO QUE TU EGO NO TOLERA",
        scenes=[
            Scene(narration="El ejercicio más incómodo de tu semana: una conversación completa sin interrumpir.", image_subject="Marble statue of a classical philosopher with index finger held firmly against his lips"),
            Scene(narration="No completes sus frases y no prepares tu réplica mental.", image_subject="Ancient stone sundial in absolute darkness with a thin sliver of golden light moving across"),
            Scene(narration="Cuando termine de hablar, cuenta dos segundos enteros en silencio.", image_subject="Extreme close-up of weathered stone eyes gazing calmly into the shadows"),
            Scene(narration="Tolerar el silencio proyecta el doble de autoridad que atropellar con palabras. Día dieciocho de noventa.", image_subject="Monumental Roman marble bust commanding silent austere presence, pitch black background")
        ],
        social_caption="Interrumpir no es entusiasmo: es ansiedad y ego. Aprende a dominar el silencio táctico con el día 18 de StoiCom. #silencio #oratoria #autoridad #comunicacionefectiva #estoicismo",
        reddit_title="El ejercicio de los 2 segundos de silencio que incomoda a todo el mundo",
        reddit_body="Tolerar el micro-silencio después de que el otro termina de hablar es la señal no verbal más contundente de control interno. La mayoría de la gente rellena el vacío por miedo a perder el turno. ¿Son capaces de sostener 2 segundos de pausa en una reunión importante?"
    ),
    19: VideoPlan(
        hook_text="HABLA EN SU DIALECTO CEREBRAL",
        scenes=[
            Scene(narration="Quien dice no lo veo claro necesita un esquema visual.", image_subject="Sculpted marble eye in ultra close-up reflecting warm amber light, dramatic shadows"),
            Scene(narration="Quien dice no me suena necesita una historia; y quien dice no me cuadra, un ejemplo práctico.", image_subject="Ancient carved marble ear in sharp chiaroscuro lighting, deep black background"),
            Scene(narration="Escucha las palabras de tu receptor hoy y adapta tu mensaje a su canal.", image_subject="Two hands sculpted in white marble interlocking in mutual understanding, golden glow"),
            Scene(narration="La persuasión real empieza cuando hablas su mismo dialecto. Día diecinueve de noventa.", image_subject="Noble Roman philosopher bust in three-quarter view radiating deep intellect and clarity")
        ],
        social_caption="Adaptar tu explicación al canal sensorial (visual, auditivo, kinestésico) del otro multiplica la comprensión al instante. Día 19. #persuasion #pnl #comunicacion #tonyrobbins #liderazgo",
        reddit_title="Por qué la misma explicación funciona con unas personas y fracasa con otras",
        reddit_body="Tony Robbins lo detalla en la teoría de canales VAK: la gente revela su sistema de representación dominante en los predicados verbales que usa. Si a un visual le explicas con datos abstractos se desconecta; si le dibujas un esquema, lo capta en 5 segundos. ¿Suelen adaptar su canal al receptor?"
    ),
    20: VideoPlan(
        hook_text="EL PUENTE QUE NADIE OLVIDA",
        scenes=[
            Scene(narration="La forma más elegante de ganarte el respeto de alguien:", image_subject="Ancient Roman stone bridge spanning over mist and darkness under golden dawn light"),
            Scene(narration="Recuérdale un detalle que te contó hace semanas.", image_subject="Ancient rolled Roman scroll with golden seal lying on dark polished stone table"),
            Scene(narration="Mencionaste que tenías un proyecto difícil, ¿cómo te fue con eso?", image_subject="Two classical Roman pillars connected by an arch of warm golden light, pitch black space"),
            Scene(narration="La gente olvida lo que dices, pero nunca olvida que la escuchaste de verdad. Día veinte de noventa.", image_subject="Weathered classical marble statue with a warm noble expression, looking forward with dignity")
        ],
        social_caption="Recordar la vida de los demás es el puente más escaso y poderoso en las relaciones profesionales. Reto del día 20 de StoiCom. #networking #relaciones #respeto #carisma #comunicacion",
        reddit_title="El puente diferido: el hábito de los grandes líderes para crear lealtad",
        reddit_body="Lewis Howes lo describe como una de las habilidades relacionales más magnéticas: anotar mentalmente una preocupación o meta que alguien mencionó de pasada y retomarla semanas después. Transmite un nivel de atención que el 99% de las personas nunca experimenta. ¿Tienen el hábito de hacer puentes diferidos?"
    ),
    21: VideoPlan(
        hook_text="NADIE TE DIRÁ QUE INTERRUMPES",
        scenes=[
            Scene(narration="Nadie te va a decir que interrumpes.", image_subject="Extreme close-up of a marble statue's parted lips frozen mid-interruption, deep shadow"),
            Scene(narration="Simplemente te cuentan menos cada vez.", image_subject="Weathered marble bust turned slightly away in cold withdrawal, pitch black background"),
            Scene(narration="Abre el registro de la semana y cuenta en cuántas conversaciones no cortaste a nadie.", image_subject="Ancient Roman wax tablet with tally marks scratched into the surface, amber key light"),
            Scene(narration="Ese número es tu marcador. Escribe tu punto más débil y entrénalo como un deportista. Día veintiuno de noventa.", image_subject="Marble athlete's torso in disciplined stillness, golden rim light, black background")
        ],
        social_caption="Crees que escuchas bien porque nadie se ha quejado. Cuenta esta semana en cuántas conversaciones no cortaste a nadie. #escuchaactiva #interrumpir #comunicacion #liderazgo #estoicismo",
        reddit_title="El marcador de escucha: por qué contar interrupciones cambia cómo conversas",
        reddit_body="La escucha se degrada sin que nadie te avise: el otro deja de contarte cosas y tú lo lees como que todo va bien. Llevar un registro semanal —cuántas conversaciones cerraste sin interrumpir, qué tipo de problema traía cada una— convierte impresiones vagas en un número con el que se puede trabajar. Es el mismo principio del entrenamiento deportivo: sin marcador no hay mejora medible. ¿Alguien aquí ha contado sus propias interrupciones durante una semana?"
    ),
    22: VideoPlan(
        hook_text="CÁLLATE TRES SEGUNDOS DESPUÉS DE HABLAR",
        scenes=[
            Scene(narration="Di tu frase más importante y cállate.", image_subject="Extreme close-up of a marble statue's sealed lips in absolute stillness, amber key light"),
            Scene(narration="Tres segundos completos, sosteniendo la mirada, sin asentir.", image_subject="Classical marble eyes locked forward in unbroken steady gaze, pitch black background"),
            Scene(narration="Vas a querer llenar el hueco. No lo llenes.", image_subject="Empty dark space with a single shaft of golden light and floating dust, no figure"),
            Scene(narration="El silencio subraya lo que dijiste y demuestra que no estás pidiendo aprobación. Solà lo repite: casi nadie lo sostiene. Día veintidós de noventa.", image_subject="Austere Roman marble bust radiating composure and silent authority, black backdrop")
        ],
        social_caption="El silencio después de tu mejor frase vale más que cualquier remate. Tres segundos, sosteniendo la mirada. #silencio #oratoria #comunicacion #liderazgo #estoicismo",
        reddit_title="La pausa de tres segundos después de tu frase más importante",
        reddit_body="En oratoria y negociación el silencio sostenido funciona como subrayado: le da tiempo al otro de procesar y comunica que no estás pidiendo aprobación. La dificultad es física. Tres segundos sin desviar la mirada ni asentir se sienten eternos para quien habla, y casi nadie los aguanta: se llenan con una muletilla o con una sonrisa de disculpa. ¿Qué les pasa cuando intentan quedarse callados después de decir algo importante?"
    ),
    23: VideoPlan(
        hook_text="LA MULETILLA NECESITA TU BOCA ABIERTA",
        scenes=[
            Scene(narration="Cierra la boca al terminar cada frase.", image_subject="Extreme close-up of a marble statue's firmly closed mouth, sharp chiaroscuro"),
            Scene(narration="La muletilla se cuela por ahí: necesita la boca entreabierta para existir.", image_subject="Hairline crack running through polished white marble, warm golden light raking across"),
            Scene(narration="Hoy, cada vez que sientas venir un relleno, cállate. Prefiere el silencio incómodo al ruido.", image_subject="Ancient stone wall with a single fissure sealed by molten gold, pitch black background"),
            Scene(narration="Lleva la cuenta de las que se escaparon. Cada muletilla le cobra impuesto a tu autoridad. Día veintitrés de noventa.", image_subject="Weathered Roman stone coin worn thin by handling, dramatic amber light")
        ],
        social_caption="Las muletillas no son un tic: son grietas que drenan tu credibilidad. Cierra la boca al final de cada frase y cuenta las que se te escapan. #muletillas #hablarbien #oratoria #comunicacion #estoicismo",
        reddit_title="Las muletillas como grietas acústicas: por qué el micro-silencio gana",
        reddit_body="Una muletilla no es solo un tic sonoro: baja el valor percibido de lo que estás diciendo, por bueno que sea el contenido. El truco mecánico más citado es cerrar la boca físicamente al terminar cada frase, porque el relleno necesita la boca entreabierta para colarse. Lo incómodo es aceptar el micro-silencio en su lugar, que al principio se siente como un error. ¿Han intentado un día entero de cero relleno y cuántas se les escaparon?"
    ),
    24: VideoPlan(
        hook_text="PREGUNTAR SI LE GUSTÓ NO SIRVE",
        scenes=[
            Scene(narration="Cuando preguntas si le gustó, ya sabes la respuesta.", image_subject="Classical marble face with a flat incurious expression, deep shadows"),
            Scene(narration="Las preguntas cerradas solo confirman lo que querías oír.", image_subject="Closed ancient bronze door with no handle, single amber key light"),
            Scene(narration="Cambia una hoy: qué fue lo que más te sorprendió de esto, y por qué.", image_subject="Extreme close-up of a marble statue's eye narrowed in sharp focus, pitch black"),
            Scene(narration="Prepárala antes de abrir la boca. Tus preguntas marcan el techo de tus conversaciones, y en eso Solà y Robbins coinciden. Día veinticuatro de noventa.", image_subject="Ancient Greek bronze arrowhead resting on dark polished stone, golden rim light")
        ],
        social_caption="Preguntar si le gustó no abre nada. Cambia una pregunta cerrada por una calibrada y mira cuánto más te cuentan. #preguntas #comunicacion #negociacion #liderazgo #estoicismo",
        reddit_title="Preguntas cerradas: por qué preguntar si le gustó nunca te da información",
        reddit_body="Una pregunta cerrada confirma lo que ya esperabas oír. Una calibrada y preparada de antemano obliga al otro a procesar y suele sacar información que ni él tenía ordenada. La diferencia práctica está en la preparación: las buenas preguntas se escriben antes de la conversación. ¿Cuál es la mejor pregunta que les han hecho a ustedes y qué tenía de distinta?"
    ),
    25: VideoPlan(
        hook_text="HOY HABLAS SIN NOTAS",
        scenes=[
            Scene(narration="Hoy hablas sin notas delante del equipo.", image_subject="Marble orator's bust facing forward with empty open hands, no scroll, amber key light"),
            Scene(narration="Vas a perder el hilo en algún punto. Cuenta con eso.", image_subject="Single thread of golden light breaking in a dark void, fine dust floating"),
            Scene(narration="Cuando pase, no corras: pausa en silencio, respira y retoma donde ibas.", image_subject="Calm marble statue mid-breath in complete stillness, pitch black background"),
            Scene(narration="Recuperarte con calma delante de todos proyecta más dominio que no tropezar nunca. Día veinticinco de noventa.", image_subject="Weathered Roman marble column standing unshaken under dramatic golden light")
        ],
        social_caption="Pierde el hilo delante del equipo y recupérate en silencio. Eso se lee como dominio, no como fallo. #hablarenpublico #mequedoenblanco #comunicacion #liderazgo #estoicismo",
        reddit_title="Hablar sin notas: por qué perder el hilo y recuperarse proyecta más control",
        reddit_body="Dar una actualización sin leer entrena la confianza en el procesamiento en vivo. Lo que casi nadie entrena es la recuperación: cuando se pierde el hilo, la reacción habitual es acelerar y tapar con relleno. Pausar en silencio, respirar y retomar donde ibas se lee desde fuera como dominio. ¿Qué hacen ustedes en el segundo exacto en que se dan cuenta de que perdieron el hilo?"
    ),
    26: VideoPlan(
        hook_text="SI NO CABE EN UN MINUTO",
        scenes=[
            Scene(narration="Explica tu proyecto en sesenta segundos exactos.", image_subject="Ancient hourglass with golden sand nearly spent, dark background"),
            Scene(narration="Grábate. Escucha. Borra cada palabra que no haga falta.", image_subject="Marble sculptor's chisel resting on a half-carved stone face, amber light"),
            Scene(narration="Repite hasta que quepa sin correr: qué problema resuelve, para quién, y qué cambia si funciona.", image_subject="Polished marble block reduced to a clean sharp form, pitch black background"),
            Scene(narration="Si te sobró tiempo, te sobraban palabras. Martell se lo exige a sus fundadores: lo que no cabe en un minuto todavía no está claro ni para ti. Día veintiséis de noventa.", image_subject="Noble Roman bust in three-quarter view with clear direct gaze, golden side light")
        ],
        social_caption="Explica tu proyecto en sesenta segundos exactos. Si te sobra tiempo, te sobran palabras. #pitch #comunicacion #emprendimiento #claridad #estoicismo",
        reddit_title="Si tu proyecto no cabe en un minuto, probablemente no lo tienes claro",
        reddit_body="Comprimir una explicación a sesenta segundos sin acelerar es un examen de síntesis: obliga a decidir qué problema resuelves, para quién, y qué cambia si funciona. El método es grabarse, escuchar y borrar palabras hasta que quepa. Lo revelador es que el tiempo sobrante casi siempre indica palabras sobrantes, no margen. ¿Han cronometrado su propia explicación y qué fue lo primero que tuvieron que cortar?"
    ),
    27: VideoPlan(
        hook_text="NADIE RECUERDA EL MEDIO",
        scenes=[
            Scene(narration="Nadie recuerda el medio de tu presentación.", image_subject="Dark marble frieze with the center dissolved in shadow, amber light on the edges"),
            Scene(narration="Recuerdan cómo abriste y con qué frase te fuiste.", image_subject="Two marble bookend busts facing opposite directions, golden light on both faces"),
            Scene(narration="Grábate cinco minutos sobre algo que domines: abre diciendo por qué importa ahora, deja un solo mensaje central, y cierra con una frase que se lleven.", image_subject="Marble orator mid-gesture at the opening of a speech, dramatic chiaroscuro"),
            Scene(narration="Después cuenta tus muletillas por minuto y míralo sin piedad. Solà insiste en esto. Día veintisiete de noventa.", image_subject="Ancient stone tally wall with worn scratch marks, single warm key light")
        ],
        social_caption="Abre diciendo por qué importa ahora. Cierra con una frase que se lleven. Lo del medio se olvida. Grábate cinco minutos y cuenta tus muletillas. #presentaciones #oratoria #muletillas #comunicacion #estoicismo",
        reddit_title="Apertura y cierre: la estructura que decide qué recuerdan de tu presentación",
        reddit_body="La memoria de una charla se concentra en cómo abrió y cómo cerró. Una apertura con intención responde por qué esto importa ahora; el cierre deja una sola frase que el otro se lleva. En medio va un mensaje central, no varios. Grabarse cinco minutos y autoevaluar claridad, contacto visual, emoción y muletillas por minuto hace visible lo que en vivo no se nota. ¿Preparan ustedes el cierre con la misma atención que el inicio?"
    ),
    28: VideoPlan(
        hook_text="DÍA UNO CONTRA AYER",
        scenes=[
            Scene(narration="Abre el video del día uno y el de ayer.", image_subject="Two weathered marble busts side by side, one rough one polished, amber key light"),
            Scene(narration="Míralos seguidos, sin saltarte las partes que te dan vergüenza.", image_subject="Marble face half in deep shadow half in warm gold, pitch black background"),
            Scene(narration="Cuenta muletillas por minuto en los dos. Anota el ritmo, las pausas, la postura.", image_subject="Roman stone tablet with two columns of carved tally marks, dramatic side light"),
            Scene(narration="Escribe el porcentaje de mejora de cada métrica. Howes insiste: reconocer el avance es parte del método. Día veintiocho de noventa.", image_subject="Marble statue looking steadily forward with quiet earned dignity, golden rim light")
        ],
        social_caption="Pon tu grabación del día uno junto a la de ayer y cuenta las muletillas de las dos. El número es tu prueba. #progreso #muletillas #comunicacion #oratoria #estoicismo",
        reddit_title="Comparar la grabación del día uno con la de hoy: el primer dato duro",
        reddit_body="Después de un mes de entrenamiento, la sensación de mejora no sirve como medida. Poner dos grabaciones del mismo tipo de ejercicio una al lado de la otra y contar muletillas por minuto, ritmo, pausas y postura da un porcentaje concreto por métrica. Lo incómodo es mirar la primera sin saltarse nada. ¿Han guardado una grabación suya de hace semanas para poder comparar?"
    ),
    29: VideoPlan(
        hook_text="LO QUE TE COSTÓ TE DELATA",
        scenes=[
            Scene(narration="Lo que más te costó este mes te delata.", image_subject="Extreme close-up of marble eyes turned inward in self-examination, deep shadow"),
            Scene(narration="Si lo duro fue callarte, cargas ansiedad de aprobación. Si fue escuchar, necesidad de control.", image_subject="Classical marble face split by a single golden light line down the center, black background"),
            Scene(narration="Escríbelo hoy: qué técnica se te resistió, cuál ya sale sola, y qué dice eso de ti.", image_subject="Ancient Roman scroll partly unrolled with dark wet ink, warm amber key light"),
            Scene(narration="Séneca se examinaba cada noche como juez justo, ni fiscal ni fan. Hazlo igual. Día veintinueve de noventa.", image_subject="Austere marble bust of Seneca in nocturnal stillness, single warm candlelight glow")
        ],
        social_caption="La técnica que más se te resistió este mes dice más de ti que la que ya dominas. Escríbelo antes de arrancar el mes dos. #autoconocimiento #seneca #comunicacion #estoicismo #disciplina",
        reddit_title="Qué dice de ti la técnica de comunicación que más se te resistió",
        reddit_body="En una retrospectiva honesta importa menos el resultado que el patrón: si lo más difícil fue sostener el silencio, suele apuntar a ansiedad de aprobación; si fue escuchar sin intervenir, a necesidad de control. Séneca describía un examen nocturno en el que se juzgaba como juez justo de su propio día, sin indulgencia y sin castigo. ¿Qué técnica se les resistió más y qué creen que dice de ustedes?"
    ),
    30: VideoPlan(
        hook_text="LAS SEIS PIEZAS EL MISMO DÍA",
        scenes=[
            Scene(narration="Hoy corres las seis piezas el mismo día.", image_subject="Six weathered marble columns in a row under a single golden key light, black background"),
            Scene(narration="Priming al despertar, calentamiento vocal, pausa deliberada, escucha sin ego, silencio estratégico y vocabulario vigilado.", image_subject="Ancient bronze mechanism with interlocking gears in warm amber light, dark background"),
            Scene(narration="Al final del día anota cuáles salieron solas y cuáles todavía te pidieron pensarlas.", image_subject="Marble hand carving a final mark into stone, chiaroscuro"),
            Scene(narration="Las que salen solas ya dejaron de ser ejercicio. Las otras son tu repaso del mes dos. Día treinta de noventa.", image_subject="Complete polished marble statue standing whole in pitch black space, golden halo light")
        ],
        social_caption="Priming, voz, pausa, escucha, silencio y vocabulario. Todo el mismo día. Lo que salga solo ya es tuyo. #habitos #comunicacion #disciplina #estoicismo #oratoria",
        reddit_title="Ejecutar todas las técnicas del mes en un solo día: la prueba de integración",
        reddit_body="Un ejercicio aislado se puede sostener con voluntad. Varios el mismo día revelan cuáles ya son automáticos y cuáles siguen pidiendo atención consciente. Correr priming matutino, calentamiento vocal, pausa deliberada, escucha sin ego, silencio estratégico y vocabulario vigilado en una misma jornada deja una lista clara de lo que falta por consolidar. ¿Cuáles de sus hábitos nuevos sobreviven un día cargado y cuáles se caen primero?"
    ),
    31: VideoPlan(
        hook_text="REPITE SUS ÚLTIMAS TRES PALABRAS",
        scenes=[
            Scene(narration="Repite sus últimas tres palabras. Nada más.", image_subject="Two classical marble busts facing each other at close range, golden light between them"),
            Scene(narration="Con tono de pregunta, subiendo al final. Y después te callas.", image_subject="Extreme close-up of a marble statue's lips gently closed after speaking, amber key light"),
            Scene(narration="Vas a ver cómo el otro sigue hablando solo y te cuenta lo que nunca le preguntaste. Hazlo tres veces hoy.", image_subject="Ancient bronze mirror reflecting a warm golden glow, pitch black background"),
            Scene(narration="Chris Voss lo llama el espejo: la herramienta más simple y más poderosa de la negociación. Día treinta y uno de noventa.", image_subject="Noble marble bust of a negotiator with calm attentive gaze, golden side light")
        ],
        social_caption="Repite sus últimas palabras como pregunta y calla. El otro te cuenta más de lo que pensabas preguntar. #negociacion #chrisvoss #escuchaactiva #comunicacion #estoicismo",
        reddit_title="La técnica del espejo: repetir las últimas palabras del otro para que siga hablando",
        reddit_body="Chris Voss describe el espejo como la herramienta con mejor relación entre simpleza y poder en negociación: repetir las últimas una a tres palabras clave que dijo la otra persona, con entonación de pregunta, y luego guardar silencio. El efecto es que el interlocutor profundiza por su cuenta sin sentirse interrogado, y la conversación gana sintonía. La parte difícil no es repetir, es callarse después. ¿Alguien lo ha probado en una conversación real? ¿Se sintió natural o forzado?"
    ),
    32: VideoPlan(
        hook_text="NO GANES EL PUNTO. BAJA LA TEMPERATURA",
        scenes=[
            Scene(narration="Cuando alguien llega molesto, tu instinto es defenderte. Error.", image_subject="Marble face with furrowed brow and tense jaw, harsh amber light, pitch black background"),
            Scene(narration="Baja la velocidad. Voz calmada. Repite sus palabras clave como pregunta y deja que se explique.", image_subject="Extinguished bronze brazier with a thin wisp of smoke rising in golden light"),
            Scene(narration="No buscas ganar el punto. Buscas bajar la temperatura y ver el mapa completo de lo que quiere.", image_subject="Ancient Roman map carved in stone partly lit by warm amber light"),
            Scene(narration="Quien se siente escuchado deja de atacar. Y lo que suelta ahí vale más que tu mejor argumento. Día treinta y dos de noventa.", image_subject="Serene marble statue standing calm amid drifting dust, golden rim light")
        ],
        social_caption="Con alguien molesto no ganas nada defendiéndote. Espejo, voz calmada y que se explique. #negociacion #conflictos #comunicacion #chrisvoss #inteligenciaemocional",
        reddit_title="Usar el espejo en conversaciones tensas para desescalar en vez de defenderse",
        reddit_body="Ante un cliente molesto o un jefe con prisa, la reacción automática es justificarse, y eso suele escalar la tensión. Una alternativa que propone Chris Voss es bajar el ritmo, usar una voz calmada y repetir las palabras clave del otro en tono de pregunta para que se explique. El objetivo no es ganar el punto sino bajar la temperatura y obtener el panorama completo de su posición. ¿Qué les funciona a ustedes cuando alguien llega ya enojado a la conversación?"
    ),
    33: VideoPlan(
        hook_text="ESPEJO SIN SILENCIO ES SOLO ECO",
        scenes=[
            Scene(narration="Espejo sin silencio es solo eco.", image_subject="Empty ancient stone amphitheater in darkness, single shaft of golden light"),
            Scene(narration="Hoy, después de repetir sus palabras, sostienes cuatro segundos de silencio absoluto.", image_subject="Ancient hourglass with a thin stream of golden sand, dark background"),
            Scene(narration="Aunque queme. Cuenta por dentro: mil uno, mil dos, mil tres, mil cuatro. El turno es suyo.", image_subject="Extreme close-up of a marble statue's sealed lips in perfect stillness, amber key light"),
            Scene(narration="Ese silencio es la presión suave que lo obliga a llenar el vacío con lo que necesitas saber. Día treinta y tres de noventa.", image_subject="Austere Roman marble bust radiating patient authority, pitch black background")
        ],
        social_caption="Después del espejo, cuatro segundos de silencio. Aunque queme. Ahí llega la información que buscabas. #silencio #negociacion #comunicacion #chrisvoss #estoicismo",
        reddit_title="Por qué el silencio después de repetir las palabras del otro importa más que la repetición",
        reddit_body="La técnica del espejo consiste en repetir las últimas palabras clave del interlocutor, pero su efecto depende de lo que viene después: un silencio sostenido de al menos cuatro segundos. Ese hueco es una presión suave que invita al otro a llenarlo, normalmente con la información que uno necesitaba. Sin el silencio, la repetición se queda en eco. A mucha gente le cuesta no rellenar la pausa. ¿Cuánto silencio aguantan ustedes antes de volver a hablar?"
    ),
    34: VideoPlan(
        hook_text="EL ORDEN ES LA TÉCNICA",
        scenes=[
            Scene(narration="En una conversación difícil, el orden es la técnica.", image_subject="Ancient stone staircase rising into darkness, golden light on each step"),
            Scene(narration="Primero el espejo de sus palabras. Luego escuchas. Luego parafraseas con la emoción que detectaste.", image_subject="Interlocking ancient bronze gears turning in warm amber light, dark background"),
            Scene(narration="Y esperas su confirmación: exacto, así es. Solo entonces das tu punto de vista.", image_subject="Marble hand resting open on a stone ledge in calm invitation, chiaroscuro"),
            Scene(narration="Para Voss, ese así es del otro es la campana que te dice que ya puedes proponer. Día treinta y cuatro de noventa.", image_subject="Ancient bronze bell glowing under a single golden key light, pitch black background")
        ],
        social_caption="Espejo, escucha, paráfrasis con emoción, su así es. Solo entonces tu punto. #negociacion #escuchaactiva #comunicacion #chrisvoss #liderazgo",
        reddit_title="La secuencia espejo, paráfrasis y confirmación antes de dar tu punto de vista",
        reddit_body="Un error común en conversaciones difíciles es argumentar demasiado pronto. Un protocolo que se usa en negociación es encadenar pasos en orden: repetir las palabras clave del otro, escuchar, parafrasear incluyendo la emoción que se percibe y esperar a que la otra persona confirme con algo como 'exacto' o 'así es'. Recién ahí se expone la propia postura. Chris Voss considera ese 'así es' la señal de que el otro bajó las defensas. ¿Esperan ustedes esa confirmación o suelen ir directo a su argumento?"
    ),
    35: VideoPlan(
        hook_text="LA HERRAMIENTA SE AFINA CON BITÁCORA",
        scenes=[
            Scene(narration="Una técnica que no registras no la estás entrenando.", image_subject="Ancient Roman wax tablet with fresh marks scratched into the surface, amber key light"),
            Scene(narration="Escribe dos casos de esta semana donde el espejo te dio información que nunca habrías sacado preguntando.", image_subject="Ancient scroll partly unrolled on dark stone with a bronze stylus, warm golden light"),
            Scene(narration="Qué dijeron después del silencio. Dónde te salió natural y dónde se sintió forzado.", image_subject="Two marble faces in profile, one in warm light and one in shadow, black background"),
            Scene(narration="El espejo forzado suena a burla. El natural suena a interés. La bitácora te enseña la diferencia. Día treinta y cinco de noventa.", image_subject="Marble scholar bust in quiet reflection, single warm candlelight glow")
        ],
        social_caption="Dos casos donde el espejo te dio información que no habrías sacado preguntando. Escríbelos hoy. #habitos #negociacion #comunicacion #autoconocimiento #estoicismo",
        reddit_title="Llevar una bitácora de técnicas de comunicación para saber cuándo funcionan",
        reddit_body="Al practicar una técnica nueva, como repetir las palabras del otro para que siga hablando, es fácil quedarse con una impresión vaga de si funcionó. Registrar casos concretos ayuda a calibrar: qué información apareció después del silencio, en qué contextos salió natural y en cuáles sonó forzado. La diferencia importa porque un espejo forzado puede sonar a burla mientras que uno natural transmite interés. ¿Alguien lleva un registro así de sus conversaciones o prácticas sociales?"
    ),
    36: VideoPlan(
        hook_text="NOMBRA LA EMOCIÓN Y SE DESARMA",
        scenes=[
            Scene(narration="Cuando notes tensión en alguien, nómbrala en voz alta.", image_subject="Marble face tense with hidden worry, sharp chiaroscuro, pitch black background"),
            Scene(narration="Sin decir yo. Parece que hay cierta preocupación con los plazos. Suena a que esto te parece injusto.", image_subject="Golden light falling across a marble face, revealing half of it from the shadow"),
            Scene(narration="Y después silencio. Si aciertas, se descomprime. Si fallas, te corrige con la emoción real. Ganas igual.", image_subject="Marble statue exhaling with relaxed shoulders, soft amber light, black background"),
            Scene(narration="Nombrar una emoción le baja la intensidad. Voss lo convirtió en su bisturí. Día treinta y seis de noventa.", image_subject="Ancient bronze surgical scalpel resting on polished dark marble, golden rim light")
        ],
        social_caption="Parece que hay cierta preocupación con esto. Nombra la emoción, calla, y mira cómo se desarma. #inteligenciaemocional #negociacion #chrisvoss #comunicacion #liderazgo",
        reddit_title="Etiquetar la emoción del otro en voz alta para bajar la tensión",
        reddit_body="Una técnica de negociación que populariza Chris Voss es el etiquetado: cuando se nota tensión o duda, nombrarla en voz alta sin usar 'yo', por ejemplo 'parece que hay cierta preocupación con los plazos', y luego guardar silencio. Si la etiqueta es correcta, la tensión suele bajar; si no, la otra persona corrige y aclara qué siente en realidad, lo cual también es útil. La lección lo vincula con la idea de que nombrar un afecto reduce su intensidad. ¿Lo han usado alguna vez sin que suene a terapia?"
    ),
    37: VideoPlan(
        hook_text="ETIQUETA TAMBIÉN LO BUENO",
        scenes=[
            Scene(narration="Si nombrar lo negativo lo desarma, nombrar lo positivo lo multiplica.", image_subject="Marble statue face lit with warm golden glow, subtle proud expression, black background"),
            Scene(narration="Hoy dilo en voz alta: suena a que estás orgulloso de cómo quedó esto. Parece que este proyecto te entusiasma.", image_subject="Small flame rising in an ancient bronze oil lamp, pitch black background"),
            Scene(narration="Mira lo que pasa. La persona se abre, profundiza y te asocia con ese estado.", image_subject="Marble figure with open chest and lifted chin, golden rim light"),
            Scene(narration="No validas un ánimo. Validas quién es. La gente se abre con quien celebra su fuego. Día treinta y siete de noventa.", image_subject="Ancient bronze brazier with a strong golden fire, dark stone background")
        ],
        social_caption="Suena a que estás orgulloso de cómo quedó. Nombrar lo bueno multiplica el vínculo. #inteligenciaemocional #liderazgo #comunicacion #relaciones #estoicismo",
        reddit_title="Etiquetar emociones positivas: el lado menos usado del etiquetado emocional",
        reddit_body="Se habla mucho de nombrar emociones negativas para desactivar conflictos, pero el mismo recurso funciona con las positivas. Decir algo como 'suena a que estás orgulloso de cómo quedó esto' o 'parece que este proyecto te entusiasma de verdad' suele hacer que la persona se explaye y asocie la conversación con ese estado. Lewis Howes lo usa en sus entrevistas para que los invitados se abran. ¿Hacen esto con colegas o amigos, o les sale más fácil nombrar lo que va mal?"
    ),
    38: VideoPlan(
        hook_text="DI TÚ LO PEOR PRIMERO",
        scenes=[
            Scene(narration="Antes de una conversación tensa, escribe lo peor que el otro piensa de ti.", image_subject="Marble statue's hand writing on a wax tablet in tense darkness, amber key light"),
            Scene(narration="Crees que llegué tarde con esto. Sientes que no valoré tu trabajo. Todo.", image_subject="Ancient bronze arrows bundled together on dark stone, harsh golden light"),
            Scene(narration="Y dilo tú primero, al empezar: probablemente sientes que te dejé colgado con esto.", image_subject="Marble face speaking forward with honest steady gaze, chiaroscuro"),
            Scene(narration="Lo no dicho funciona como artillería en tu contra. Dicho por ti, se vuelve puente. Día treinta y ocho de noventa.", image_subject="Ancient Roman stone bridge over darkness under warm golden light")
        ],
        social_caption="Di tú primero lo peor que el otro piensa de ti. Le quitas el veneno antes de que lo use. #negociacion #chrisvoss #conflictos #comunicacion #liderazgo",
        reddit_title="La auditoría de acusaciones: decir primero lo peor que el otro piensa de ti",
        reddit_body="Antes de una conversación tensa, Chris Voss propone escribir las acusaciones que la otra persona probablemente tiene en mente ('crees que llegué tarde con esto', 'parece que no valoré tu trabajo') y decirlas uno mismo al inicio. La lógica es que, al nombrarlas primero, pierden fuerza y dejan de funcionar como munición en contra. Suena contraintuitivo porque parece darle la razón al otro de entrada. ¿Lo han probado o les parece arriesgado admitir eso antes de que lo digan?"
    ),
    39: VideoPlan(
        hook_text="BUEN TRABAJO NO SIGNIFICA NADA",
        scenes=[
            Scene(narration="Buen trabajo no significa nada.", image_subject="Weathered marble plaque worn completely smooth, faint amber light, pitch black background"),
            Scene(narration="Di la acción y su impacto: tu análisis de ayer hizo que el cliente decidiera en el momento.", image_subject="Marble hand placing a golden laurel wreath on a pedestal, chiaroscuro"),
            Scene(narration="En público y una vez al día, desde hoy. Lo específico es lo que lo vuelve real.", image_subject="Ancient Roman forum columns under a single golden key light, dust in the air"),
            Scene(narration="La gente rinde para quien de verdad ve su trabajo. Sé esa persona. Día treinta y nueve de noventa.", image_subject="Noble Roman leader marble bust with attentive warm gaze, golden side light")
        ],
        social_caption="Buen trabajo no dice nada. Di la acción y su impacto, en público, una vez al día. #liderazgo #reconocimiento #comunicacion #equipos #estoicismo",
        reddit_title="Reconocimiento específico vs. el 'buen trabajo' genérico",
        reddit_body="Un elogio genérico como 'buen trabajo' se olvida rápido. Lewis Howes incluye entre los hábitos de los equipos que funcionan el reconocimiento específico: describir la acción concreta y su impacto, por ejemplo 'tu análisis de ayer hizo que el cliente decidiera en el momento', y hacerlo en público. La especificidad demuestra que de verdad se vio el trabajo. ¿En sus trabajos el reconocimiento suele ser específico o se queda en frases hechas?"
    ),
    40: VideoPlan(
        hook_text="TU PRIMER PÁRRAFO DESARMA O DISPARA",
        scenes=[
            Scene(narration="Tu primer párrafo desarma o dispara.", image_subject="Ancient sealed letter with a golden wax seal on dark polished stone, amber key light"),
            Scene(narration="En el próximo correo difícil, nombra primero la preocupación del lector: sé que esto puede parecer un cambio de última hora.", image_subject="Marble hand writing on a parchment scroll by candlelight, chiaroscuro"),
            Scene(narration="Después la propuesta, corta y clara. Y antes de enviar, vuelve a leer el primer párrafo.", image_subject="Ancient Roman scroll with clean dark ink lines, warm golden light, black background"),
            Scene(narration="El lector que se siente comprendido lee todo lo demás con otra actitud. Día cuarenta de noventa.", image_subject="Calm marble bust reading in quiet focus, single warm candle glow, pitch black background")
        ],
        social_caption="En un correo difícil, nombra primero lo que el lector teme. El resto lo leerá distinto. #comunicacionescrita #negociacion #chrisvoss #liderazgo #trabajo",
        reddit_title="Etiquetar la objeción del lector en el primer párrafo de un correo difícil",
        reddit_body="El etiquetado emocional también funciona por escrito. En un correo que trae una mala noticia o un cambio incómodo, abrir con la preocupación probable del lector ('sé que esto puede parecer un cambio de alcance a última hora') antes de la propuesta reduce la lectura defensiva. Después va la propuesta, breve y clara. Un control útil antes de enviar: ¿el primer párrafo desarma o dispara? ¿Cómo suelen abrir ustedes los correos que saben que van a caer mal?"
    ),
    # Días 41+: versión cine. image_subject describe una toma con personajes vivos (prompt de video para Gemini/Flow);
    # el reparto se repite igual en las cuatro escenas de cada día para que los clips sean coherentes.
    41: VideoPlan(
        hook_text="ESPEJO, ETIQUETA, PREGUNTA. EN ESE ORDEN",
        scenes=[
            Scene(narration="Tres herramientas, una sola conversación. Espejo, etiqueta y pregunta abierta.", image_subject="At dusk in an ancient Roman market, an older stoic mentor with a short grey beard and a simple cream wool toga listens to a worried middle-aged Roman merchant in a brown tunic who talks anxiously about money beside his stall of amphorae, oil lamps glowing"),
            Scene(narration="Primero repites su palabra clave: ¿el presupuesto? Luego nombras lo que se siente en el aire: parece que hay presión desde arriba.", image_subject="Close-up of the older stoic mentor with a short grey beard and cream wool toga speaking a few calm words, then the worried Roman merchant in a brown tunic lowers his shoulders and exhales with relief, oil lamp light"),
            Scene(narration="Y cierras con una pregunta que lo pone a pensar contigo: ¿cómo podríamos presentarlo para que pase?", image_subject="The Roman merchant in a brown tunic looks up thoughtfully, then picks up a wax tablet and starts sketching an idea while the older mentor in a cream toga watches quietly, warm lamp light at dusk"),
            Scene(narration="El espejo abre, la etiqueta valida y la pregunta dirige. Anota qué obtuviste. Día cuarenta y uno de noventa.", image_subject="Wide shot: the older stoic mentor in a cream toga and the Roman merchant in a brown tunic lean together over a wax tablet on the market stall, nodding, golden lamp light, slow pull-back into the dark evening market"),
        ],
        social_caption="Espejo para abrir, etiqueta para validar, pregunta abierta para dirigir. En ese orden y en la misma conversación. #negociacion #chrisvoss #empatia #comunicacion #estoicismo",
        reddit_title="Encadenar espejo, etiqueta emocional y pregunta abierta en una misma conversación",
        reddit_body="Por separado, cada técnica de empatía táctica ayuda; en secuencia se potencian. Primero se repite la palabra clave del otro para que amplíe, luego se nombra la emoción que se percibe ('parece que hay presión desde arriba') y al final se lanza una pregunta abierta que lo invita a resolver ('¿cómo podríamos presentarlo para que pase?'). La idea es que el espejo abre, la etiqueta valida y la pregunta dirige. ¿Alguien ha probado encadenarlas o suelen usar una sola?"
    ),
    42: VideoPlan(
        hook_text="¿SONASTE A CUIDADO O A TÉCNICA?",
        scenes=[
            Scene(narration="La misma frase, en dos bocas distintas, suena a cuidado o suena a manipulación.", image_subject="In a candlelit Roman courtyard, a young Roman man in a dark blue tunic speaks to a Roman woman in an ochre stola with a forced, too-wide smile; she slowly crosses her arms and steps back, unconvinced"),
            Scene(narration="Revisa tu semana. ¿Dijiste yo veo que estás molesto, en vez de parece que estás molesto?", image_subject="At night, the same young Roman man in a dark blue tunic sits alone at a wooden desk by a single oil lamp, rereading notes scratched on a wax tablet, frowning in honest self-examination"),
            Scene(narration="¿Respetaste el silencio después de la etiqueta, o lo rellenaste por nervios?", image_subject="Close-up of the young Roman man's hand holding a bronze stylus, pausing over the wax tablet, then calmly crossing out a line, oil lamp flame flickering"),
            Scene(narration="La bitácora es tu afinador. Sin ella, la técnica suena a técnica. Día cuarenta y dos de noventa.", image_subject="At dawn, the young Roman man in a dark blue tunic closes the wax tablet and steps out onto a stone terrace overlooking an ancient city as golden morning light falls across his calm face"),
        ],
        social_caption="La misma etiqueta suena a cuidado o a manipulación según cómo la digas. Revisa tu semana antes de seguir. #inteligenciaemocional #habitos #comunicacion #autoconocimiento #estoicismo",
        reddit_title="Por qué una misma frase empática puede sonar a manipulación",
        reddit_body="Las técnicas de etiquetado emocional dependen mucho del tono y del momento. Un error frecuente es meter el 'yo' ('yo veo que estás molesto') en lugar de una formulación más neutral ('parece que estás molesto'), o rellenar el silencio que debería venir después. Revisar al final de la semana qué etiquetas funcionaron y cuáles sonaron forzadas ayuda a calibrar. ¿Les ha pasado que alguien use una técnica de comunicación con ustedes y se note demasiado?"
    ),
    43: VideoPlan(
        hook_text="TRES PREGUNTAS QUE DEBES TENER MEMORIZADAS",
        scenes=[
            Scene(narration="Bajo presión no usas lo que entiendes. Usas lo que tienes automatizado.", image_subject="Inside a dim Roman council chamber lit by braziers, several men in togas argue heatedly around a long table while an older stoic mentor with a short grey beard and a cream wool toga sits completely calm, watching"),
            Scene(narration="Memoriza tres. ¿Cómo podríamos resolver esto juntos? ¿Qué es lo más importante para ti? ¿Qué nos impide avanzar?", image_subject="The older stoic mentor in a cream toga turns to an angry Roman senator in a toga with a purple stripe and speaks calmly with open palms; the chamber quiets, brazier light"),
            Scene(narration="Y cambia cada ¿estás de acuerdo? por una de ellas. La calibrada no pide permiso: pide pensamiento.", image_subject="Close-up of the Roman senator with a purple-striped toga pausing, looking down in thought, his anger fading into reflection, warm brazier light on his face"),
            Scene(narration="Quien piensa contigo, construye contigo. Día cuarenta y tres de noventa.", image_subject="The older stoic mentor in a cream toga and the senator in a purple-striped toga stand side by side over a large map spread on the council table, both pointing at it together, golden light, slow push-in"),
        ],
        social_caption="¿Cómo podríamos resolver esto juntos? ¿Qué es lo más importante para ti? ¿Qué nos impide avanzar? Memorízalas. #negociacion #chrisvoss #liderazgo #comunicacion #preguntas",
        reddit_title="Un banco de tres preguntas abiertas para conversaciones bajo presión",
        reddit_body="Chris Voss insiste en memorizar preguntas calibradas porque bajo presión uno no usa lo que entiende, usa lo que tiene automatizado. Un banco mínimo: '¿cómo podríamos resolver esto juntos?', '¿qué es lo más importante de esto para ti?' y '¿qué nos está impidiendo avanzar?'. La propuesta es reemplazar las preguntas de confirmación tipo '¿estás de acuerdo?' por alguna de estas, que invitan a pensar en lugar de aceptar. ¿Tienen alguna pregunta que usen siempre cuando una conversación se traba?"
    ),
    44: VideoPlan(
        hook_text="EL PORQUÉ ACUSA AUNQUE NO QUIERAS",
        scenes=[
            Scene(narration="¿Por qué hiciste eso? Aunque no quieras, suena a acusación.", image_subject="In a Roman sculptor's workshop at night, a stern master craftsman with a dark beard and a leather apron questions a young apprentice standing beside a cracked marble block; the apprentice stiffens and folds his arms defensively, lamp light"),
            Scene(narration="Cámbialo por: ¿qué te llevó a hacerlo? El qué y el cómo invitan a explicar sin defenderse.", image_subject="The master craftsman with a dark beard and leather apron softens, sits down on a wooden stool beside the cracked marble block, and the young apprentice relaxes and begins to explain with his hands, warm lamp light"),
            Scene(narration="Y en tu conversación más tensa, baja la voz. Lenta, grave, que caiga al final de cada frase.", image_subject="Close-up of the master craftsman with a dark beard speaking slowly and calmly in the dim workshop, a steady oil lamp flame beside him, golden dust in the air"),
            Scene(narration="La calma es contagiosa: regula al otro antes que cualquier argumento. Día cuarenta y cuatro de noventa.", image_subject="The master craftsman and the young apprentice work side by side on the marble block, the apprentice nodding calmly, chisel in hand, warm golden lamp light, slow pull-back across the dark workshop"),
        ],
        social_caption="¿Por qué hiciste eso? suena a juicio. ¿Qué te llevó a hacerlo? invita a explicar. Y baja la voz. #comunicacion #liderazgo #chrisvoss #inteligenciaemocional #estoicismo",
        reddit_title="Cambiar el '¿por qué?' por '¿qué te llevó a...?' en conversaciones tensas",
        reddit_body="Preguntar '¿por qué hiciste X?' suele sonar a reproche aunque la intención sea entender. Reformularlo como '¿qué te llevó a X?' o '¿cómo llegaste a eso?' tiende a producir explicaciones en lugar de defensas. Chris Voss suma un segundo ajuste: en la conversación más tensa, usar una voz lenta, grave y descendente al final de las frases, porque la calma se contagia antes que cualquier argumento. ¿Notan diferencia cuando alguien les pregunta 'por qué' frente a 'qué te llevó'?"
    ),
    45: VideoPlan(
        hook_text="DEJA DE PERSEGUIR EL SÍ",
        scenes=[
            Scene(narration="Perseguir el sí pone al otro a la defensiva.", image_subject="In a candlelit Roman villa hall, an eager young Roman trader in a green tunic pushes a scroll toward a seated wealthy patrician in a white toga, who leans back away from him, unimpressed"),
            Scene(narration="Pregunta para que te digan que no: ¿sería descabellado considerar esta alternativa?", image_subject="The young Roman trader in a green tunic steps back, lowers the scroll, and asks a calm question; the seated patrician in a white toga uncrosses his arms and leans slightly forward, candlelight"),
            Scene(narration="Decir no, no es descabellado, lo deja en control. Y a ti te da el avance.", image_subject="Close-up of the patrician in a white toga taking the scroll from the trader's hand, unrolling it and reading with growing interest, warm candlelight on his face"),
            Scene(narration="¿Alguien te dejó en visto? Escríbele: ¿has descartado este tema? Nadie quiere que su silencio sea un portazo. Día cuarenta y cinco de noventa.", image_subject="A Roman messenger hands a sealed letter with a wax seal to the patrician in a white toga at night; he breaks the seal immediately and starts reading, golden lamp light, slow push-in"),
        ],
        social_caption="Perseguir el sí genera defensas. ¿Sería descabellado considerar esto? deja al otro en control y te da el avance. #negociacion #chrisvoss #ventas #comunicacion #persuasion",
        reddit_title="Preguntas orientadas al 'no' en lugar de buscar el 'sí'",
        reddit_body="Una idea de Chris Voss es que perseguir el 'sí' pone a la otra persona a la defensiva, mientras que una pregunta que se responde con 'no' le deja sensación de control. Ejemplo: '¿sería descabellado considerar esta alternativa?'. Lo mismo para reactivar una conversación que quedó en visto: '¿has descartado seguir con este tema?' suele recibir respuesta rápida porque nadie quiere que su silencio se lea como un rechazo definitivo. ¿Lo han probado en ventas o en correos sin respuesta?"
    ),
}
