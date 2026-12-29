import os,shutil,glob
S='/tmp/claude-0/s/952002131875/scratchpad'; T=S+'/otra/lozada-colmenares/pack_otra_sesion'
O='/home/user/ebooks/lozada-colmenares/produccion/ene2027/out'; D='/home/user/ebooks/lozada-colmenares/produccion/dic2026/out'
M=S+'/2027'; shutil.rmtree(M,ignore_errors=True)
def mine(dst,cid):
    os.makedirs(dst+'/Estáticos PNG',exist_ok=True)
    for m in sorted(glob.glob(f'{O}/{cid}/*.mp4')):
        n=os.path.basename(m)[:-4]; shutil.copy(m,f'{dst}/{n}.mp4'); shutil.copy(f'{O}/{cid}/{n}.png',f'{dst}/Estáticos PNG/{n}.png')
def theirs(dst,folder):
    src=f'{T}/{folder}'; os.makedirs(dst+'/Estáticos PNG',exist_ok=True)
    for m in sorted(glob.glob(src+'/animado/slide-*.mp4')):
        n=os.path.basename(m)[6:-4]; shutil.copy(m,f'{dst}/{n}.mp4'); shutil.copy(f'{src}/slide-{n}.png',f'{dst}/Estáticos PNG/{n}.png')
    shutil.copy(src+'/caption.txt',dst+'/Caption.txt')
def single(dst,files):
    os.makedirs(dst,exist_ok=True)
    for a,b in files: shutil.copy(a,f'{dst}/{b}')
def empty(dst): os.makedirs(dst,exist_ok=True)
plan={
 'Diciembre/Feed':[('29 dic (martes) · Reel 12 uvas, 12 planes',single,[(D+'/Reel_12_uvas_12_planes.mp4','Reel 12 uvas 12 planes.mp4'),(T+'/diciembre/2026-12-29_reel-12-uvas-12-planes/caption.txt','Caption.txt')])],
 'Diciembre/Historias':[('31 dic (jueves) · Historia Feliz Año Nuevo',single,[(D+'/historias/Historia_Feliz_Ano_Nuevo.mp4','Historia Feliz Año Nuevo.mp4'),(D+'/historias/Historia_Feliz_Ano_Nuevo.png','Historia Feliz Año Nuevo.png')])],
 'Enero/Feed':[
  ('5 ene (martes) · Carrusel Tu pase de abordar a 2027',theirs,'enero/2027-01-05_pase-de-abordar-2027_BEIGE'),
  ('7 ene (jueves) · Carrusel El propósito que no se rinde',mine,'G1_el_proposito_que_no_se_rinde'),
  ('8 ene (viernes) · Carrusel Volvemos a clases',theirs,'enero/2027-01-16_volvemos-a-clases_FOTO'),
  ('9 ene (sábado) · Carrusel Guía del peregrino',mine,'G2_guia_del_peregrino'),
  ('11 ene (lunes) · Carrusel El bolso del peregrino',mine,'P2_bolso_del_peregrino'),
  ('14 ene (jueves) · Video Divina Pastora (vacío)',empty,None),
  ('16 ene (sábado) · Carrusel El invitado silencioso',mine,'G3_el_invitado_silencioso'),
  ('19 ene (martes) · Carrusel Serpientes y escaleras',theirs,'enero/2027-01-19_serpientes-y-escaleras_BEIGE'),
  ('22 ene (viernes) · Carrusel Propósitos 2027 que sí dependen de ti',theirs,'enero/2027-01-22_propositos-2027_FOTO'),
  ('26 ene (martes) · Carrusel Volver a la rutina',mine,'P4_volver_a_la_rutina'),
  ('28 ene (jueves) · Reel Lo que tu yo de diciembre te agradece',single,[(O+'/Reel_Lo_que_tu_yo_de_diciembre_te_agradece.mp4','Reel Lo que tu yo de diciembre te agradece.mp4')]),
  ('29 ene (viernes) · Carrusel Tu negocio volvió de vacaciones',theirs,'enero/2027-01-29_tu-negocio-volvio_FOTO')],
 'Enero/Historias':[
  ('6 ene (miércoles) · Flyer Día de Reyes',mine,'F1_dia_de_reyes'),
  ('9 al 13 ene · Story set Cuenta regresiva Divina Pastora (una por día)',mine,'S1_cuenta_regresiva_divina_pastora'),
  ("12 ene (martes) · Story set Quitter's Day",mine,'S2_quitters_day'),
  ('12 y 13 ene · Story set Tu petición camina con nosotros',mine,'S3_tu_peticion_camina_con_nosotros'),
  ('13 ene (miércoles) · Flyer Día contra la Depresión',mine,'F2_dia_lucha_contra_la_depresion'),
  ('15 ene (viernes) · Flyer Día del Maestro',mine,'F3_dia_del_maestro'),
  ('15 ene (viernes) · Story set Tiempo interior',mine,'S4_tiempo_interior'),
  ('23 ene (sábado) · Story set Quiz ¿Qué tan preparado empiezas 2027?',mine,'S5_quiz_preparado_2027'),
  ('24 ene (domingo) · Flyer Día de la Educación',mine,'F4_dia_internacional_de_la_educacion'),
  ('30 ene (sábado) · Story set Este o este barquisimetano',mine,'S6_este_o_este_barquisimetano')],
 'Febrero/Feed':[
  ('3 feb (miércoles) · Carrusel Red flags de tu póliza',theirs,'febrero/2027-02-03_red-flags-de-tu-poliza_BEIGE'),
  ("5 feb (viernes) · Carrusel Carnaval, ¿pa' dónde vas?",theirs,'febrero/2027-02-05_carnaval-pa-donde-vas_FOTO'),
  ('6 feb (sábado) · Carrusel Ciudad crepuscular',mine,'G4_ciudad_crepuscular'),
  ('11 feb (jueves) · Carrusel Te quiero, por eso',theirs,'febrero/2027-02-11_te-quiero-por-eso_FOTO'),
  ('14 feb (domingo) · Reel Amor es',single,[(T+'/febrero/2027-02-14_reel-amor-es/Reel_Amor_es_14feb.mp4','Reel Amor es (con audio).mp4'),(T+'/febrero/2027-02-14_reel-amor-es/Reel_Amor_es_14feb_sin_audio.mp4','Reel Amor es (sin audio).mp4'),(T+'/febrero/2027-02-14_reel-amor-es/caption.txt','Caption.txt')]),
  ('18 feb (jueves) · Carrusel Un día de apagón en el negocio',mine,'P3_apagon_en_el_negocio'),
  ('23 feb (martes) · Carrusel La lista de la nevera',mine,'P1_lista_de_la_nevera')],
}
for sec,items in plan.items():
    for k,(name,fn,arg) in enumerate(items,1):
        dst=f'{M}/{sec}/{k:02d} · {name}' if sec!='Sin fecha (reserva)' else f'{M}/{sec}/{name}'
        fn(dst,arg) if arg is not None else fn(dst)
import sys; sys.path.insert(0,S); from captions_final import C
done=set()
for r,ds,fs in os.walk(M):
    for k,(v,nota) in C.items():
        if r.endswith(k):
            open(r+'/Caption.txt','w').write(v); done.add(k)
            if nota: open(r+'/Notas internas.txt','w').write(nota+'\n')
print('sin caption:',set(C)-done)
bad=[p for p,_,f in os.walk(M) for x in f+[os.path.basename(p)] if '_' in x]
print('underscores:',bad[:5])
for r,ds,fs in sorted(os.walk(M)):
    if r.count('/')-M.count('/')<=2: print(r.replace(M,'2027'))
