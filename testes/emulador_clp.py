"""Emulador simples de CLP Modbus/TCP para testes locais."""

import logging
import os
import random
import struct
import threading
import time

from pymodbus.datastore import ModbusSequentialDataBlock, ModbusSlaveContext, ModbusServerContext
from pymodbus.server import StartTcpServer


logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")


def criar_contexto() -> ModbusServerContext:
    """Cria um contexto Modbus com registros padrão para testes."""

    # Espaço suficiente para endereços altos utilizados nos testes
    holding = ModbusSequentialDataBlock(0, [0] * 15000)

    coils = ModbusSequentialDataBlock(0, [0] * 15000)
    discrete = ModbusSequentialDataBlock(0, [0] * 120)
    input_regs = ModbusSequentialDataBlock(0, [0] * 120)

    store = ModbusSlaveContext(
        di=discrete,
        co=coils,
        hr=holding,
        ir=input_regs,
    )

    if hasattr(store, "zero_mode"):
        store.zero_mode = True

    return ModbusServerContext(slaves={1: store}, single=False)


def float_to_registers(value: float) -> list[int]:
    packed = struct.pack(">f", value)
    high, low = struct.unpack(">HH", packed)
    return [high, low]


REAL_REGISTERS: dict[int, float] = {
    13519: 404.4,
    13521: 404.1,
    13469: 61.3,
    13989: 90.0,
    13925: 110.0,
    13471: 62.3,
    13991: 90.0,
    13927: 110.0,
    13473: 62.2,
    13993: 90.0,
    13929: 110.0,
    13455: 37.3,
    13975: 70.0,
    13911: 90.0,
    13457: 44.7,
    13977: 500.0,
}

INT_REGISTERS: dict[int, int] = {
    13407: 1800,
    13321: 360,
}

BOOLEAN_REGISTERS: dict[int, int] = {
    12321: 1,
}


def inicializar_registros(context: ModbusServerContext) -> None:
    slave = context[1]

    for address, value in REAL_REGISTERS.items():
        slave.setValues(3, address, float_to_registers(value))

    for address, value in INT_REGISTERS.items():
        slave.setValues(3, address, [value])

    for address, value in BOOLEAN_REGISTERS.items():
        slave.setValues(1, address, [value])


def atualizar_registros(context: ModbusServerContext, interval: float = 2.0) -> None:
    """Atualiza alguns registradores periodicamente para simular variações."""

    slave_id = 1
    inicializar_registros(context)
    while True:
        time.sleep(interval + random.uniform(0, 5))

        slave = context[slave_id]

        for address in (13519, 13521):
            current = REAL_REGISTERS[address]
            delta = random.uniform(-0.05, 0.05)
            new_value = max(0.0, current + delta)
            REAL_REGISTERS[address] = new_value
            slave.setValues(3, address, float_to_registers(new_value))

        for address in (13407, 13321):
            current = INT_REGISTERS[address]
            delta = random.randint(-5, 5)
            new_value = max(0, current + delta)
            INT_REGISTERS[address] = new_value
            slave.setValues(3, address, [new_value])

        BOOLEAN_REGISTERS[12321] ^= 1
        slave.setValues(1, 12321, [BOOLEAN_REGISTERS[12321]])

        logging.debug(
            "Atualização - montante: %.2f, jusante: %.2f, potência: %s, velocidade: %s, religamento: %s",
            REAL_REGISTERS[13519],
            REAL_REGISTERS[13521],
            INT_REGISTERS[13407],
            INT_REGISTERS[13321],
            BOOLEAN_REGISTERS[12321],
        )


def iniciar_emulador(host: str, port: int) -> None:
    contexto = criar_contexto()

    worker = threading.Thread(target=atualizar_registros, args=(contexto,), daemon=True)
    worker.start()

    logging.info("Iniciando emulador Modbus em %s:%s", host, port)
    StartTcpServer(contexto, address=(host, port))


if __name__ == "__main__":
    host = os.environ.get("EMULATOR_HOST", "0.0.0.0")
    port = int(os.environ.get("EMULATOR_PORT", "502"))

    try:
        iniciar_emulador(host, port)
    except PermissionError:
        logging.error(
            "Permissão negada para escutar na porta %s. Execute como administrador ou defina EMULATOR_PORT.",
            port,
        )
    except OSError as exc:
        logging.error("Falha ao iniciar o emulador: %s", exc)

