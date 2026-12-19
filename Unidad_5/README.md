# Nido Alto — Unidad 5
Prototipo académico de gestión de pedidos de huevo libre de jaula. Evolución de U4 hacia inferencia local, validación determinista y supervisión humana. Datos, rutas y calendario sintéticos; no realiza ventas, pagos ni reservas reales.

## Instalación en Windows PowerShell
Requiere Python 3.13 de 64 bits y conexión inicial para descargar dependencias y modelo. Desde esta carpeta:
```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -c "from huggingface_hub import snapshot_download; snapshot_download(repo_id='OpenVINO/Qwen2-0.5B-Instruct-int4-ov', local_dir='modelos/qwen2-int4')"
Get-FileHash .\modelos\qwen2-int4\openvino_model.bin -Algorithm SHA256
```
Compare la huella con `integridad_modelo.txt`. Si difiere, detenga la prueba y revise la revisión del modelo descargado. No se registró el commit exacto del modelo original; la descarga futura puede cambiar.

## Ejecución
Desconecte internet tras la instalación y ejecute:
```powershell
.\.venv\Scripts\python.exe .\Nido_Alto_U5.py
```
Escriba APROBAR o RECHAZAR cuando se solicite. Enter deja pendiente. Repita para demostrar ambas decisiones. Consulte auditoría:
```powershell
Get-Content .\auditoria_u5.jsonl -Encoding UTF8 | ForEach-Object { $_ | ConvertFrom-Json } | Format-Table folio,estado,decision,segundos -AutoSize
```
La auditoría nueva se genera junto al script; la evidencia histórica está en evidencias/. No se sobrescribe U4.

## Documentación
- [Arquitectura](ARCHITECTURE.md)
- [Hardware](HARDWARE_PLAN.md)
- [Soberanía](SOVEREIGNTY.md)
- [Seguridad](SECURITY_POLICY.md)
- [Riesgos](RISK_MATRIX.md)
- [Pruebas](TEST_RESULTS.md)

Siguiente fase: interfaz para clientes, inventario y calendario reales, autenticación y pruebas ampliadas. La instalación limpia aún debe verificarse.
