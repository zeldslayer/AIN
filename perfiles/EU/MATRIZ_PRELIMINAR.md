# ARN — Matriz europea preliminar ES/DE/IT v0.1
Fecha 2026-12-02. Síntesis de los perfiles locales existentes, no norma europea ni catálogo ratificado. No modifica investigaciones nacionales. Comparar únicamente contextos equivalentes; intersección de propuestas no es intersección de requisitos legales. Fuentes: [ES](../ES/INVESTIGACION_ES.md), [DE](../DE/INVESTIGACION_DE.md), [IT](../IT/INVESTIGACION_IT.md), [US](../US/INVESTIGACION_US.md).

| Componente | ES N/S/W | DE N/S/W | IT N/S/W | Candidatos compartidos ES/DE/IT |
|---|---|---|---|---|
| Residential | 2.7/3.0/3.2 | 2.7/3.0/3.2 | 2.7/3.0/3.2 | 2.7,3.0,3.2 |
| Local Street | 2.7/3.0/3.5 | 2.7/3.0/3.2 | 2.7/3.0/3.2 | 2.7,3.0 |
| Collector | 3.0/3.2/3.5 | 3.0/3.2/3.5 | 3.0/3.2/3.5 | 3.0,3.2,3.5 |
| Arterial/Avenue urbana | 3.0/3.2/3.5 | 3.0/3.2/3.5 | 3.0/3.2/3.5 | 3.0,3.2,3.5 (no D italiana estricta en 3.0) |
| Industrial | 3.2/3.5/3.7 | —/3.5/3.7 | —/3.5/3.7 | 3.5,3.7 |
| Rural Highway ordinaria | —/3.5/— | —/3.5/— RQ11 | —/3.5/— C2 | 3.5; arcenes distintos |
| Autopista 2+2 | —/3.5/— | —/3.7/— | —/3.7/— | Ninguno triple, 3.7 DE/IT |
| Rampa 1 carril | —/4.0/— | —/4.5/— Q1 | —/4.0/— | 4.0 ES/IT; DE Q1 4.5 distinto |
| Rampa 2 carriles | —/3.5/— | —/3.5/— | —/3.5/— | 3.5 (DE pendiente) |
| Acera residencial útil | 1.8/2.0/2.5 | 1.8/2.2/2.5 | 1.5/2.0/2.5 | 2.5 |
| Parking paralelo | 2.0/2.2/2.5 | 2.0/2.1/2.3 | 2.0/2.2/2.5 | 2.0; 2.2/2.5 ES/IT |
| PW autopista | 1.5 fijo | 1.5 fijo | 1.5 fijo | 1.5 grava (decisión ARN) |
| Bus dedicado | 3.2/3.5/4.0 | 3.2/3.5/4.0 | —/3.5/4.0 | 3.5,4.0 |
| Tranvía integrado/vía | 3.0/3.5/— | 3.0/3.2/3.5 | 3.0/3.2/3.5 | 3.0,3.5 (provisional) |

No fundir carril ciclista DE marcado de Hamburgo con pista propia IT o con banda útil ES sin verificar definición de ancho; conservar variantes y desglose. Anchos de arbolado, mobiliario, césped y refugios aún P frecuentes, no normalizar por mera coincidencia.

## Ejemplo candidato compartido (no ratificado)
Residential 16 m, dos carriles 3.0, parking 2.0 por lado, acera 2.5 por lado: C=10, PW=3.0, franja lateral 0.5 por lado; X carriles ±1.5, parking ±4.0, franja ±5.25, acera ±6.75. Si IT requiere banda de borde física 0.5 por lado, C=11, PW=2.5; acera ocupa todo PW, sin franja. Ambas son geometrías diferentes; la primera es candidato europeo urbano genérico no una reproducción de F nueva con banda separada. La segunda puede ser compartida si otras regiones admiten la misma banda, no asumirlo. Comparar con US: 3.0 residencial común a cuatro perfiles, pero parking y marcas pueden diferir; no deducir identidad de asset por ancho de lane.

## Comparación de autopistas 2+2
| Perfil | Carriles | Mediana neta | Arcenes interiores | Exterior por lado | PW | W ejemplo |
|---|---:|---:|---:|---:|---:|---:|
| US ejemplo compacto | 3.6 | 1.2 | 1.2 | 3.0 | 1.5 | 27.0 |
| ES ejemplo | 3.5 | 2.0 | 1.5 | 2.5 | 1.5 | 27.0 |
| DE RQ31 | 3.7 | 4.0 | 0.7 banda | 3.0+0.7 banda | 1.5 | 30.6 |
| IT A rural | 3.7 | 2.6 | 0.7 | 3.0 | 1.5 | 27.8 |
| IT A urbana | 3.7 | 1.8 | 0.7 | 3.0 | 1.5 | 27.0 |

No son secciones idénticas aunque compartan W o carril. Identidad geométrica requiere comparación de orden/tipo/ancho de componentes, X, alturas, W/HW/PW, elevación y restricciones. Identidad funcional requiere además lanes, dirección, vehículos, speed, AI, zoning, DLC. Diferencias de marcas, señales, materiales o props pueden requerir variante visual aunque se reutilice geometría; no garantizar intercambio dinámico en juego. Propuesta de separar geometría común y configuración regional, a decidir en WF-19/WF-10; no crear IDs nuevos todavía. El siguiente perfil nacional es AU; síntesis definitiva después de siete perfiles y refinamientos necesarios.

## Nota IT v1.18 (no ratificada)
[IT §11](../IT/INVESTIGACION_IT.md): F/E y nuevas/existentes contextualizadas; no usar 0.90 accesible condicionado para todas aceras. Pista 2.50 original IT, 2.6 A deliberada, separador físico adicional; reforma 2024 corsia potencialmente mixta no equivalente a pista DE/ES. Genova proyecto restringido no estándar EU. No modificar candidatos compartidos por coincidencia dimensional.

## Adenda v1.20 DE
[DE §12](../DE/INVESTIGACION_DE.md) sustituye hipótesis de rampas y distingue RQ/ERA nacional de práctica local. No deduplicar por ancho lane; comparar sección completa, marcas y función. Q2/Q3 unidireccionales y Q4 bidireccional. Sin ratificación.

## Adenda v1.22 ES
[ES §11](../ES/INVESTIGACION_ES.md) conserva anchos vehiculares propuestos; 2.5 urbano privado en estudio Vitoria histórico candidato contextual, no nuevo N común. ES ramal único 4.0 vs DE Q1 4.5; mediana neta ES, resguardos ciclistas ES04 separados de banda; no equiparar IT 2.5 agregado ni ERA/ES holguras. Mantener identidad geométrica/funcional/visual y no ratificar.
