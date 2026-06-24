# Features/Analizador.feature
Feature: Analizador de Calificaciones
  Como profesor de la universidad
  Quiero un analizador de calificaciones automatizado
  Para obtener métricas precisas y listas de alumnos aprobados y reprobados

  Scenario Outline: Calcular estadísticas con listas válidas
    Given que tengo el listado de calificaciones <listado>
    When solicito procesar las estadisticas
    Then el promedio debe ser <promedio>
    And la mediana debe ser <mediana>
    And la moda debe ser <moda>

    Examples:
      | listado             | promedio | mediana | moda |
      | 80                  | 80.0     | 80.0    | 80.0 |
      | 70,80,90            | 80.0     | 80.0    | 70.0 |
      | 10,20,30,40         | 25.0     | 25.0    | 10.0 |
      | 90,90,80,70,80,90   | 83.33    | 85.0    | 90.0 |
      | 60.5,70.5,80.0      | 70.33    | 70.5    | 60.5 |

  Scenario: Filtrar aprobados y reprobados con límite por defecto
    Given que tengo el listado de calificaciones 50,60,70,80,90
    When solicito filtrar por estado de aprobacion con minimo 70
    Then la lista de aprobados debe contener 70,80,90
    And la lista de reprobados debe contener 50,60

  Scenario: Lista vacia genera error
    Given que tengo el listado de calificaciones vacio
    When solicito procesar las estadisticas
    Then se debe lanzar un error que diga "La lista de calificaciones no puede estar vacia"

  Scenario: Calificaciones mayores a 100 generan error
    Given que tengo el listado de calificaciones 85,105,90
    When solicito procesar las estadisticas
    Then se debe lanzar un error que diga "Calificacion fuera de rango (debe estar entre 0 y 100)"

  Scenario: Calificaciones menores a 0 generan error
    Given que tengo el listado de calificaciones 70,-5,90
    When solicito procesar las estadisticas
    Then se debe lanzar un error que diga "Calificacion fuera de rango (debe estar entre 0 y 100)"