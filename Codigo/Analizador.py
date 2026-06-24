from collections import Counter

class AnalizadorCalificaciones:
    
    @staticmethod
    def validar_lista(calificaciones):
        if not calificaciones:
            raise ValueError("La lista de calificaciones no puede estar vacia")
        for c in calificaciones:
            if c < 0 or c > 100:
                raise ValueError("Calificacion fuera de rango (debe estar entre 0 y 100)")

    @classmethod
    def promedio(cls, calificaciones) -> float:
        cls.validar_lista(calificaciones)
        return round(sum(calificaciones) / len(calificaciones), 2)

    @classmethod
    def mediana(cls, calificaciones) -> float:
        cls.validar_lista(calificaciones)
        ordenadas = sorted(calificaciones)
        n = len(ordenadas)
        mitad = n // 2
        
        if n % 2 == 0:
            return round((ordenadas[mitad - 1] + ordenadas[mitad]) / 2, 2)
        else:
            return round(ordenadas[mitad], 2)

    @classmethod
    def moda(cls, calificaciones) -> float:
        cls.validar_lista(calificaciones)
        frecuencias = Counter(calificaciones)
        max_frecuencia = max(frecuencias.values())
        modas = [num for num, frec in frecuencias.items() if frec == max_frecuencia]
        return round(modas[0], 2)

    @classmethod
    def aprobados(cls, calificaciones, minimo=70):
        cls.validar_lista(calificaciones)
        return [c for c in calificaciones if c >= minimo]

    @classmethod
    def reprobados(cls, calificaciones, minimo=70):
        cls.validar_lista(calificaciones)
        return [c for c in calificaciones if c < minimo]

    @classmethod
    def estadisticas_completas(cls, calificaciones) -> dict:
        return {
            "promedio": cls.promedio(calificaciones),
            "mediana": cls.mediana(calificaciones),
            "moda": cls.moda(calificaciones),
            "aprobados": cls.aprobados(calificaciones),
            "reprobados": cls.reprobados(calificaciones)
        }