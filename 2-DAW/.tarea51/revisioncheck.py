import urllib.request as u,urllib.parse as p,http.cookiejar as c,uuid
base='http://localhost/ejemplos/5.1/'
def browser():return u.build_opener(u.HTTPCookieProcessor(c.CookieJar()))
def req(b,page,data=None):
 if page == 'gestuser.php' and data is not None and 'accion' in data:
  data=dict(data)
  action=data.pop('accion')
  data[{'insertar':'nuevo','modificar':'modificar','eliminar':'eliminar','volver':'volver'}[action]]=action
 r=b.open(base+page,None if data is None else p.urlencode(data).encode(),timeout=10);t=r.read().decode('utf-8');assert not any(x in t for x in ['Warning:','Fatal error:','Error de conexión']),t;return r.url,t
b=browser()
for page in ['profesor.php','gestuser.php','delegado.php','student.php']:assert req(b,page)[0].endswith('index.php')
assert req(b,'login.php',{'usuario':'PENELOPE','contraseña':'mal','rol':'PROFESOR'})[0].endswith('index.php')
url,t=req(b,'login.php',{'usuario':'PENELOPE','contraseña':'123','rol':'PROFESOR'});assert url.endswith('profesor.php') and 'GESTIÓN DE USUARIOS' in t
name='PRUEBA_'+uuid.uuid4().hex[:8]
try:
 assert 'insertado correctamente' in req(b,'gestuser.php',{'accion':'insertar','usuario':name,'password':'123','rol':'ESTUDIANTE'})[1]
 assert 'No se ha podido' in req(b,'gestuser.php',{'accion':'insertar','usuario':name,'password':'123','rol':'ESTUDIANTE'})[1]
 assert 'Para eliminar rellena solo' in req(b,'gestuser.php',{'accion':'eliminar','usuario':name,'password':'123'})[1]
 assert 'modificado correctamente' in req(b,'gestuser.php',{'accion':'modificar','usuario':name,'password':'456','rol':'DELEGADO'})[1]
 other=browser();assert req(other,'login.php',{'usuario':name,'contraseña':'456','rol':'DELEGADO'})[0].endswith('delegado.php')
 assert req(other,'gestuser.php',{'accion':'eliminar','usuario':name})[0].endswith('index.php')
 assert 'eliminado correctamente' in req(b,'gestuser.php',{'accion':'eliminar','usuario':name})[1]
finally:req(b,'gestuser.php',{'accion':'eliminar','usuario':name})
for user,password,role,page in [('ADRIAN','456','DELEGADO','delegado.php'),('ALEJANDRO','971','ESTUDIANTE','student.php')]:
 other=browser();url,t=req(other,'login.php',{'usuario':user,'contraseña':password,'rol':role});assert url.endswith(page)
 if role=='ESTUDIANTE':assert '<td>ALEJANDRO</td>' in t and '<td>PENELOPE</td>' not in t
 else:assert '<th>Contraseña</th>' not in t and '<td>PENELOPE</td>' not in t
 assert req(other,'profesor.php')[0].endswith('index.php')
assert 'Introduce el usuario' in req(b,'gestuser.php',{'accion':'insertar'})[1]
assert req(b,'gestuser.php',{'accion':'volver'})[0].endswith('index.php')
print('Correcto: los tres perfiles, protección, alta, modificación, borrado, duplicados, validación y VOLVER. Datos de prueba retirados.')
