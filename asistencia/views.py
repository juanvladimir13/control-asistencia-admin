from datetime import datetime, date, timedelta

from django.http import JsonResponse
from django.core.serializers import serialize
from django.db import connection

from .models import Persona, PlanillaDetalle, Planilla


def dictfetchall(cursor):
    columns = [col[0] for col in cursor.description]
    return [
        dict(zip(columns, row))
        for row in cursor.fetchall()
    ]


def planillas(request):
    queryset = Planilla.objects.all().order_by('-fecha')
    data = serialize('json', queryset)
    return JsonResponse(data, safe=False, status=200)


def marcar_asistencia(request):
    planilla_id = request.GET.get('planilla_id')
    rfid = request.GET.get('rfid')
    tipo = request.GET.get('tipo')

    try:
        persona = Persona.objects.get(rfid=rfid)
        planilla = Planilla.objects.get(id=planilla_id)
    except Exception:
        persona = None
        planilla = None

    if persona and planilla:
        persona_id = persona.id
        updated_count = False

        if planilla.fecha != date.today():
            return JsonResponse({'error': 'not update', }, status=401)

        if tipo == 'I' and (datetime.now().time() >= planilla.hora_salida):
            return JsonResponse({'error': 'not update', }, status=401)

        planilla_detalle = PlanillaDetalle.objects.get(planilla_id=planilla_id, persona_id=persona_id)
        if tipo == 'I' and planilla_detalle and planilla_detalle.hora_ingreso is None:
            hora_tolerancia = datetime.combine(datetime.today(), planilla.hora_ingreso) + timedelta(
                minutes=planilla.min_tolerancia)

            planilla_detalle.hora_ingreso = datetime.now().time()
            planilla_detalle.estado = 'A' if datetime.now().time() > hora_tolerancia.time() else 'P'
            planilla_detalle.save()
            updated_count = True

        if tipo == 'S' and planilla_detalle and planilla_detalle.hora_salida is None:
            planilla_detalle.hora_salida = datetime.now().time()
            if planilla_detalle.hora_ingreso is None:
                planilla_detalle.estado = 'A'
            planilla_detalle.save()
            updated_count = True

        data = {
            'id': persona.id,
            'nombres': persona.nombres,
            'apellidos': persona.apellidos,
            'celular': persona.celular
        }

        if updated_count:
            return JsonResponse({'tutor': data, }, status=200)

    return JsonResponse({'error': 'not update', }, status=401)


def planilla_detalle(request):
    planilla_id = request.GET.get('planilla_id')
    estado = request.GET.get('estado')
    query = 'select pd.id, t.nombres, t.apellidos, t.celular, pd.estado, pd.hora_ingreso, pd.hora_salida, pe.motivo '
    query += 'from planilla_detalle pd inner join planilla p on '
    query += 'pd.planilla_id = p.id inner join persona t on '
    query += 'pd.persona_id=t.id left join permiso pe on '
    query += 'pd.permiso_id=pe.id where pd.planilla_id=%s and pd.estado=%s order by pd.hora_ingreso, t.apellidos;'

    with connection.cursor() as cursor:
        cursor.execute(query, [planilla_id, estado])
        data = dictfetchall(cursor)
        return JsonResponse(data, safe=False, status=200)
