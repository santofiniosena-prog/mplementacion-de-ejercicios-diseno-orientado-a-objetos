

class CuentaAhorros:
    def __init__(self, numero: str, titular: str, saldo_inicial: float = 0.0, fecha_apertura: str = ""):
        self.numero = numero
        self.titular = titular
        self._saldo = float(saldo_inicial)  # atributo privado por convención
        self.fecha_apertura = fecha_apertura

    def depositar(self, monto: float) -> bool:
        if monto <= 0:
            return False
        self._saldo += monto
        return True

    def retirar(self, monto: float) -> bool:
        if monto <= 0:
            return False
        if monto > self._saldo:
            return False  # no hay suficiente saldo
        self._saldo -= monto
        return True

    def consultar_saldo(self) -> float:
        return self._saldo

    def __str__(self):
        return f"Cuenta {self.numero} - Titular: {self.titular} - Saldo: {self._saldo:.2f}"


# Prueba rápida
if __name__ == "__main__":
    c = CuentaAhorros("00012345", "María Pérez", 100.0, "2025-01-01")
    print(c)
    print("Depositar 50:", c.depositar(50))
    print("Saldo:", c.consultar_saldo())
    print("Retirar 200 (no debería):", c.retirar(200))
    print("Retirar 120:", c.retirar(120))
    print("Saldo final:", c.consultar_saldo())
