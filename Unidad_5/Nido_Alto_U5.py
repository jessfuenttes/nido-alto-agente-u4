import json, re, time, unicodedata
from pathlib import Path
from datetime import date, datetime
from uuid import uuid4
import openvino_genai as ov
BASE=Path(__file__).resolve().parent
RUTAS={'Jojutla':(0,1,2,3,4),'Tlatenchi':(4,6)}
# Calendario sintético limitado a las fechas de demostración, no calendario oficial.
CAL={'2027-01-12':False,'2027-01-15':False,'2027-01-17':False,'2027-01-01':True}
CASOS=[('NA-101','Jojutla','2027-01-12','Quiero dos cartones de 30 huevos.'),('NA-104','Jojutla','2027-01-12','Me gustaría pedir dos cajas.'),('NA-105','Jojutla','2027-01-16','Quiero un paquete de 12 huevos para el sábado.')]
def normal(s):
    return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c))
def evidencia(texto):
    s=normal(texto); nums={'un':1,'una':1,'uno':1,'dos':2,'tres':3,'cuatro':4,'cinco':5}
    m=re.search(r'\b(\d+|un|una|uno|dos|tres|cuatro|cinco)\s+(?:carton(?:es)?|cajas?|paquetes?)\b',s)
    n=nums.get(m[1],int(m[1]) if m[1].isdigit() else None) if m else None
    p=re.search(r'\bde\s+(12|30|180|360)\b',s)
    return n,int(p[1]) if p else None

def main():
    print('NIDO ALTO | U5 | OpenVINO INT4 | CPU | Datos sintéticos')
    t=time.perf_counter(); pipe=ov.LLMPipeline(str(BASE/'modelos/qwen2-int4'),'CPU'); print('Carga:',round(time.perf_counter()-t,2),'s')
    for folio,zona,fecha,texto in CASOS:
        print('\n',folio,zona,fecha,texto,sep=' | ')
        prompt='<|im_start|>system\nExtrae cantidad_paquetes y huevos_por_paquete como JSON. Usa null si falta un dato. Presentaciones: 12, 30, 180, 360. No inventes datos. Ejemplo: dos cajas de 30 huevos -> {"cantidad_paquetes":2,"huevos_por_paquete":30}.<|im_end|>\n<|im_start|>user\n'+texto+'<|im_end|>\n<|im_start|>assistant\n'
        t=time.perf_counter(); raw=str(pipe.generate(prompt,max_new_tokens=80,do_sample=False)); elapsed=round(time.perf_counter()-t,3)
        print('Salida del modelo:',raw); print('Inferencia:',elapsed,'s')
        n,p=evidencia(texto); estado='revision_manual'; mensaje='Salida del modelo no verificable.'; decision=None
        try:
            obj=json.loads(re.search(r'\{[^{}]*\}',raw).group()); a,b=obj['cantidad_paquetes'],obj['huevos_por_paquete']
            if any(v is not None and type(v) is not int for v in (a,b)) or (a,b)!=(n,p): raise ValueError('Extracción no coincide con evidencia textual')
            if n is None or n<=0: estado='falta_informacion'; mensaje='¿Cuántos paquetes necesitas?'
            elif p is None: estado='falta_informacion'; mensaje='¿De cuántos huevos quieres cada caja: 12, 30, 180 o 360?'
            elif zona not in RUTAS: mensaje='Zona no verificable.'
            elif date.fromisoformat(fecha).weekday() not in RUTAS[zona]: estado='sin_reparto'; mensaje='No hay reparto ese día.'
            elif fecha not in CAL: mensaje='Calendario no verificable.'
            elif CAL[fecha]: estado='sin_reparto_por_festivo'; mensaje='Festivo de prueba.'
            else:
                estado='pendiente_de_aprobacion'; mensaje=f'Propuesta: {n} paquetes de {p}, total {n*p} huevos.'; print(mensaje)
                decision=input('Responsable del piloto: APROBAR / RECHAZAR / Enter para dejar pendiente: ').strip().upper()
                if decision=='APROBAR': estado='confirmada_simulada'
                elif decision=='RECHAZAR': estado='rechazada_simulada'
        except (ValueError,KeyError,AttributeError,TypeError) as e: mensaje=f'Revisión manual: {e}'
        print('Estado:',estado,'|',mensaje)
        registro=dict(id=str(uuid4()),hora=datetime.now().isoformat(),folio=folio,zona=zona,fecha=fecha,texto=texto,salida_modelo=raw,cantidad_evidencia=n,presentacion_evidencia=p,estado=estado,decision=decision,segundos=elapsed,datos='sinteticos')
        with (BASE/'auditoria_u5.jsonl').open('a',encoding='utf-8') as f: f.write(json.dumps(registro,ensure_ascii=False)+'\n')
    print('\nAuditoría local: auditoria_u5.jsonl')
if __name__=='__main__': main()
