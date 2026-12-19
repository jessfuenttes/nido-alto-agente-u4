# Nido Alto · Coordinador de entregas
Proyecto de la Unidad 4 de AI for Future Workforce. El agente interpreta solicitudes de huevo, consulta rutas y festivos y reserva la confirmación para la responsable.

## Ejecutar el piloto
1. Abre Nido_Alto_U4.ipynb en Google Colab. Guarda una copia personal.
2. Configura los secretos GEMINI_API_KEY y LANGSMITH_API_KEY y habilita su acceso en el cuaderno.
3. Prepara una hoja editable con la pestaña Zonas y los encabezados Zona, Cobertura_piloto y Dias_reparto. El piloto usa Jojutla, Mor. (lunes a viernes) y Tlatenchi, Mor. (viernes y domingo). Escribe Sí en cobertura y los nombres completos de los días separados por comas.
4. Ejecuta las celdas en orden e introduce el enlace de tu hoja cuando se solicite. Revisa la cantidad y presentación antes de introducir APROBAR para NA-102 y NA-103. Si solicita encabezados en Decisiones_NA102_NA103, usa Folio, Zona, Fecha, Paquetes, Huevos por paquete y Decisión.
5. Ejecuta la última celda e introduce RECHAZAR para DEMO-R01. Comprueba el registro en Demo_rechazo.

## Alcance de las pruebas
El cuaderno contiene pruebas de interpretación, rutas, calendario, decisión humana y tres pruebas aisladas con calendario simulado. NA-101 se ejecutó por separado en Windows y se verificó en Sheets. La traza integrada de esa corrida recibió HTTP 403. Las evidencias de ejecución se conservan en el reporte académico.
## Unidad 5 — Agente inteligente local con OpenVINO

Como continuación del proyecto de la Unidad 4, se desarrolló una versión local del agente Nido Alto mediante OpenVINO GenAI y el modelo Qwen2-0.5B-Instruct cuantizado en INT4.

### Principales avances

- Inferencia local mediante CPU.
- Funcionamiento sin conexión a internet.
- Validación determinista de pedidos.
- Mitigación de respuestas inconsistentes del modelo.
- Supervisión y aprobación humana.
- Auditoría local estructurada.
- Inventario de componentes de software SBOM mediante CycloneDX.
- Verificación de integridad mediante SHA-256.
- Pruebas de reproducibilidad en un entorno independiente.

El prototipo utiliza datos sintéticos y no realiza confirmaciones comerciales reales.

[Consultar el proyecto completo de la Unidad 5](./Unidad_5/README.md)
