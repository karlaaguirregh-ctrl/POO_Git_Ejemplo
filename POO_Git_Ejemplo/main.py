import asyncio 
from worker import Worker
async def main():
    w1 = Worker("Worker-1")
    w2 = Worker("Worker-2")

    tarea1 = w1.process("Tarea A")
    tarea2 = w2.process("Tarea B")
    #ejecutamos ambas tareas
    resultados = await asyncio.gather(tarea1,tarea2)
    print(resultados)
asyncio.run(main())