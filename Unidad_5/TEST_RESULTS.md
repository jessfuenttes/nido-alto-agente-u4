# Resultados observados

Tres corridas, nueve registros sintéticos. Segunda corrida reportada sin Wi-Fi.

| Corrida | Folio | Estado | Decisión | Inferencia (s) |
|---|---|---|---|---:|
| 1 | NA-101 | confirmada_simulada | APROBAR | 0.99 |
| 1 | NA-104 | revision_manual | — | 1.416 |
| 1 | NA-105 | sin_reparto | — | 0.465 |
| 2 | NA-101 | rechazada_simulada | RECHAZAR | 0.954 |
| 2 | NA-104 | revision_manual | — | 1.457 |
| 2 | NA-105 | sin_reparto | — | 0.465 |
| 3 | NA-101 | confirmada_simulada | APROBAR | 0.994 |
| 3 | NA-104 | revision_manual | — | 1.679 |
| 3 | NA-105 | sin_reparto | — | 0.494 |

Promedio de las nueve inferencias: 0.990 s. Promedio segunda corrida: 0.959 s. No incluye carga ni espera humana. NA-104 produjo una lista no sustentada; el control evitó confirmarla. NA-105 fue bloqueado por día sin reparto. No se probaron todos los caminos del código, ataques adversariales ni instalación limpia. La evidencia original está en evidencias/auditoria_u5.jsonl.
