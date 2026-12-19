# Arquitectura
```mermaid
flowchart TD
 A[Casos sintéticos] --> B[Qwen2 INT4 en OpenVINO CPU]
 A --> C[Extracción textual determinista]
 B --> D[Validación JSON y coincidencia]
 C --> D
 D -->|Discrepancia| E[Revisión manual]
 D -->|Coincide| F[Reglas de zona y calendario]
 F -->|No válido| G[Bloqueo o revisión]
 F -->|Válido| H[Aprobación humana]
 H --> I[Confirmación simulada, rechazo o pendiente]
 E --> J[Auditoría JSONL local]
 G --> J
 I --> J
```
El modelo propone campos; las reglas y el operador controlan la decisión. Los tres casos están definidos en el código. No existe interfaz web ni integración con inventario o pagos.
