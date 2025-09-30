#creando un juego de piedra papel o tijera en pyhton
import random 
#0 pierde contra 1,1 contra 2 y 2 contra 0
opciones = ["piedra",'papel','tijera']
diccionario= {
    'Victorias': 0,
    'Derrotas': 0,
    'Empates':  0,
}
def estadisticas():
    x=0
    a=0
    b=0
    if z == True:
        x += 1
        diccionario['Victorias'] += 1 
    elif s == True:
        a+= 1
        diccionario['Empates'] += 1
    elif d == True:
        b+= 1
        diccionario['Derrotas'] += 1
    
w= True 
while w == True:
    
    def eleccion_jugador(p1= int(input("""Escoje entre estas tres opciones:  
                1 Piedra
                2 Papel
                3 Tijera
                >>: """))):
    
        if p1 <= 3:
          p1 = p1-1
          return p1

    cpu= random.randint(0,2)
    n= eleccion_jugador()
    print(opciones[cpu])
    print(opciones[n])
    s= False
    d= False
    z= False
    if n == cpu:
        print('Empataste')
        s= True
    elif n != cpu:
        if n == 0 ^ cpu == 2:
            print("Ganaste!!!!")
            z= True
        elif n== 1 ^ cpu == 0:
            print("Ganaste!!!!")
            z= True
        elif n == 2 and cpu == 1:
            print("Ganaste!!!!")
            z= True
        else:
            print("Que pena, perdiste :(")
            d= True
    estadisticas()   
    while True:
        try:
         y= int(input('Quieres seguir jugando?: 1.si 2. no : '))
         print('ok')
         print(diccionario)
         break  
        except:
          print("pon 1 o 2")

    if y == 1:
        w= True
    else:
        w= False