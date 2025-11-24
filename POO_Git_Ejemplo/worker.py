import asyncio
class Worker:
    def __init__(self, name):
        #atributo propio del objeto
        self.name = name
    async def process(self, data):
        print(f"{self.name} procesando {data}...")

        #colocamos una tarea lemta para ver la concurrencia
        #await libera al hilo mientras simula trabajar
        await asyncio.sleep(1) 
        return f"{self.name} termino: {data}"