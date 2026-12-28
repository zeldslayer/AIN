# AIN-S01.1 — contrato de familias

Base exacta S01.0 `1475a60d13c725812c01c7912074b2d31f76c315` (CI 52302532514 PASS). Implementación de dominio exclusivamente; CA01: cuatro divisiones y cinco familias Network; CA05: significado y aplicabilidad contextual; CA06: consulta común sin herencia de geometría vial. Props y Decals no son familias Network.

Roads: W/HW/PW/C viales donde corresponden. Quays: HW Corner Radius; Flood Walls/Canals: HW semiancho. En esas tres auxiliares PW raw_only, W/C viales not_applicable. Fences: dimensiones unknown (D01). No equivaler desconocido a cero ni confundir PW literal con cálculo. Las reglas no almacenan valor raw todavía. No se asigna AI, shader ni variantes. `require_road_geometry` es guardia para consumidores futuros, no integrada en Ground.

TDD: cinco ciclos RED/GREEN, seis pruebas de comportamiento PASS local. Ver transcript contiguo. Regresión integral y PQA de entrada/salida se ejecutan mediante workflow del corte en Linux y Windows offscreen; resultado remoto no se presupone. Revisión de estándares: API pequeña e inmutable; pruebas observables; sin dependencias nuevas ni cambios de pruebas previas. Revisión de especificación: CA01/CA05/CA06 solo parte contractual, sin declarar aceptación final de integración UI/persistencia. No se inicia S01.2 ni AIN-04. No nueva versión ni merge.
