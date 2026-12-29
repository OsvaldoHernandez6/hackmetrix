"""Cifras, textos y puntaje del Radar → data.json. Editar aquí y correr src/build.py"""
import json, base64, statistics as st, pathlib
R = pathlib.Path(__file__).parent
def logo(f):
    b = (R/'logos'/f).read_bytes(); m = 'image/png' if f.endswith('png') else 'image/svg+xml'
    return f'data:{m};base64,'+base64.b64encode(b).decode()
V,C,E,P = 'Video','Carrusel','Encuesta','Publicación'
def g(*rows): return [dict(date=a,type=t,r=r,c=c,s=s,topic=x) for a,t,r,c,s,x in rows]
G = {
'hackmetrix': g(('2 meses',P,23,0,7,'Actualización del incidente de seguridad'),('2 meses',P,21,0,2,'SHIFT WFM logra ISO 27001'),('3 meses',P,8,0,3,'Kobra logra ISO 27001'),('3 meses',P,21,1,3,'Fintree logra ISO 27001'),('4 meses',P,16,3,4,'Push HR logra ISO 27001'),('4 meses',P,77,8,3,'Bienvenida al nuevo líder de Offensive Security'),('4 meses',P,34,6,8,'Eniax logra ISO 27001'),('4 meses',P,23,0,2,'Chattigo se recertifica en ISO 27001'),('6 meses',P,18,0,1,'Cliente certificado: Definity'),('6 meses',P,18,0,4,'Cliente certificado de riesgo financiero'),('6 meses',P,56,1,9,'Convocatoria a partners en México'),('6 meses',P,9,0,0,'Cliente certificado: Verificado.ai')),
'delta': g(('2 horas',V,1,0,0,'Ransomware: ranking de países de la región'),('5 días',P,12,0,3,'Saludo de fin de año'),('6 días',V,10,0,2,'Qué comparte tu equipo con la IA'),('1 semana',P,7,0,2,'Cuatro ataques de diciembre y cómo evitarlos'),('1 semana',P,120,1,8,'¿La IA reemplazará a tu equipo de ciberseguridad?'),('1 semana',P,0,0,0,'Webinar: hoy es el día'),('1 semana',V,17,0,3,'Webinar: falta un día'),('1 semana',P,8,0,2,'Agentes de IA que siguen órdenes maliciosas'),('2 semanas',P,4,1,0,'Filtraciones, el riesgo más frecuente en México'),('2 semanas',P,3,1,0,'Intentos de ransomware en México'),('2 semanas',P,3,1,0,'Contención automática ante ataques con IA'),('2 semanas',P,2,0,1,'Webinar: agentes de IA')),
'calut': g(('4 días',P,1,0,0,'Saludo de Navidad'),('2 semanas',P,6,0,2,'Pódcast: Ley 21.719 con Harvey Abogados'),('1 mes',P,0,0,0,'La Ley 21.719 cambió de fecha'),('1 mes',P,1,0,0,'Nueva identidad visual'),('1 mes',P,1,0,0,'Adelanto de un nuevo agente de IA'),('4 meses',P,1,0,0,'Historia del fundador'),('4 meses',P,3,1,0,'Cuando llega la notificación de la ANCI'),('4 meses',P,1,0,0,'1.154 operadores de importancia vital'),('5 meses',P,4,0,0,'Alianza con Emprelatam'),('8 meses',P,1,0,0,'Cupos para primeros clientes'),('8 meses',P,0,0,0,'Costo de no cumplir'),('8 meses',P,1,0,1,'Obligaciones de la Ley 21.663')),
'strike': g(('4 días',E,2,0,0,'Encuesta: puntos ciegos de seguridad'),('5 días',V,13,0,2,'Saludo de fin de año'),('6 días',C,9,0,0,'¿Estás listo para un ataque con ARTEX?'),('1 semana',P,17,1,3,'Investigación: fallas en una app de música con IA'),('1 semana',C,10,0,0,'Carta de un hacker a Santa'),('1 semana',P,45,4,2,'Cierre de año con la comunidad'),('1 semana',P,22,2,3,'Cuatro meses de bug bounty con IA'),('2 semanas',P,29,3,5,'Investigación: ARTEX a prueba'),('2 semanas',E,0,0,0,'Trivia: cómo burlaron el MFA'),('2 semanas',P,17,1,2,'Gira con partner en Brasil'),('2 semanas',P,22,2,1,'Investigación: doxing como servicio'),('2 semanas',P,19,0,0,'Diciembre no baja el riesgo')),
}
def brand(id,name,handle,slug,foll,p30,last,lg,size,foot,pos,ig,ads,chile,client=False):
    t=[p['r']+p['c']+p['s'] for p in G[id]]; assert len(t)==12
    return dict(id=id,name=name,handle=handle,url=f'https://www.linkedin.com/company/{slug}/',logo=logo(lg),followers=foll,posts30=p30,last=last,size=size,footprint=foot,grid=G[id],medianInteractions=st.median(t),avgInteractions=round(st.mean(t),1),pos=pos,ig=ig,ads=ads,chile=chile,isClient=client)
LIB='https://www.linkedin.com/ad-library/search?accountOwner='
brands=[
 brand('hackmetrix','Hackmetrix','hackmetrix.com/cl','hackmetrix',24000,0,'hace 2 meses','hackmetrix.svg','51–200','Ciudad de México, Santiago y Buenos Aires',
  dict(promise='Certificarse hasta 10 veces más rápido',offer='Plataforma de cumplimiento con IA + ethical hacking',audience='Startups, fintech y empresas medianas',tone='Celebratorio, cercano',price='US$10.000 de plataforma + US$8.000 por norma al año, en AWS'),
  dict(followers=197,posts30=0,last='28 nov 2024',url='https://www.instagram.com/hackmetrix/',note='Quedó detenido en memes y videos de su academia de hackers. No habla de cumplimiento.'),
  dict(count=1,country='México',themes=['Programa de partners','ISO 27001','PCI DSS','SOC 2','Pentesting'],spec='FMT → imagen única<br>CTA → escribir a un correo',summary='Busca al menos 5 partners de cloud, ciberseguridad o consultoría en México, con comisiones de hasta 35%. No vende a clientes finales.',alert='Cierra con un correo y sin formulario: cuesta medir cuántos interesados genera.',library='https://www.linkedin.com/ad-library/detail/1457479514'),2,True),
 brand('delta','Delta Protect','deltaprotect.com','delta-protect',5900,15,'28 dic 2026','delta.svg','11–50','Ciudad de México; equipo remoto',
  dict(promise='Centro de comando con IA y expertos',offer='Seis líneas de servicio + plataforma Apolo',audience='Pymes, startups y corporativos',tone='Consultivo, basado en datos',price='No publicado'),
  dict(followers=2162,posts30=2,last='28 dic 2026',url='https://www.instagram.com/delta.protect/',note='Adapta los datos y webinars de LinkedIn con un diseño consistente. Es la mayor audiencia del grupo.'),
  dict(count=1,country='México',themes=['Contratación','Pentesting'],spec='FMT → imagen con enlace<br>CTA → Aplicar',summary='Oferta de trabajo para un pentester en Ciudad de México, publicada desde el perfil de una persona del equipo.',alert='',library='https://www.linkedin.com/ad-library/detail/1550856984'),0),
 brand('calut','Calut','calut.io','calut-spa',20,2,'hace 4 días','calut.png','2–10','Providencia, Santiago',
  dict(promise='Un equipo de ciberseguridad para tu empresa',offer='Plataforma GRC con analistas de IA',audience='Operadores de importancia vital y regulados',tone='Didáctico, normativo',price='No publicado'),
  dict(followers=103,posts30=12,last='27 dic 2026',url='https://www.instagram.com/calut_io/',note='La más activa: clips del pódcast “Calut Responde” y piezas de producto. Renovó su grilla el 27 de diciembre.'),
  dict(count=0,country='—',themes=[],spec='',summary='Sin anuncios en la biblioteca de LinkedIn. Depende del contenido, el pódcast y sus checklists descargables.',alert='',library=LIB+'Calut'),3),
 brand('strike','Strike','strike.sh','strike-sh',14000,16,'hace 4 días','strike.svg','51–200','Nueva York; opera en Latinoamérica',
  dict(promise='Validación híbrida continua',offer='Pentesting continuo con IA y validación humana',audience='Grandes organizaciones',tone='Técnico, con humor hacker',price='No publicado'),
  dict(followers=708,posts30=5,last='23 dic 2026',url='https://www.instagram.com/strikesecurity/',note='Muestra equipo, eventos y cultura hacker. La identidad visual más reconocible.'),
  dict(count=0,country='—',themes=[],spec='',summary='Sin anuncios, según el dato entregado y una búsqueda acotada. Crece con investigación propia, eventos y guías comparativas para buscadores.',alert='',library='https://www.linkedin.com/ad-library/'),1),
]
F=lambda t,x:dict(title=t,text=x)
Rr=lambda t,x,p:dict(title=t,text=x,priority=p)
D=dict(
meta=dict(title='Radar Competitivo · Hackmetrix',client='Hackmetrix',demo=False,category='ciberseguridad y cumplimiento',market='Chile',extractionDate='diciembre de 2026',railTag='HACKMETRIX · DIC 2026',
 thesis='Hackmetrix lidera en LinkedIn, pero lleva dos meses sin publicar ahí',
 sub='Benchmark de LinkedIn, Instagram y anuncios de 4 marcas, con un diagnóstico puntuado y las oportunidades que nadie está tomando en Chile.',
 panoramaDesc='Una plataforma regional, una local, un especialista técnico y Hackmetrix, comparados con las mismas métricas.',
 heatCap='Qué temas comunica cada marca en sitios, redes y anuncios. Certificación, ethical hacking e IA los usan todas; investigación propia tiene una sola dueña. Las leyes chilenas aún no tienen una voz con escala.',
 scatterCap='Horizontal, tamaño de comunidad; vertical, cuánto responde. Hackmetrix lidera en ambos ejes, pero su círculo está punteado: cero publicaciones en 30 días.',
 dotsCap='Cada punto es una de las últimas 12 publicaciones propias. En Hackmetrix, los puntos más altos son personas y convocatorias, no certificaciones.',
 waffleCap='Las últimas 12 publicaciones por formato. Hackmetrix y Calut no usaron video, carrusel ni encuestas.',
 adsDesc='Biblioteca de anuncios de LinkedIn y de Meta. Las fichas de LinkedIn no muestran fechas ni inversión; Google Ads no fue revisado.',
 divergeCap='Diferencia contra el promedio de sus tres competidores. Gana en lo que construyó (alcance y respuesta) y pierde en lo que dejó de hacer (publicar).',
 dxDesc='Puntaje sobre 100 con una rúbrica de 8 dimensiones ponderadas. Los puntos son criterio propio a partir de los datos del Radar.',
 searchHint='“incidente”, “Calut” o “partners”',
 method='Corte: 28 de diciembre de 2026. LinkedIn se leyó ordenado por recientes; interacciones = reacciones + comentarios + compartidos de las últimas 12 publicaciones propias, sin compartidos. LinkedIn redondea los seguidores y muestra fechas relativas. En Instagram no se veían likes sin iniciar sesión. Los sitios se leyeron con extracción automática: que algo no aparezca no prueba que no exista. Meta se revisó por palabra clave para Hackmetrix y Delta Protect; para Calut y Strike se usó el dato entregado.'),
brands=brands,
panorama=dict(claims=[
 dict(id='hackmetrix',a='Certificarse hasta 10 veces más rápido',b='3 a 12 meses para una empresa mediana, en sus preguntas frecuentes',t='No explica contra qué se compara. Es la promesa más visible y la menos respaldada.'),
 dict(id='delta',a='Certificarse en semanas, no en meses',b='4 a 6 meses, en prensa de noviembre de 2026',t='Además publica 200, 300 y 350 clientes según la página.'),
 dict(id='calut',a='5 analistas de IA, en su portada',b='14 agentes, en un artículo de su blog',t='También ofrece prescindir de consultores, pero el mismo artículo dice que siguen siendo necesarios.'),
 dict(id='strike',a='97% de precisión y 6.000 vulnerabilidades críticas',b='Publica cómo calcula ambas cifras, sin tamaño de muestra',t='La única que muestra método. Es el estándar a superar.')]),
linkedin=dict(conclusions=[
 F('La comunidad más grande está en silencio','24 mil seguidores, 1,7 veces los de Strike y 4 veces los de Delta Protect. Su última publicación propia visible es de hace dos meses.'),
 F('Cuando publica, le responden','Tiene la mediana más alta del grupo: 24 interacciones por post, contra 19,5 de Strike y 7 de Delta Protect. El problema es el ritmo, no el interés.'),
 F('Las personas rinden más que los sellos','La bienvenida a un líder técnico logró 88 interacciones. Las felicitaciones por certificación se mueven entre 9 y 48, con una plantilla casi idéntica.'),
 F('Strike instaló la voz experta','Firma investigaciones con nombre y apellido, hace trivias y muestra comunidad. Publicó 16 veces en 30 días.'),
 F('Delta Protect publica mucho y logra poco','15 publicaciones en 30 días con una mediana de 7. Un solo post sobre IA y empleo sumó 129: sin él, la cuenta casi no conversa.')],
 recommendations=[
 Rr('Volver con dos o tres posts por semana','Partir con el cierre del incidente y seguir con voces del equipo. No esperar una campaña para reaparecer.','alta'),
 Rr('Poner al CEO y al equipo técnico al frente','La búsqueda de CISO del CEO, compartida por la marca, llegó a 132 reacciones. Es la señal más clara de qué quiere leer su comunidad.','alta'),
 Rr('Convertir certificaciones en casos','Cambiar la plantilla de felicitación por tres datos: plazo real, obstáculo y negocio que se destrabó.','alta'),
 Rr('Sumar formatos','Probar un carrusel y un video corto por semana. Hoy sus 12 últimas son imagen, enlace o texto.','media')]),
instagram=dict(conclusions=[
 F('Dos años sin publicar','El último post visible de Hackmetrix es del 28 de noviembre de 2024 y habla de su academia, no de lo que hoy vende.'),
 F('Calut usa Instagram como vitrina','Con 103 seguidores, publica más que todas: 12 piezas o más en diciembre, varias tomadas de su pódcast.'),
 F('Nadie construyó escala aquí','La cuenta más grande, Delta Protect, tiene 2.162 seguidores. Es un canal de respaldo para las cuatro.')],
 recommendations=[
 Rr('Decidir: ordenar o cerrar','Dejar un perfil mínimo con 6 a 9 piezas vigentes y enlace al sitio, o retirarlo. El abandono resta en una marca de confianza.','media'),
 Rr('Reutilizar, no producir aparte','Adaptar los videos del equipo hechos para LinkedIn. No merece presupuesto propio.','media')]),
metaAds=dict(conclusions=[
 F('Nadie está pautando para vender en Chile','Entre las cuatro marcas aparecen dos anuncios en LinkedIn. Ninguno vende a clientes finales ni apunta a Chile.'),
 F('Hackmetrix invierte en canal, no en demanda','Su único anuncio recluta partners mexicanos. Tiene sentido comercial, pero deja sola la conversación chilena.'),
 F('El de Delta Protect es una vacante','Promueve la búsqueda de un pentester. No compite por clientes.'),
 F('Meta no es campo de batalla','No se encontraron anuncios propios de Hackmetrix ni de Delta Protect al buscar sus nombres.')],
 recommendations=[
 Rr('No pautar todavía en Chile','Primero cerrar el incidente y tener una página de confianza. Antes de eso, la pauta lleva visitas a la duda.','alta'),
 Rr('Entrar luego con un diagnóstico gratuito','LinkedIn, segmentado a fintech, SaaS y proveedores de operadores de importancia vital.','alta'),
 Rr('Agregar formulario al anuncio de partners','Reemplazar el correo por un formulario de LinkedIn para medir costo por interesado.','media'),
 Rr('Revisar Google Ads','Es donde se busca “certificación ISO 27001 Chile”. Falta saber quién compra esos términos.','media')],
 territories=dict(labels=['ISO 27001','Ley 21.719','Ley 21.663','Ethical hacking','IA','SOC 24/7','Investig. propia','Casos clientes'],
  values=dict(hackmetrix=[1,.5,0,1,1,0,0,1],delta=[1,0,0,1,1,1,0,1],calut=[1,1,1,.5,1,0,0,0],strike=[.5,0,.5,1,1,0,1,1]),
  notes=dict(hackmetrix={'1':'En portada y blog; un artículo tiene la fecha antigua'},calut={'3':'Versión básica incluida'},strike={'0':'Informes de apoyo, no certifica','2':'Solo en su guía de Chile'}))),
confianza=dict(desc='En octubre, Hackmetrix informó un acceso no autorizado a su infraestructura. Para una marca que vende seguridad, esto pesa más que cualquier métrica de redes.',
 timeline=[dict(d='1–2 jun 2026',t='Acceso no autorizado',x='Un tercero usa credenciales privilegiadas de AWS y extrae secretos técnicos.',hot=True),
  dict(d='11 oct 2026',t='Divulgación en internet',x='Se publica parte del contenido de repositorios de GitHub.',hot=True),
  dict(d='16 oct 2026',t='Comunicado de avances',x='La empresa explica lo ocurrido y separa lo confirmado de lo pendiente.'),
  dict(d='Nov 2026',t='Clientes siguen preguntando',x='Su boletín reconoce consultas sobre si nuevos ataques se relacionan con el incidente.'),
  dict(d='28 dic 2026',t='Sin cierre encontrado',x='No se halló una actualización posterior al comunicado de octubre.',hot=True)],
 regulation=[dict(d='Vigente',t='Ley 21.663 · alerta en 3 horas',x='Plazo para el primer aviso de un incidente significativo a la ANCI.'),
  dict(d='19 nov 2026',t='Primer estándar de la ANCI en consulta',x='Su versión final puede redefinir qué se le pide a cada empresa.'),
  dict(d='23 nov 2026',t='Se posterga la Ley 21.719',x='La ley de datos personales ya no parte el 1 de diciembre de 2026.',hot=True),
  dict(d='3 jul 2027',t='Inicio de finanzas abiertas',x='Fecha que la CMF mantiene en su consulta de diciembre.'),
  dict(d='15 oct 2027',t='Entra en vigencia la Ley 21.719',x='La fecha que hoy corresponde comunicar.')],
 confirmed=['Se usaron tokens de GitHub para descargar repositorios de algunas organizaciones','No hay evidencia de una vulnerabilidad explotada en la plataforma, según la empresa','La empresa descarta evidencia de compromiso en otros diez módulos y en Ethical Hacking'],
 open=['Cómo llegaron las credenciales al tercero','Si hubo actividad posterior con otras credenciales','El alcance de los comandos ejecutados en servidores'],
 done=['Rotación de credenciales y eliminación de más de 1.200 secretos','Investigación forense con un tercero especializado','Reporte a la ANCI y acciones judiciales'],
 conclusions=[F('El comunicado fue bueno; el silencio, no','El texto de octubre es claro y técnico. Después no apareció otra publicación propia en LinkedIn, y la última impresión quedó ahí.'),
  F('Los rivales no lo están usando','En lo revisado, ninguno menciona el incidente. Hay espacio para que Hackmetrix cuente el cierre con sus propias palabras.'),
  F('Una fecha antigua también resta confianza','Un artículo de Hackmetrix y la landing de Calut siguen diciendo que la ley de datos parte el 1 de diciembre de 2026.'),
  F('ISO 27001 no aparece nombrada en la ley','En los artículos revisados de la Ley 21.663 no se menciona. Decir “ayuda a cumplir” es defendible; “la ley la exige”, no.')],
 recommendations=[Rr('Publicar el cierre, o un avance con fecha','Qué se resolvió, qué falta y qué cambió. Validado por legal y por el equipo forense.','alta'),
  Rr('Abrir una página de confianza permanente','Certificaciones, prácticas, historial del incidente y contacto directo de seguridad.','alta'),
  Rr('Preparar a ventas','Una respuesta de un minuto y otra de una página para el cliente que pregunta.','alta'),
  Rr('Corregir la fecha de la Ley 21.719','Revisar los 11 artículos de agosto y la portada.','alta')]),
strategicOpportunities=dict(title='Oportunidades en Chile',subtitle='Caminos de comunicación que la categoría no está aprovechando',
 industryStats=[dict(value='1.154',label='instituciones calificadas como operadores de importancia vital',source='ANCI, vía LinkedIn',u='https://www.linkedin.com/company/calut-spa/posts/?feedView=all'),
  dict(value='72%',label='de 127 organizaciones dice no estar lista para la ley de datos',source='LemonTech y ACEC · muestra chica',u='https://www.itsitio.com/ch/seguridad/ley-de-proteccion-de-datos-se-posterga-a-octubre-de-2027-pero-el-72-de-las-empresas-no-esta-preparada/'),
  dict(value='41%',label='no tiene protocolo para reportar brechas, en la misma encuesta',source='LemonTech y ACEC',u='https://www.itsitio.com/ch/seguridad/ley-de-proteccion-de-datos-se-posterga-a-octubre-de-2027-pero-el-72-de-las-empresas-no-esta-preparada/'),
  dict(value='3 h',label='para la primera alerta de un incidente significativo',source='Ley 21.663',u='https://www.diariooficial.interior.gob.cl/publicaciones/2024/04/08/43820/01/2475674.pdf'),
  dict(value='15·10·27',label='nueva entrada en vigencia de la ley de datos personales',source='Diario Oficial',u='https://www.diariooficial.interior.gob.cl/publicaciones/2026/11/23/44606/01/2907953.pdf')],
 opportunities=[
  dict(title='Evidencia antes que velocidad',description='Todas prometen rapidez o IA y casi nadie muestra método. La primera que publique números con respaldo cambia la conversación.',hook='“Así se certificó”: tres clientes chilenos con plazo, horas de equipo y resultado.',platforms=['LinkedIn','Sitio']),
  dict(title='Contar el incidente como aprendizaje',description='Una empresa de seguridad que explica qué cambió puede ser más creíble que una que nunca habló. Requiere cierre técnico y visto bueno legal.',hook='Sesión con clientes: “Lo que cambiamos después de junio”.',platforms=['LinkedIn','Evento']),
  dict(title='La voz clara de la ley chilena',description='Calut domina el tema con 20 seguidores en LinkedIn. Hackmetrix tiene la audiencia para apropiárselo.',hook='“¿La ley te obliga?”: respuestas de un minuto, sin exagerar.',platforms=['LinkedIn','Blog']),
  dict(title='El proveedor del operador vital',description='1.154 instituciones reguladas empujarán exigencias a sus proveedores, que suelen ser el cliente ideal de Hackmetrix.',hook='Diagnóstico gratuito: “¿Tu cliente es un operador de importancia vital?”.',platforms=['LinkedIn Ads','Sitio']),
  dict(title='Fintech rumbo a julio de 2027',description='Finanzas abiertas mantiene su fecha. Hackmetrix ya tiene clientes y alianzas en el rubro.',hook='Calendario de preparación mes a mes con FinteChile.',platforms=['LinkedIn','Evento']),
  dict(title='Hackers con nombre y apellido',description='Strike es la única con investigación propia. Hackmetrix sumó a un líder técnico que su comunidad celebró.',hook='Una investigación mensual firmada por el equipo de Offensive Security.',platforms=['LinkedIn','Blog'])]),
diagnosticBrand=dict(scoreRows=[
  dict(dim='Alcance en LinkedIn',weight=15,pts=15,note='24 mil seguidores, la líder'),
  dict(dim='Ritmo en LinkedIn',weight=15,pts=0,note='0 posts en 30 días; Strike, 16'),
  dict(dim='Respuesta en LinkedIn',weight=15,pts=15,note='24 interacciones por post, la mediana más alta'),
  dict(dim='Confianza y reputación',weight=15,pts=5,note='Comunicado claro, incidente sin cierre visible'),
  dict(dim='Mensaje para Chile',weight=15,pts=8,note='21.719 con un artículo desactualizado; 21.663 no apareció'),
  dict(dim='Prueba y casos',weight=10,pts=7,note='Clientes chilenos y testimonios, sin cifras'),
  dict(dim='Anuncios',weight=10,pts=2,note='Uno, para partners en México'),
  dict(dim='Instagram',weight=5,pts=0,note='197 seguidores, sin publicar desde 2024')],
 gaps=[
  dict(dimension='Seguidores LinkedIn',values=dict(hackmetrix='24K',delta='5,9K',calut='20',strike='14K'),gapText='Ventaja construida en años. Es el activo que conviene reactivar primero.',severity='baja'),
  dict(dimension='Posts LinkedIn 30 días',values=dict(hackmetrix='0',delta='15',calut='2',strike='16'),gapText='La brecha más urgente y la más barata de cerrar.',severity='alta'),
  dict(dimension='Interacciones por post',values=dict(hackmetrix='24',delta='7',calut='1',strike='19,5'),gapText='Lidera por poco sobre Strike, que además publica todas las semanas.',severity='baja'),
  dict(dimension='Leyes chilenas',values=dict(hackmetrix='1 de 2',delta='0 de 2',calut='2 de 2',strike='1 de 2'),gapText='Calut tiene el contenido; Hackmetrix, la audiencia. Falta una página para la Ley 21.663.',severity='alta'),
  dict(dimension='Prueba chilena',values=dict(hackmetrix='Varios logos',delta='No identificada',calut='No visible',strike='1 logo'),gapText='Su mejor argumento frente a los tres. Hoy lo usa como felicitación y no como caso.',severity='media'),
  dict(dimension='Respaldo de cifras',values=dict(hackmetrix='No visible',delta='No visible',calut='No visible',strike='Parcial'),gapText='Strike publica su metodología. Igualarla exige reemplazar “10 veces más rápido”.',severity='alta')],
 verdict=dict(label='Gran comunidad, marca en silencio',
  description='Hackmetrix tiene el mejor punto de partida: más audiencia, más respuesta y clientes chilenos. Lo pone en riesgo una combinación de incidente sin cierre visible y dos meses sin publicar en LinkedIn. El salto está en recuperar confianza y volver a hablar, antes de invertir en pauta.',
  strengths=['La mayor comunidad de LinkedIn del grupo','La mediana de interacciones más alta','Clientes chilenos reconocibles','Une plataforma y ethical hacking','Alianzas con AWS y FinteChile'],
  weaknesses=['Incidente propio sin cierre visible','Sin publicaciones en LinkedIn hace dos meses','Promesa “10 veces más rápido” sin respaldo','Contenido legal con fecha antigua','Instagram detenido desde 2024'],
  priority=['Publicar el cierre del incidente','Corregir la fecha de la Ley 21.719','Volver a LinkedIn con voces del equipo','Producir tres casos chilenos con cifras','Pautar un diagnóstico gratuito en Chile'])),
sources=[dict(t=f'LinkedIn: {n}',u=f'https://www.linkedin.com/company/{s}/posts/?feedView=all') for n,s in(('Hackmetrix','hackmetrix'),('Delta Protect','delta-protect'),('Calut','calut-spa'),('Strike','strike-sh'))]
 +[dict(t=f'Instagram: {n}',u=f'https://www.instagram.com/{s}/') for n,s in(('Hackmetrix','hackmetrix'),('Delta Protect','delta.protect'),('Calut','calut_io'),('Strike','strikesecurity'))]
 +[dict(t=t,u=u) for t,u in(
  ('Hackmetrix: comunicado del incidente, 16 de octubre de 2026','https://blog.hackmetrix.com/actualizacion-incidente-seguridad-hackmetrix/'),
  ('Hackmetrix: boletín de noviembre de 2026','https://hacknews.hackmetrix.com/p/azure-chile-y-puerto-de-santos-ponen-la-recuperacion-en-primer-plano-1'),
  ('Hackmetrix: sitio de Chile','https://www.hackmetrix.com/cl/'),('Hackmetrix: página ISO 27001','https://www.hackmetrix.com/cl/iso-27001/'),
  ('Hackmetrix: artículo sobre la Ley 21.719','https://blog.hackmetrix.com/ley-21-719-que-cambia-respecto-de-la-ley-19-628/'),
  ('Hackmetrix en AWS Marketplace','https://aws.amazon.com/marketplace/pp/prodview-fbkhn46db2nvg'),
  ('Delta Protect: sitio','https://www.deltaprotect.com/'),('Delta Protect en Ecosistema Startup, noviembre de 2026','https://ecosistemastartup.com/delta-protect-iso-27001-en-6-meses-para-vender-mas/'),
  ('Calut: sitio','https://calut.io/'),('Calut: página de la Ley 21.719','https://calut.io/ley21719'),('Calut: artículo “SGSI sin consultores”','https://calut.io/blog/sgsi-sin-consultores'),
  ('Strike: sitio','https://strike.sh/es'),('Strike: metodología','https://strike.sh/es/learn/methodology'),('Strike: guía de Chile','https://strike.sh/learn/cybersecurity-companies-chile'),
  ('Ley 21.663, Diario Oficial','https://www.diariooficial.interior.gob.cl/publicaciones/2024/04/08/43820/01/2475674.pdf'),
  ('Postergación de la Ley 21.719, Diario Oficial','https://www.diariooficial.interior.gob.cl/publicaciones/2026/11/23/44606/01/2907953.pdf'),
  ('ANCI: consulta del primer estándar, Diario Oficial','https://www.diariooficial.interior.gob.cl/publicaciones/2026/11/19/44603/01/2901817.pdf'),
  ('CMF: finanzas abiertas','https://www.cmfchile.cl/portal/prensa/615/w3-article-115800.html'),
  ('Encuesta LemonTech y ACEC, en ITSitio','https://www.itsitio.com/ch/seguridad/ley-de-proteccion-de-datos-se-posterga-a-octubre-de-2027-pero-el-72-de-las-empresas-no-esta-preparada/'),
  ('Biblioteca de anuncios de LinkedIn','https://www.linkedin.com/ad-library/'),('Biblioteca de anuncios de Meta','https://www.facebook.com/ads/library/'))])
v=D['diagnosticBrand']; assert sum(r['weight'] for r in v['scoreRows'])==100
v['verdict']['scoreValue']=sum(r['pts'] for r in v['scoreRows'])
if __name__=='__main__':
    for b in brands: print(b['name'],b['medianInteractions'],b['avgInteractions'])
    print('puntaje',v['verdict']['scoreValue'])
