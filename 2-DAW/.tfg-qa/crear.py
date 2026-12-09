from pathlib import Path
from docx import Document
from docx.shared import Pt,Cm,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
import hashlib
root=Path.cwd(); ref=Path('C:/Users/Test/Downloads/tfg.docx')
Path('.tfg-qa/artifact.md').write_text('Reference: '+str(ref)+'\nSHA256: '+hashlib.sha256(ref.read_bytes()).hexdigest()+'\nThree reference pages, one A4 section. Navy background, cyan Cambria body 14 pt; Merriweather cover titles. Preserve source styles and header artwork; replace body with cover, index, summary and introduction. Use 12 pt body to accommodate expanded memory, explicit page breaks. User names replace any source spellings. Date identifies this initial submission.\n',encoding='utf-8')
d=Document(ref)
for el in list(d._element.body):
 if el.tag.split('}')[-1]!='sectPr':d._element.body.remove(el)
s=d.sections[0];s.different_first_page_header_footer=True
s.top_margin=Cm(2.5);s.bottom_margin=Cm(2.3)
normal=d.styles['Normal'] if 'Normal' in d.styles else d.styles['normal']
normal.font.name='Cambria';normal.font.size=Pt(12);normal.font.color.rgb=RGBColor.from_string('64D2EE')
normal.paragraph_format.space_after=Pt(9);normal.paragraph_format.line_spacing=1.15

def p(text,size=12,bold=False,center=False):
 x=d.add_paragraph();x.alignment=WD_ALIGN_PARAGRAPH.CENTER if center else WD_ALIGN_PARAGRAPH.JUSTIFY
 x.paragraph_format.left_indent=Cm(0);x.paragraph_format.right_indent=Cm(0)
 r=x.add_run(text);r.font.name='Cambria';r.font.size=Pt(size);r.font.bold=bold;r.font.color.rgb=RGBColor.from_string('64D2EE');return x

def h(text):
 x=p(text,18,True);x.alignment=WD_ALIGN_PARAGRAPH.LEFT;x.paragraph_format.keep_with_next=True

def br():d.add_page_break()

p('TRABAJO FIN DE GRADO',24,True,True)
p('Team-Up',30,True,True)
p('Plataforma para crear proyectos\ny gestionar equipos',17,False,True)
p('CICLO FORMATIVO DE GRADO SUPERIOR\nDesarrollo de Aplicaciones Web',14,True,True)
p('Proyecto intermodular · Curso 2026-2027',12,False,True)
p('IES Miguel Hernández · Murcia',12,False,True)
p('Integrantes del equipo',13,True,True)
p('Alberto Cote\nBrian Grajeda\nNerea Sánchez\nCésar Valverde',13,False,True)
p('Profesor responsable\nFrancisco José Fernandez Manzano',12,False,True)
p('Módulos profesionales involucrados',12,True,True)
p('Desarrollo web en entorno cliente · Desarrollo web en entorno servidor · Diseño de interfaces web · Despliegue de aplicaciones web · Proyecto intermodular de desarrollo de aplicaciones web',11,False,True)
p('Fecha de presentación de esta entrega: 9 de noviembre de 2026',11,False,True)
br();h('ÍNDICE')
for t in ['1. Portada ........................................................................ 1','2. Resumen ...................................................................... 3','3. Introducción ................................................................. 4','    3.1. Contexto y justificación del proyecto ........................ 4','    3.2. Objetivos del proyecto ........................................... 5','    3.3. Alcance y limitaciones del trabajo ........................... 6']:p(t)
p('Team-Up',25,True,True)
p('Memoria del proyecto intermodular\nApartados 1, 2 y 3',14,False,True)
br();h('2. Resumen')
p('Team-Up es una propuesta de aplicación web para conectar a personas que quieren desarrollar proyectos y ofrecerles un espacio común donde formar equipos, organizar tareas y comunicarse. La plataforma está dirigida principalmente a estudiantes, personas que están iniciando su trayectoria profesional y pequeños equipos que necesitan reunir colaboradores con distintas habilidades.')
p('La idea consiste en integrar tres procesos relacionados. El primero es descubrir proyectos y encontrar participantes mediante perfiles que recojan intereses, conocimientos y disponibilidad. El segundo es organizar el trabajo con tableros, listas y tarjetas de tareas, donde se puedan indicar responsables, fechas y estados. El tercero es mantener conversaciones dentro del espacio de cada proyecto, conservando el contexto de las decisiones del equipo.')
p('El recorrido previsto comienza con el registro y la creación de un perfil. Un usuario podrá publicar una idea y describir qué tipo de colaboración necesita. Otras personas podrán consultar los proyectos y solicitar su incorporación. Una vez formado el equipo, sus miembros dispondrán de un espacio de trabajo para distribuir actividades y seguir su avance. Así se pretende reducir la información dispersa entre conversaciones, listas y herramientas independientes.')
p('El desarrollo se plantea de forma incremental. La primera versión se centrará en las cuentas de usuario, los perfiles, la publicación de proyectos, la gestión de miembros, los tableros y la comunicación por texto. Las salas de voz y vídeo de la idea inicial se consideran una ampliación, condicionada al tiempo disponible y a la viabilidad técnica. La capacitación técnica se abordará inicialmente mediante el intercambio de conocimientos y recursos entre participantes.')
p('Como resultado, se espera obtener un prototipo web funcional y documentado que permita demostrar el proceso completo de creación y gestión de un equipo. El proyecto servirá para aplicar de forma conjunta los conocimientos del ciclo de Desarrollo de Aplicaciones Web, desde el diseño de interfaces y la programación hasta la persistencia de datos, las pruebas y el despliegue.')
br();h('3. Introducción');h('3.1. Contexto y justificación del proyecto')
p('Crear un proyecto en equipo exige coordinar personas, información y actividades. Antes de comenzar, es necesario encontrar colaboradores que compartan el interés por la idea y puedan aportar los conocimientos que faltan. Durante el desarrollo, el equipo necesita repartir responsabilidades, conocer qué tareas quedan pendientes y disponer de un lugar donde resolver dudas y tomar decisiones.')
p('Estas necesidades suelen atenderse con herramientas diferentes: una red profesional para presentar el perfil, un gestor de tareas para organizar el trabajo y una aplicación de mensajería para comunicarse. Cuando la información queda repartida, el equipo tiene que trasladar datos entre servicios y buscar las decisiones en conversaciones separadas de las tareas a las que afectan. Team-Up parte de este problema de organización y propone reunir esas funciones en un mismo entorno.')
p('Nuestra propuesta toma como referencia conceptual los perfiles profesionales de LinkedIn, los tableros de Trello y los espacios de comunicación de Discord. Estas referencias permiten explicar el tipo de experiencia que buscamos, sin plantear una reproducción completa de sus servicios. El objetivo es construir una solución más acotada, centrada en acompañar a un equipo desde la publicación de una idea hasta el seguimiento de su trabajo.')
p('La justificación del proyecto es también formativa. Nos permite trabajar con distintas clases de usuarios, permisos, relaciones entre datos y acciones que deben reflejarse en la interfaz. Además, exige diseñar una navegación comprensible y comprobar que cada participante solo pueda modificar la información que le corresponde. Estas decisiones conectan los módulos del ciclo con un caso de uso común.')
p('Team-Up pretende facilitar la colaboración y el aprendizaje entre personas con perfiles complementarios. Su utilidad se evaluará mediante casos de prueba del prototipo: publicar una idea, gestionar una solicitud de participación, asignar una tarea y mantener una conversación dentro del proyecto. En esta fase se presenta la propuesta y sus objetivos; la valoración de los resultados se realizará tras la implementación y las pruebas.')
br();h('3.2. Objetivos del proyecto')
p('Objetivo general',14,True)
p('Diseñar y desarrollar un prototipo de aplicación web que integre la formación de equipos, la organización de proyectos y la comunicación entre sus miembros, con una interfaz coherente y un sistema de acceso que proteja los espacios de trabajo.')
for title,text in [
('Crear una identidad de usuario','Implementar el registro, el inicio y el cierre de sesión, junto con perfiles editables que describan habilidades, intereses y disponibilidad.'),
('Facilitar la formación de equipos','Permitir publicar y consultar proyectos, indicar necesidades de colaboración y gestionar solicitudes de incorporación con aceptación o rechazo por parte de su responsable.'),
('Organizar y seguir las tareas','Crear tableros con listas y tarjetas para describir actividades, asignar responsables y establecer plazos. Los miembros podrán actualizar el estado del trabajo según sus permisos.'),
('Mantener la comunicación del proyecto','Proporcionar conversaciones por texto vinculadas al espacio de trabajo para compartir dudas y decisiones sin perder la relación con el equipo.'),
('Diseñar una experiencia accesible y adaptable','Mantener una navegación consistente y formularios comprensibles, con una presentación que se adapte a ordenador y móvil y permita utilizar las funciones principales con teclado.'),
('Comprobar y documentar el funcionamiento','Probar los recorridos principales, validar entradas y permisos y documentar la instalación y el uso del prototipo. La demostración deberá cubrir desde la creación de una cuenta hasta la gestión de una tarea en equipo.')]:
 p(title,12,True);p(text)
br();h('3.3. Alcance y limitaciones del trabajo')
p('Alcance de la primera versión',14,True)
p('La primera versión incluirá cuentas de usuario, edición de perfiles, publicación y consulta de proyectos y gestión de solicitudes de participación. Cada proyecto tendrá un responsable con capacidad para administrar sus miembros y un espacio de trabajo al que accederán los participantes autorizados.')
p('Dentro de ese espacio se implementarán tableros, listas y tareas con descripción, responsable, fecha y estado, además de comunicación por texto. La información se almacenará de forma persistente. Se prepararán datos de prueba y una guía de instalación para reproducir la demostración del sistema.')
p('El trabajo comprenderá el análisis de necesidades, el diseño de la interfaz y de los datos, la programación, las pruebas y el despliegue de una versión de demostración. Se comprobará que una persona ajena al proyecto no pueda acceder a sus zonas privadas ni modificar las tareas de otro equipo sin autorización.')
p('Limitaciones y ampliaciones previstas',14,True)
p('El alcance estará condicionado por el calendario académico, los recursos de alojamiento y el tiempo del equipo. Se priorizará que el recorrido principal funcione de forma completa antes de añadir servicios que aumenten la complejidad de mantenimiento. El prototipo no se presentará como un servicio preparado para atender grandes volúmenes de usuarios.')
p('La voz y el vídeo se mantendrán como ampliaciones futuras, ya que requieren estudiar la transmisión multimedia, la conectividad y el consumo de recursos. También quedarán fuera de la primera versión una plataforma propia de cursos, las certificaciones, los pagos y los sistemas avanzados de recomendación automática. La capacitación se apoyará inicialmente en la colaboración y el intercambio de recursos.')
p('No se prevé integrar cuentas ni importar información de LinkedIn, Trello o Discord. Se utilizarán como referencias de interacción. La búsqueda inicial se basará en criterios definidos por el usuario, como habilidades o intereses, sin prometer emparejamientos automáticos ni resultados de contratación.')
p('La validación inicial se realizará con cuentas y proyectos de prueba. Antes de una apertura pública deberán ampliarse las pruebas de seguridad, accesibilidad y rendimiento y concretarse las condiciones de uso y tratamiento de datos. Estas limitaciones permiten mantener una propuesta realizable y dejar una base sobre la que continuar el desarrollo.')
d.core_properties.title='Team-Up · Memoria · Apartados 1, 2 y 3';d.core_properties.author='Alberto Cote, Brian Grajeda, Nerea Sánchez y César Valverde'
d.save('TFG/Team-Up_Memoria_Apartados_1_2_3.docx')
print('Documento creado')
