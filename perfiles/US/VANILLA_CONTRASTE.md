# Contraste de donantes vanilla — US, 2026-12-02
Fuente original consultada: `/mnt/data/addons.zip`, `NetInfo_Master_v2.tsv` y `NetInfo_Lanes.tsv`. Unión exacta por PrefabName; campos HW=m_halfWidth, PW=m_pavementWidth, W=TotalWidth, lanes Position/Width/LaneType/VehicleType/SpeedLimit. No exportación masiva ni copia de fuente; solo observaciones necesarias. AI RoadAI para filas siguientes.

| Prefab | W / HW / PW (m) | Zoning | Carriles relevantes (posición X, ancho m) | Speed vehicular |
|---|---|---|---|---|
| Basic Road | 16 / 8 / 3 | True | Auto ±1.5, 3; parking ±4, 2; peatón ±7, 2 | 0.8 |
| Large Road | 32 / 16 / 5 | True | Auto ±1.5, ±4.5, ±7.5, 3; parking ±10, 2; peatón ±14, 4 | 1.2 |
| Medium Road | 32 / 16 / 4.8 | True | Auto ±4.5, ±7.5, 3; parking ±10, 2; peatón ±14, 4; None X0 ancho 6 | 1 |
| Highway | 22 / 11 / 2 | False | Auto X −4,0,4, ancho 4; lanes None ±10 ancho 2, X0 ancho 22 | 2 |
| Gravel Road | 10 / 5 / 1.875 | True | Auto ±1.5, 3; parking ±4, 2; peatón ±5.6, 0.5 | 0.6 |
| Large Road Bus | 32 / 16 / 5 | True | TransportVehicle Car ±7.5, 3; autos interiores 3 | 1.2 |
| Basic Road Tram | 16 / 8 / 3 | True | Vehicle Car, Tram ±1.5, 3 (compartidos) | 0.8 |
| Medium Road Tram | 32 / 16 / 4.8 | True | Tram ±3.1, 3; peatón central ±0.8, 1; None central 3.2 | 1 |
| Tram Track | 10 / 5 / 2 | False | Tram ±1.5, 3; peatón ±4.25, 1.5 | 0.8 |
| Bus Only Expressway Ramp | 12 / 6 / 2 | False | TransportVehicle Car X0, 4 | 1.6 |

## Hallazgos
- Basic Road: C = 10 m, límites ±5. Parking ocupa [3,5] y espejo (en C salvo frontera). Large Road: C = 22 m, parking [9,11] en C. Medium Road: C=22.4, parking [9,11] en C. Mantener donantes intactos; en nuevos diseños parking en C, regla ratificada v1.2.
- Gravel Road muestra W=10 y zoning True; sus lanes peatonales están fuera de ±HW: X=±5.6, ancho 0.5. No es prueba de error del motor: demuestra diferencia entre regla ARN y valores crudos vanilla; no “corregir” el donante. v1.3 (P14): según el usuario, W físico=10 m se comporta como W efectivo de zoning=12 m; diferencia −1 m por lado respecto al ancho efectivo, no respecto al módulo general de 8 m. El TSV no demuestra por sí solo ese comportamiento; no extrapolar otros módulos ni extender la excepción a otras familias o posiciones fuera de HW. No asumir que todo lane None es componente físico aditivo (Highway ancho 22 superpuesto).
- Vehicular urbano 3 m vanilla ≈ 10 ft (3.048 m); Highway 4 m excede 12 ft (3.6576 m). No fijar todas las carreteras a 3 o 4 m. PW de autopistas nuevas ARN = 1.5 m de grava por lado, sin modificar donante Highway PW=2. Tranvía vanilla 3 m ≈ 10 ft; bus vanilla 3 m es un dato de juego, no guía US de bus central (11 ft mínimo guía).
- `m_dlcRequired=None` en filas consultadas no demuestra que un modo de transporte esté disponible sin DLC; comprobar por separado. No se inspeccionaron mallas, AI interno ni flags de props. No economía inferida, no prueba de editor ni juego. Futuros tickets WF-05, WF-08, WF-10 y WF-18 pueden usar estas observaciones.
