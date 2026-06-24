import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from Codigo.Analizador import AnalizadorCalificaciones

scenarios('../Features/Analizador.feature')

@pytest.fixture
def contexto():
    class EstadoContexto:
        calificaciones = []
        resultado_estadisticas = {}
        aprobados_lista = []
        reprobados_lista = []
        error = None
    return EstadoContexto()

@given(parsers.parse('que tengo el listado de calificaciones {listado}'))
def step_recibir_lista(contexto, listado):
    # Si la palabra capturada es "vacio", no intentamos convertirla a números
    if listado.strip().lower() == 'vacio':
        contexto.calificaciones = []
    else:
        contexto.calificaciones = [float(x) for x in listado.split(',')]

@given('que tengo el listado de calificaciones vacio')
def step_lista_vacia(contexto):
    contexto.calificaciones = []

@when('solicito procesar las estadisticas')
def step_procesar_estadisticas(contexto):
    try:
        contexto.resultado_estadisticas = AnalizadorCalificaciones.estadisticas_completas(contexto.calificaciones)
    except ValueError as e:
        contexto.error = str(e)

@when(parsers.parse('solicito filtrar por estado de aprobacion con minimo {minimo}'))
def step_filtrar_aprobados(contexto, minimo):
    min_val = float(minimo)
    contexto.aprobados_lista = AnalizadorCalificaciones.aprobados(contexto.calificaciones, minimo=min_val)
    contexto.reprobados_lista = AnalizadorCalificaciones.reprobados(contexto.calificaciones, minimo=min_val)

@then(parsers.parse('el promedio debe ser {promedio}'))
def step_verificar_promedio(contexto, promedio):
    assert abs(contexto.resultado_estadisticas["promedio"] - float(promedio)) < 0.05

@then(parsers.parse('la mediana debe ser {mediana}'))
def step_verificar_mediana(contexto, mediana):
    assert contexto.resultado_estadisticas["mediana"] == float(mediana)

@then(parsers.parse('la moda debe ser {moda}'))
def step_verificar_moda(contexto, moda):
    assert contexto.resultado_estadisticas["moda"] == float(moda)

@then(parsers.parse('la lista de aprobados debe contener {resultado_aprobados}'))
def step_verificar_aprobados(contexto, resultado_aprobados):
    esperados = [float(x) for x in resultado_aprobados.split(',')]
    assert contexto.aprobados_lista == esperados

@then(parsers.parse('la lista de reprobados debe contener {resultado_reprobados}'))
def step_verificar_reprobados(contexto, resultado_reprobados):
    esperados = [float(x) for x in resultado_reprobados.split(',')]
    assert contexto.reprobados_lista == esperados

@then(parsers.parse('se debe lanzar un error que diga "{mensaje_error}"'))
def step_verificar_error(contexto, mensaje_error):
    assert contexto.error is not None
    assert mensaje_error in contexto.error