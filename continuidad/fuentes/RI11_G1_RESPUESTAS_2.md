G1-12. A
G1-19. Si
G1-20. Si
G1-21. Surface Level: Tu definición es correcta. Es la altura de referencia que utilizan vehículos y ciudadanos para desplazarse. La documentación técnica añade que, en la práctica, el juego suele usar el "Vertical Offset" de cada carril en lugar de este valor.
· Flatten Terrain: Correcta. "Aplana el terreno alrededor de la Network". El área afectada se determina por la propiedad Half-Width de la red.
· Follow Terrain: Correcta. "Adapta la Network al nivel del terreno". La documentación precisa que coloca los nodos según el terreno al construir la carretera. Se recomienda desactivarla en redes elevadas o puentes para evitar que "ondeen" siguiendo el terreno.
· Flat Junctions: Correcta. "Fuerza intersecciones planas". La documentación añade que fuerza el área alrededor de los nodos a ser completamente plana, aunque los centros de las intersecciones ya son planos por defecto.
Lower Terrain: Tu definición es imprecisa. No "desciende el terreno hasta la parte inferior del Mesh" de forma genérica. Su función real es bajar el terreno para que quede a la altura de la base de la malla, y se utiliza principalmente en carreteras elevadas para evitar que el terreno "atraviese" la estructura.
· Clip Terrain: Tu definición es incompleta. No solo "recorta el terreno bajo la Network". Su propósito específico es crear un agujero (clipping) en el terreno debajo de la carretera, siendo útil para carreteras a nivel del suelo o ligeramente hundidas. Al igual que otras propiedades, su efectividad depende del Half-Width de la red y puede ser poco fiable en redes muy estrechas.
G1-20. Si
G1-21. Sí, técnicamente puedes marcar las tres casillas a la vez, pero es una configuración contradictoria en la práctica. Cada propiedad modifica el terreno de forma distinta y sus efectos se anulan o compiten entre sí:
· Flatten Terrain: Aplana el terreno a una altura específica.
· Lower Terrain: Baja el terreno para que quede a la altura de la base de la malla.
· Clip Terrain: Crea un agujero en el terreno debajo de la red.
Si activas las tres, el juego intenta aplicar tres operaciones incompatibles sobre la misma área, lo que suele derivar en un resultado visual corrupto (como terreno irregular, agujeros mal formados o texturas defectuosas).
G1-22. Aunque la wiki no ofrece una lista oficial de "combinaciones prohibidas", el propio diseño de las propiedades y las advertencias de la documentación permiten identificar varias combinaciones problemáticas:
· Flatten Terrain + Lower Terrain: Son contradictorias. Una busca aplanar el terreno a una altura fija, mientras que la otra lo desciende hasta la base de la malla. El resultado será un terreno inestable o con saltos bruscos.
· Flatten Terrain + Follow Terrain: También son opuestas. "Follow Terrain" adapta los nodos de la red a la forma del terreno, mientras que "Flatten Terrain" fuerza al terreno a ser plano. Usarlas juntas crea una lucha constante entre la red y el suelo.
· Lower Terrain + Clip Terrain: Pueden ser redundantes o conflictivas. "Lower Terrain" ya baja el terreno, y "Clip Terrain" crea un agujero. La documentación sugiere que "Clip Terrain" está pensado para carreteras a nivel del suelo o ligeramente hundidas, por lo que combinarlo con "Lower Terrain" (más típico de carreteras elevadas) puede generar un corte demasiado profundo o irregular.
· Follow Terrain + Flat Junctions: En intersecciones, "Flat Junctions" fuerza un área completamente plana, lo que entra en conflicto con "Follow Terrain", que intenta que la red siga la elevación del terreno. El resultado puede ser una intersección deformada o con escalones.
En resumen, aunque el editor te permita marcar varias casillas, la buena práctica es activar solo las propiedades que tengan un propósito claro y no se solapen entre sí.
G1-23. Si
G1-24. Si
