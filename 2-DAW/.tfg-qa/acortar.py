from docx import Document
from docx.shared import Pt,Cm,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from copy import deepcopy
from pathlib import Path
ref='C:/Users/Test/Downloads/tfg.docx'
d=Document(ref)
cover=d.paragraphs[:27]
for el in list(d._element.body):
 if el.tag.split('}')[-1]!='sectPr' and el not in [p._p for p in cover]:d._element.body.remove(el)
def replace(p,text):
 runs=[r for r in p.runs if r.text]
 if runs:
  runs[0].text=text
  for r in runs[1:]:r.text=''
 else:p.add_run(text)
replace(cover[1],'Team-Up')
replace(cover[25],'Profesor responsable: Francisco José Fernandez Manzano')
replace(cover[26],'9 de noviembre de 2026 · Murcia · IES Miguel Hernández')
# Mantener los fondos, imágenes, márgenes y portada del documento original.
style=d.styles['normal'];style.font.name='Cambria';style.font.size=Pt(13);style.font.color.rgb=RGBColor.from_string('64D2EE')
style.paragraph_format.space_after=Pt(9);style.paragraph_format.line_spacing=1.1

def para(text,size=13,bold=False,center=False):
 p=d.add_paragraph(style='normal');p.alignment=WD_ALIGN_PARAGRAPH.CENTER if center else WD_ALIGN_PARAGRAPH.LEFT
 f=p.paragraph_format;f.left_indent=Cm(0);f.right_indent=Cm(0);f.first_line_indent=Cm(0);f.space_before=Pt(0);f.space_after=Pt(10);f.keep_with_next=False
 r=p.add_run(text);r.font.name='Cambria';r.font.size=Pt(size);r.bold=bold;r.font.color.rgb=RGBColor.from_string('64D2EE')
 return p

def heading(text):
 p=para(text,17,True);p.paragraph_format.keep_with_next=True
 return p
p=heading('2. Resumen');p.paragraph_format.page_break_before=True
para('Team-Up',25,True,True)
para('Plataforma para crear proyectos y gestionar equipos',14,False,True)
para('Team-Up es una plataforma web que queremos desarrollar para reunir en un mismo lugar la búsqueda de colaboradores, la organización de tareas y la comunicación de un equipo. Está dirigida a estudiantes y personas con ideas que necesitan encontrar compañeros con habilidades e intereses complementarios.')
para('Los usuarios podrán crear un perfil profesional, publicar propuestas y solicitar su incorporación a proyectos. Una vez formado el equipo, dispondrán de tableros con listas y tarjetas para asignar responsables, fijar plazos y seguir el trabajo. También se plantean canales de chat y salas de voz y vídeo para facilitar la colaboración y las reuniones.')
para('La propuesta toma como referencia los perfiles de LinkedIn, los tableros de Trello y la comunicación de Discord. Su finalidad es evitar que la información quede repartida entre varias herramientas y facilitar que el equipo se forme, se organice y trabaje desde un espacio común.')
para('Integrantes',13,True)
para('Alberto Cote, Brian Grajeda, Nerea Sánchez y César Valverde.')
para('Ciclo y módulos involucrados',13,True)
para('Grado Superior en Desarrollo de Aplicaciones Web. El proyecto reúne contenidos de Desarrollo web en entorno cliente, Desarrollo web en entorno servidor, Diseño de interfaces web y Despliegue de aplicaciones web, dentro del módulo de Proyecto intermodular.',12)
p=heading('3. Introducción');p.paragraph_format.page_break_before=True
heading('3.1. Contexto y justificación del proyecto')
para('Para poner en marcha una idea no basta con tener conocimientos técnicos: también hay que encontrar colaboradores, repartir tareas y mantener la comunicación. Utilizar varias aplicaciones para estas funciones puede hacer que las decisiones y los avances queden dispersos.')
para('Con Team-Up proponemos unificar ese proceso. Queremos que una persona pueda presentar su idea, encontrar un equipo y organizar su desarrollo sin tener que cambiar continuamente de herramienta. Además, este proyecto nos permitirá aplicar de forma conjunta lo aprendido durante el ciclo.')
heading('3.2. Objetivos del proyecto')
para('El objetivo general es desarrollar una plataforma web que facilite la creación y la gestión de equipos de trabajo. Sus objetivos específicos son:')
for t in ['Crear perfiles que muestren habilidades, intereses y proyectos.','Publicar ideas y gestionar las solicitudes de participación.','Organizar tareas con tableros, responsables, plazos y estados.','Facilitar la comunicación del equipo mediante espacios compartidos.','Diseñar una interfaz clara y adaptable a móvil y ordenador.']:
 para('• '+t,12)
heading('3.3. Alcance y limitaciones del trabajo')
para('La primera versión se centrará en el registro e inicio de sesión, los perfiles, la publicación de proyectos, la gestión de miembros, los tableros de tareas y el chat por texto. Se preparará un prototipo que permita demostrar el recorrido desde la creación de una idea hasta la organización del equipo.')
para('El alcance dependerá del tiempo disponible y de los recursos de alojamiento. La voz y el vídeo se incorporarán si su desarrollo resulta viable; en caso contrario, quedarán como ampliaciones. No se pretende reproducir todas las funciones de LinkedIn, Trello o Discord ni ofrecer inicialmente un servicio preparado para grandes cantidades de usuarios.')
d.core_properties.title='Team-Up · Memoria · Apartados 1, 2 y 3'
d.core_properties.author='Alberto Cote, Brian Grajeda, Nerea Sánchez y César Valverde'
d.save('TFG/Team-Up_Memoria_Apartados_1_2_3.docx')
print('Versión breve guardada con la portada original.')
