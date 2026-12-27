G3-01. Si, fence usa el shader fence
G2-02. Si
G3-03. A
G3-04. Explica mejor
G3-05. No funciona correctsmente las texturas normales y especulares en basic
G3-06. Sin restricciones
G3-07. Si,  The wire shader requires a specific kind of mesh - each "wire" should be a vertical plane, which can be subdivided and curved like the vanilla powerlines.
It should be UV Mapped horizontally from -1 to 1 but the height of the uv mapping depends on the height of the mesh, for example - on the vanilla powerline mesh each wire is 4m high, so the UV mapping vertically goes from -2 to 2.
The vertex paint green channel must be 0. The blue channel controls the amount of sway in the wind, 0 means no sway. The red channel controls the phase of the sway.
G3-08. Conforms to terrain, used for Parklife fences. Can't be used for nodes. Can't be used in combination with segments/nodes which have other shaders. Lane props may not match the terrain conforming network depending on the AI and other settings.
G3-09. A
G3-10. No

G3-04. A
G3-11. Se refiere dentro de la network.
G3-12. A para especular y B para normal
G3-13. Es ignorado, dejar en 255
G3-14. Si se puede generalizar
G3-15. No

G3-16. La textura _c no se usa
G3-18. En difuse error, el resto es correcto.
G3-19. _d
G3-20. Si usando forma de ACI y XYS
G3-21. B, solo para las main, las Lod es A
G3-22. Piede ser diferente.
G3-23. Los mismo
G3-24. D
G3-25. Png, jpg o tga, 8 bits

Espera qie te envio despues la que falta

G3-17. Matriz de compatibilidad:
Basic: _d=S, _a=S, _n=P, _s=N, _p=S, _r=S, _c=N
Bridge: _d=S, _a=S, _n=S, _s=S, _p=S, _r=S, _c=N
Rail: _d=S, _a=S, _n=S, _s=S, _p=S, _r=S, _c=N
Wire: _d=N, _a=N, _n=N, _s=N, _p=N, _r=N, _c=N
Fence: _d=S, _a=S, _n=S, _s=S, _p=S, _r=S, _c=N

G3-26 y G3-27, no sé, el editor automaticamente le asigna un valor, no es necesario importar así las texturas.
G3-28. Si
G3-29. Si
G3-30. Igual
G3-31. Controla la aplicación de la textura de pavimento del tema, su mezcla con Diffuse
G3-32. Controla la aplicación de la textura de asfalto del tema, su mezcla con Diffuse
G3-33. D
G3-34. Controla la intensidad, el negro es ausencia de reflejo.
G3-35. -y en las network (texturas tileables), +y en props y similares
G3-36. Si, pero de manera esquematica.

G3-37. Si lo permite
G3-38. Si
G3-39. En los otros shaders (no wire) el color magenta puro deaactiva el uv stretching.
G3-40. A
G3-41. No
G3-42. No, toda la cara debe tener el mismo color
G3-43. Si
G3-44. Si
G3-45. Eso se utiliza para los props o edificos como
🟡 Amarillo (255, 255, 0) y (255, 255, 128)
· (255, 255, 0): Desactiva toda la nieve generada en el asset (tanto la de textura como la 3D).
· (255, 255, 128): Desactiva únicamente la nieve 3D, pero permite que se muestre la nieve basada en textura.
⚫ Negro
· Función: Define las áreas que serán animadas cuando se utiliza el shader AnimUV.
· Uso típico: Se usa para crear efectos de scroll o animación de texturas (por ejemplo, carteles luminosos o pantallas). Todas las demás zonas deben pintarse de blanco.
G3-46. Si
G3-47. Si
G3-48. Si

G3-49, si 2048x2048 para main y 512x512 para lod
G3-50. Si
G3-51. No, cuando se aleja la camara, la carretera desaparece.
G3-52. Si
G3-53. Si, y se puede optimizar ña carga del juego con LSM
G3-54. Si
G3-55. Solo advertencia
G3-56. Si
G3-57. No
G3-58. Si
G3-59. Se puede limitar a algunas caras.
G3-60. No es incorrecto solo que no lo genera, necesita o si colocar una textura _d
