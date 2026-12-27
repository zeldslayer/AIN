import csv,json,re,pathlib
B=pathlib.Path('work/g3_cotejo/base'); E=B.parent/'entrega'
reg=B/'especificacion/ux/RI11_G3_REGISTRO_60.md'
rows=re.findall(r'^- G3-(\d+): (.*)$',reg.read_text(),re.M)
# O = observación compatible parcial; R = ratificación sin prueba directa; D = discrepancia delimitada; I = desconocido interno
data=[
('O','11 nombres runtime; cinco perfiles de autoría, no equivalencia exhaustiva; Fence nativo observado.','RC-065/068'),
('O','273 y 276: shaders distintos por parte; Fence 14 partes segment y ningún nodo. No prueba de selección UI.','RC-065/063'),
('D','16 diferencias Main_native/LOD (4 segmentos, 12 nodos); asignación automática no ensayada. Conservar ambos perfiles.','RC-065/088'),
('O','part_fields y properties registran campos efectivos; compartir estructura no garantiza semántica.','RC-065'),
('R','Road tiene mapas empaquetados; R5 no mide normal ni especular visual. Regla experta.','RC-068'),
('R','TrainBridge aparece en Tram; no se demuestra compatibilidad universal por tipo Network.','RC-063'),
('D','Power Line 135 cumple U±1,V±2, G=0,A=255; TramWire U±0,01,V±1. R/B varían; efecto no ensayado.','RC-071/079/081/085'),
('O','Fence 14 segmentos, sin nodos en R5; conformación y lane props no observados.','RC-063/068'),
('R','No se cambió shader; conservar recursos/reinterpretar es contrato experto.','RC-065'),
('R','AI y shader independientes; muestra no prueba ausencia de restricciones.','RC-063'),
('R','No se ensayó mezcla Fence; no confundir asociación con incompatibilidad.','RC-068'),
('R','Basic: especular ignorado, normal parcial según experto; no ensayo.','RC-068'),
('O','Power Line y TramWire muestreados A=255; que alpha sea ignorado no medido.','RC-085'),
('O','Power Line V±2; TramWire V±1 para altura aproximada 2; no inferir geometría individual por bounding box global.','RC-071'),
('O','540 materiales Electricity: _MainTex effective_null, mapas candidatos restantes no expuestos; no prueba universal de importación.','RC-063/088'),
('R','_c/_i excluidos por S16-05; R5 no mide archivos fuente. _Color propiedad no equivale a _c.','RC-074'),
('R','Matriz S/P/N ratificada; inventario de propiedades no demuestra compatibilidad de archivos ni efectos.','RC-068'),
('I','Valor efectivo y origen desconocido; defaults de autoría ratificados, sin equivalencia a unset.','RC-078/075'),
('R','_d obligatorio de autoría excepto Wire; _MainTex runtime no equivale a archivo _d.','RC-088'),
('I','R5 registra _APRMap y _XYSMap; _ACIMap no expuesto. No confirmar algoritmo ACI/XYS ni corregir nombres por equivalencia.','RC-078/075'),
('D','153 asociaciones LOD-textura rectangulares; regla cuadrada se conserva como autoría AIN, no como invariancia runtime; importación no probada.','RC-068/086'),
('O','Dimensiones efectivas variables por mapa; no prueba de importación de toda combinación.','RC-086'),
('O','Inventario Main/LOD disponible; no demuestra obligación ni mismos archivos de entrada.','RC-088'),
('R','No probado error de importación sin texturas.','RC-088'),
('R','R5 formato Unity, no formato fuente ni profundidad de archivo.','RC-063'),
('I','Canales ACI desconocidos; no reconstruir.','RC-075'),
('I','Canales XYS desconocidos; no reconstruir.','RC-075'),
('R','R5 no exporta píxeles ni alpha fuente.','RC-073/083'),
('R','Semántica blanco/negro ratificada; no ensayo.','RC-073/083'),
('R','Misma alpha en cuatro perfiles por ratificación, no prueba de render.','RC-073/083'),
('R','Mezcla pavimento ratificada; empaquetado no determina canal.','RC-068'),
('R','Mezcla asfalto ratificada; sin extracción de píxeles.','RC-068'),
('R','No se ejecutó combinación _p/_r; advertencia de autoría.','RC-068'),
('R','No se midió reflejo; contrato experto, excepción Basic.','RC-068'),
('R','Orientación normal -Y/+Y ratificada; fuera de alcance Props; no inversión automática demostrada.','RC-068/074'),
('R','Representación esquemática es requisito AIN, no funcionalidad probada.','RC-083'),
('R','Alpha gradual ratificado; no píxeles o render.','RC-073'),
('R','Gradientes _p/_r ratificados; no píxeles.','RC-068'),
('O','322691 vértices magenta RGB en muestra total; no demuestra efecto UV stretching ni aplicabilidad universal.','RC-081/085'),
('I','660 mallas con color vacío; no equivale a RGBA blanco efectivo. Blanco 255 regla de autoría.','RC-075/081'),
('O','1044 con color explícito, 660 sin color, 3 inaccesibles; Electricity 75 legibles con colores, 1 inaccesible.','RC-081'),
('R','No hay índices de triángulos; uniformidad por cara es regla de autoría, no prueba GPU.','RC-081'),
('O','Power Line Main/LOD rangos RGBA coherentes; significado por canal no ensayado.','RC-081/085'),
('O','TramWire segmento y nodo con RGBA; compartir significado es ratificación.','RC-081/085'),
('R','Props/Buildings no incluidos en NetInfo; no extrapolar ni ampliar alcance.','RC-074'),
('R','No se ensayó importación FBX.','RC-081'),
('R','Visualización canales y compatibilidad pendiente aceptación AIN.','RC-083'),
('R','No se ejecutó asignador AIN; no inferir valores ausentes.','RC-065/088'),
('O','Main máx observado 2048x2048; LOD 256x256, no se acredita umbral 512 ni máximo del motor.','RC-086'),
('D','LOD nativo rectangular existe; tamaños orientativos de autoría no describen todo runtime.','RC-086'),
('R','Todos los roles LOD presentes en muestra; no se ensayó omisión ni desaparición.','RC-088'),
('R','Obligatoriedad/opcionalidad ratificada; presencia runtime no prueba importación.','RC-088'),
('O','IDs compartidos observados; optimización LSM no medida.','RC-088'),
('R','Regla de omitir recursos opcionales; R5 no genera salidas.','RC-088'),
('R','Advertencias no bloqueantes aprobadas; aceptación funcional pendiente.','RC-068'),
('R','Advertencias aprobadas; no se implementaron diagnósticos.','RC-068/086'),
('R','R5 no observa generación desde Main.','RC-088'),
('O','Donantes Wire con Main/LOD, algunos comparten mesh; no universalizar ni inferir auto-generación.','RC-071/088'),
('R','Sin topología de caras ni ensayo visual; selectividad magenta de autoría ratificada.','RC-081/085'),
('R','No genera diffuse: ratificación; no ensayo de importación/exportación.','RC-088')]
assert len(rows)==len(data)==60
with (E/'G3_COTEJO_60.csv').open('w',encoding='utf-8-sig',newline='') as h:
 w=csv.writer(h); w.writerow(['id','contrato_ratificado','clasificacion','cotejo_y_limite','reservas_relacionadas']); w.writerows([('G3-'+i,r,*x) for (i,r),x in zip(rows,data)])
m=json.loads((B/'especificacion/ux/RI11_RES_B_G3_MATRIZ.json').read_text())['casos']
dec={
'RC-065':('PROPONER_LEVANTAR_PLANIFICACION','273:segment:0 Road y 273:segment:2 TrainBridge, misma AI/prefab; 276 mezcla RoadBridge/TrainBridge/Electricity. 16 Main/LOD distintos; 4087 materiales native/alias distintos.','Comparar perfiles y efectos en AIN-08D; mantener IDs por rol; no inferir efectos de nombre.'),
'RC-071':('PROPONER_LEVANTAR_PLANIFICACION','135:segment:0 Power Line y 273:segment:1 TramWire, Electricity; build declarado y UV/RGBA disponibles. U varía según donante.','Captura y contexto visual en AIN-08D; no tratar U ±1 como invariancia universal.'),
'RC-078':('MANTENER_D','properties: effective_null / effective_texture / not_exposed; assignment_origin unknown todas las filas.','Resolver únicamente si se requiere origen explícito/default nativo; almacenar desconocido; no inferir a partir del slot.'),
'RC-079':('PROPONER_LEVANTAR_PLANIFICACION','G3-07/13 y RI11-G3-01 corrigen de mapa a Vertex Paint: G=0, R fase, B sway, A ignorado/255 de autoría. Power Line 135 y TramWire lo apoyan estructuralmente.','Variación controlada por canal y observación al aceptar AIN-08D; conservar texto histórico y realizar corrección trazable posterior.'),
'RC-063':('PROPONER_LEVANTAR_PLANIFICACION','Asociaciones modelo/material/propiedades por rol y prefab; 273 y 276; matriz G3-17 ratificada.','Pruebas de compatibilidad contextual por nivel/recurso en AIN-19D; no generalizar inventario a importación.'),
'RC-068':('MANTENER_D','Matriz ratificada; discrepancias U Wire, LOD rectangular y Main/LOD shader; no prueba positiva/negativa contextual.','Precisar ámbito autoría vs runtime y tratar desconocidos como advertencias, no bloquear. Una única ratificación conjunta de precisiones.'),
'RC-074':('PROPONER_LEVANTAR_PLANIFICACION','SPEC S16-05 y G3-16/17: _c/_i no requeridos en Networks; R5 exclusivamente NetInfo.','Verificar que AIN-19D no diagnostica ausencia; no extrapolar Props/Buildings.'),
'RC-075':('MANTENER_D','R5 no separa default de asignación explícita; color vacío tampoco prueba blanco.','Preservar tres estados; demostrar origen/efecto solo donde sea necesario, no rellenar con defaults.'),
'RC-086':('MANTENER_D','Main 2048 máximo observado, LOD 256; 153 asociaciones LOD rectangulares. G3-49 declara máximos de autoría, no umbral motor demostrado.','Confirmar que máximos y LOD cuadrado son política de autoría/advertencia y no restricciones universales; pruebas límite en AIN-19D si fueran necesarias.'),
'RC-081':('PROPONER_LEVANTAR_PLANIFICACION','1704 mallas legibles, RGBA explícito 1044, vacío 660; 3 inaccesibles. Power Line y TramWire separados; magenta observado sin efecto medido.','Prueba contextual por perfil y rol en AIN-19E; conservar desconocido, G3-42 por cara sin inferencia GPU.'),
'RC-085':('PROPONER_LEVANTAR_PLANIFICACION','G3-07/13/39/43/44/59: semántica ratificada; R5 demuestra valores no efectos.','Variación individual RGBA por canal/perfil/rol en AIN-19E.'),
'RC-088':('PROPONER_LEVANTAR_PLANIFICACION','Inventario por rol/candidato + G3-19/23/24/51/52/54/57/58/60 ratificados. No existe salida AIN.','Manifiesto y comprobación de presencia/origen/importación en AIN-19G.'),
'RC-073':('PROPONER_LEVANTAR_PLANIFICACION','G3-28/29/30/37 ratifican alpha en Basic/Bridge/Rail/Fence; Wire no usa mapa. _AlphaMap no expuesto no implica ausencia de alpha empaquetado.','Caso contextual dos perfiles con mapas de fuente en AIN-22A; no simular desconocido.'),
'RC-083':('PROPONER_LEVANTAR_PLANIFICACION','G3-36/47 representación esquemática y G3-28–30 semántica ratificada. No captura de alpha.','Comparar representación esquemática con fuente y muestra contextual al aceptar AIN-22A.')
}
assert set(dec)==set(m)
with (E/'G3_DISPOSICION_14.csv').open('w',encoding='utf-8-sig',newline='') as h:
 w=csv.writer(h);w.writerow(['id','owner','condicion_original','estado_vigente','propuesta_no_ratificada','evidencia','obligacion_residual']);w.writerows([(k,m[k]['owner'],m[k]['condicion_original'],'D_VIGENTE',*dec[k]) for k in m])
spec=(B/'especificacion/AIN_SPEC_v1.1.md').read_text()
assert all(f'**{k} — {m[k]["owner"]}; R9 D' in spec for k in m)
print('60/60; 14/14; 14 coincidencias SPEC; propuestas', {x:sum(t[0]==x for t in dec.values()) for x in set(t[0] for t in dec.values())})
