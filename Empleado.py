# =====================================================================
# CLASE BASE (Superclase)
# =====================================================================
class Empleado:
    """Clase base que define los atributos y métodos comunes para todos los empleados."""
    
    def __init__(self, nombre, id_empleado, salario_base):
        self.nombre = nombre
        self.id_empleado = id_empleado
        self.salario_base = salario_base

    def calcular_pago(self):
        """Método base para calcular el pago, reutilizado por las subclases."""
        return self.salario_base

    def mostrar_informacion(self):
        """Muestra los datos generales del empleado."""
        return f"ID: {self.id_empleado} | Nombre: {self.nombre} | Salario Base: ${self.salario_base:.2f}"


# =====================================================================
# CLASES DERIVADAS (Subclases)
# =====================================================================

# 1. Clase derivada que extiende a 'Empleado'
class EmpleadoTiempoCompleto(Empleado):
    """Subclase que hereda de Empleado y agrega un bono fijo."""
    
    def __init__(self, nombre, id_empleado, salario_base, bono):
        # Llamada al constructor de la clase base para reutilizar atributos
        super().__init__(nombre, id_empleado, salario_base)
        # Atributo exclusivo de esta subclase
        self.bono = bono

    # Sobrescritura de método (Polimorfismo)
    def calcular_pago(self):
        """Sobrescribe el método base para sumar el bono al salario."""
        return super().calcular_pago() + self.bono

    # Método exclusivo de la subclase
    def agendar_vacaciones(self):
        """Método único de EmpleadoTiempoCompleto."""
        return f"Vacaciones programadas para el empleado de tiempo completo: {self.nombre}."


# 2. Otra clase derivada que extiende a 'Empleado'
class EmpleadoPorHoras(Empleado):
    """Subclase que hereda de Empleado y calcula el salario según las horas trabajadas."""
    
    def __init__(self, nombre, id_empleado, tarifa_hora, horas_trabajadas):
        # Inicializamos el salario_base en 0 porque se calculará por horas
        super().__init__(nombre, id_empleado, salario_base=0)
        # Atributos exclusivos de esta subclase
        self.tarifa_hora = tarifa_hora
        self.horas_trabajadas = horas_trabajadas

    # Sobrescritura completa del método
    def calcular_pago(self):
        """Sobrescribe el método base calculando el pago por horas."""
        return self.tarifa_hora * self.horas_trabajadas

    # Método exclusivo de la subclase
    def registrar_horas(self, horas):
        """Método único de EmpleadoPorHoras para actualizar la jornada."""
        self.horas_trabajadas += horas
        return f"Se han registrado {horas} horas adicionales para {self.nombre}."


# =====================================================================
# PROGRAMA PRINCIPAL (Instanciación y Pruebas)
# =====================================================================
if __name__ == "__main__":
    print("--- Probando la Herencia en el Sistema de Empleados ---\n")

    # Instanciando objetos de las subclases
    emp1 = EmpleadoTiempoCompleto("Ana Gómez", "ETC-001", 15000, 2000)
    emp2 = EmpleadoPorHoras("Carlos Ruiz", "EPH-002", 150, 40)

    # 1. Verificar reutilización de métodos de la clase base
    print(emp1.mostrar_informacion())
    print(emp2.mostrar_informacion())
    print("-" * 50)

    # 2. Verificar métodos sobrescritos (Cálculo de pagos distintos)
    print(f"Pago Total de {emp1.nombre}: ${emp1.calcular_pago():.2f}")
    print(f"Pago Total de {emp2.nombre}: ${emp2.calcular_pago():.2f}")
    print("-" * 50)

    # 3. Verificar métodos exclusivos de cada subclase
    print(emp1.agendar_vacaciones())
    print(emp2.registrar_horas(10))
    print(f"Nuevo pago de {emp2.nombre} tras horas extra: ${emp2.calcular_pago():.2f}")