W='📲 Escríbenos: +58 424-5764476'
H='#corretajedeseguros #seguros #barquisimeto #venezuela'
def cap(hook,body,cta=True,src=None,extra=''):
    s=f'{hook}\n\n{body}\n\n'+(f'{W}\n' if cta else '')+H+extra
    if src: s+=f'\n\n{src}'
    return s+'\n'
# clave = final del nombre de carpeta ; valor = (caption, nota interna o None)
C={
'Reel 12 uvas, 12 planes':(cap('12 uvas, 12 deseos. 🍇','Algunos dependen de la suerte; otros, de un plan. Gracias por confiar en nosotros este año. ¡Feliz 2027! 🧡',False,
   'Fuente: Infobae (2023) y Wikipedia, «Twelve Grapes» (costumbre popularizada en Alicante hacia 1909).'),
   'El reel no tiene audio. Agrega la música en Instagram o CapCut (instrumental venezolano suave, con toque de gaita).'),
'Carrusel Tu pase de abordar a 2027':(cap('Vuelo 2026 → 2027, embarque inmediato. ✈️','Antes de despegar, revisa tu equipaje: sumas aseguradas, beneficiarios, números de emergencia y RCV. ¿Lo revisamos juntos? 🤝🏻',True,
   'Fuentes: BCV, inflación 2025 (dato oficial publicado en 2026). RCV obligatoria: Ley de Transporte Terrestre.'),None),
'Carrusel El propósito que no se rinde':(cap('Guarda este post: lo vas a necesitar el martes 12. 🔋','Es el día en que más gente abandona sus propósitos. Hay unos que se hacen una sola vez y te cuidan todo el año: revisar tu póliza, guardar el número de emergencias y agendar tu chequeo. 🛡️',True,
   'Fuente: Strava y Runna, «Quitter\'s Day».'),None),
'Carrusel Volvemos a clases':(cap('Uniforme, útiles, lonchera… ¿y la póliza? ✅','Muchos colegios tienen una póliza de accidentes para sus alumnos. Pregunta qué cubre la del tuyo y revisa la de tu familia. Te orientamos. 🤝🏻',True),
   'Por confirmar con el cliente: que la redacción sobre la póliza escolar («puede cubrir en el plantel, el trayecto y paseos») calce con lo que ofrecen.'),
'Carrusel Guía del peregrino':(cap('¿Vienes a Barquisimeto el 14? Esta guía es para ti. 🙏🏼','Cronograma, ruta de Santa Rosa a la Catedral y lo que no puede faltar para caminar con la Divina Pastora. Guárdala y compártela con quien viene de afuera. 🧡',False,
   'Fuentes: Arquidiócesis de Barquisimeto (cronograma 2027 y recorrido, vía Últimas Noticias), El Diario y ACI Prensa.',' #divinapastora'),
   'La ruta usa las paradas del mapa oficial 2024. Si la Arquidiócesis publica cambios para 2027, hay que ajustarla.'),
'Carrusel El bolso del peregrino':(cap('Lo que llevamos el 14 de enero. 🎒','Agua y protector para el cuerpo, el rosario para el corazón y el carnet del seguro por si acaso. Acuerda un punto de encuentro con tu familia. Caminamos contigo. 🧡',False,
   'Fuentes: El Diario (recorrido) y ACI Prensa (asistencia 2024).',' #divinapastora'),None),
'Carrusel El invitado silencioso':(cap('Hay un invitado que vive en millones de casas… y casi nadie lo nota. 🫀','Se llama hipertensión y el 44% de quienes la tienen no lo sabe. Enero es buen mes para medirte la tensión y hacer tu chequeo. Te orientamos. 🛡️',True,
   'Fuente: OMS, nota descriptiva e informe mundial sobre hipertensión (2025).'),None),
'Carrusel Serpientes y escaleras':(cap('¿En qué casilla vas este año? 🎲','La prevención te hace subir y los imprevistos te bajan. Que tu 2027 tenga más escaleras que serpientes. 🛡️',True,
   'Fuente: sismos Mw 7,2 y 7,5 del 24/06/2026, EMSC (informe especial).'),
   'Por confirmar con el cliente: que «daños eléctricos» sea una cobertura que manejan.'),
'Carrusel Propósitos 2027 que sí dependen de ti':(cap('Casi un mes de 2027. ¿Cómo van esos propósitos? 🙌🏼','Moverte más, ahorrar, viajar… cada uno se cuida mejor con prevención. Te orientamos para que el tuyo tenga respaldo todo el año. 🛡️',True),None),
'Carrusel Volver a la rutina':(cap('Volvió la rutina… y con ella, la lista infinita. 📝','A veces la mente pesa más que la agenda, y eso también es salud. Muévete, descansa, conversa y, si pesa demasiado, busca ayuda profesional. 🧡',True,
   'Fuente: OMS, nota descriptiva «Depresión», y OPS (septiembre 2025).'),None),
'Reel Lo que tu yo de diciembre te agradece':(cap('Querido yo de enero: gracias. 🥂','El chequeo hecho, los papeles del carro al día y el número de emergencias guardado. Empieza 2027 cuidado. 🛡️',True),None),
'Carrusel Tu negocio volvió de vacaciones':(cap('Enero ya arrancó. ¿Y el checklist de tu local? ✅','Tablero, inventario, seguridad y póliza: cuatro revisiones para que tu negocio siga el año protegido. 🛡️',True),
   'Por confirmar con el cliente: que «daños eléctricos» e «interrupción de negocio» sean coberturas que manejan.'),
'Carrusel Red flags de tu póliza':(cap('Si te pasa con tu pareja, corre. Si te pasa con tu póliza… revísala. 🚩💚','No saber qué cubre o acordarte de ella solo el día del imprevisto son señales para revisarla con calma. Te orientamos. 🛡️',True),None),
"Carrusel Carnaval, ¿pa' dónde vas?":(cap("Carnaval 2027: ¿pa' dónde vas? 🎭🚗",'Sea cual sea el plan, revisa el carro, deja la casa protegida y lleva tu seguro de salud a mano. Que lo único que se te pegue sea el calipso. 🛡️',True,
   'Fuentes: Carnaval de El Callao, Patrimonio Cultural Inmaterial de la Humanidad (UNESCO, 2016). RCV obligatorio: Ley de Transporte Terrestre.'),None),
'Carrusel Ciudad crepuscular':(cap('Nos dicen la Ciudad Crepuscular por nuestros atardeceres. 🌇','Pero de noche también cambia la vía. Si sales en Carnaval: luces encendidas, casco, cero alcohol y papeles al día. 🚗',True,
   'Fuentes: OSV y Paz Activa, vía El Diario (feb. 2025); OSV, informe de diciembre de 2025; Wikipedia, «Barquisimeto».'),None),
'Carrusel Te quiero, por eso':(cap('Hay pruebas de amor que no salen en las películas. 💌','Guardar los datos médicos de tu familia o revisar el RCV antes de la escapada. Así también se dice «te quiero». 🧡',True,
   'Fuente: RCV obligatorio para circular, Ley de Transporte Terrestre.'),None),
'Reel Amor es':(cap('Amor es preguntar «¿llegaste bien?». 🧡','Feliz Día del Amor y la Amistad. Gracias por dejarnos ayudarte a cuidar lo que más quieres. 💌',False),
   'El reel trae un fondo sonoro original (latido, transiciones y campanita). Si prefieren música de Instagram, bajen el volumen del original o usen la versión sin audio.'),
'Carrusel Un día de apagón en el negocio':(cap('7:00 am abres. 11:00 am se va la luz. ¿Te suena? ⚡','Protector de voltaje, inventario con fotos y respaldo de la información: así se cierra el día tranquilo. Te orientamos. 🛡️',True,
   'Fuente: El Diario (cortes eléctricos, agosto 2026).'),None),
'Carrusel La lista de la nevera':(cap('Enero pasó volando. ¿Cómo va tu lista de la nevera? 📝','Si algún propósito se quedó sin tachar, febrero es buen mes para retomarlo, esta vez con plan. Te orientamos. 🧡',True,
   'Fuente: OMS, informe mundial sobre hipertensión (2025).'),None),
}
