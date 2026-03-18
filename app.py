print("hola mundo desde python!!")

#variables en python
edad=20   #entero
precio=50.5   #float
nombre="bruno diaz"   #str
bandera= True     #bool

#salida
print("Nombre: ",nombre)
print("Edad: ",edad)
print("Precio: "+str(precio))

#entrada
nombre= input("introduce tu nombre: ")
print("hola "+nombre)



num1 = input("ingresa el primer numero: ")
num2 = input("ingresa el segundo numero: ")
#conversion de str a int, str a float, str a int 
suma = int(num1)+int(num2)

print("la suma es: ",suma)


curso ="Python para iniciantes"
#metodos
print(curso.upper())
print(curso)
print(curso.lower())
print(curso.capitalize())

#busquedas
print(curso.find("h"))
print(curso.find("cia"))

#reemplazo
print(curso.replace("para","FOR"))
print(curso)

#operador 
print("FOR"in curso)
print("para"in curso)


#operadores matematicos

print(10+5)
print(10-5)
print(10*5)
print(10/4)

#division entera
print(10//4)

#modulo o residuo
print(10 % 3)

#exponente
print(2 ** 4)

x=10
x=x+5
print(x)

#opercion de asignacion compacto o aumentado
y=20
y *= 5
print(y)

#precedencia de los operadores
x=10+3*2
print(x)

#expresiones booleanas True o False
#>, >=, <, <=, == !=
x=3 > 2
print(x)

x=5==3
print(x)

x=5!=3
print(x)

#operadores logicos and,or,not
precio = 25
print(precio > 20 and precio < 30)
precio=5
print(precio > 20 or precio < 30)
print(not precio > 10)


#sentencias if
temperatura = int(input("indica la temperatura: "))
if temperatura > 22:
    print("esta haciendo calor")
else:
    print("hace frio")
    
    

if temperatura > 28:
    print("esta haciendo calor")
elif temperatura > 20:
    print("es un dia agradable")
elif temperatura > 10:
    print("hace un poco de frio")
else:
    print("hace frio, brrr")
    
print("proceso concluido")


#Bucles 
contador=12
while(contador <= 20):
    print(contador)
    contador += 1
    
i=1
while (i <= 10):
    print(i * "*")
    i+=1

#listas 
frutas = ['Manzana','Fresa','naranjas','pera','maracuya']
print(frutas)
print(frutas[2])
#reversa
print(frutas[-2])
#rngo
print(frutas[1:3]) #no cuenta el ultimo


# metodos de listas
numeros =[1,2,3,4,5]

#adicionar elementos a una lista
numeros.append(6)
print(numeros)

#incluir un elemento en una p[osicion determinada]
numeros.insert(0,-1)
print(numeros)

numeros.insert(1,0)
print(numeros)


#elimina elementos en su primera aparicion
numeros.remove(0)
print(numeros)

#verificar si un elemneto se encuentra en una lista
print(5 in numeros)

#tamano de la lista 'cantidad'
print(len(numeros))

#elimina el contenido de la lista
numeros.clear()
print(numeros)

#objeto range

numeros = range(5)
print(numeros)

for item in numeros:
    print(item)
    
for item in range(5,10):
    print(item)
    
for item in range(10,20,2):
    print(item)

#tuplas (inmutables) que no se cambian

numeros=(1,2,5,4,5,6)
#imprimiendo un elemento
print(numeros[3])
#busqueda ocurrencia
print(numeros.count(5))

print(numeros.index(5))


#diccionarios -> almacena a pares de clave-valor
mi_diccionario={'nombre':'Ednovi gutierrez','edad':23,'ciudad':'La Paz'}
print(mi_diccionario)

#acceder a un valor
print(mi_diccionario['nombre'])
print(mi_diccionario['ciudad'])

#agregar un elemnto al diccionario
mi_diccionario['profesion']='Ingeniero'
print(mi_diccionario)

#eliminar un elemento
del mi_diccionario['ciudad']
print(mi_diccionario)

#obtener claves del diccionario
print(mi_diccionario.keys())

#obtener solamente los valores del diccionario
print(mi_diccionario.values())

#verificar si una clave existe
if 'ciudad' in mi_diccionario:
    print("clave encontrada")
else:
    print("clave no encontrada")
    
#recorrido de un diccionario
for clave, valor in mi_diccionario.items():
    print("clave: ",clave," valor: ",valor)


#funciones - son blloques de codigo que realiza una trea especifica y que son reutilizables

#funcion sin parametros ni devolucion de valores
def saludar():
    print("hola bienvenidos al curso de python")

#funcion con parametros
def saludo(nombre):
    print("hola "+nombre+" bienvenido a clases")
    
#funcion que devuelve valores
def suma(a,b):
    return a + b

#estabalecer valores por defecto para los parametros de una funcion
def bienvenida(nombre="estudiante"):
    print("bienvenido ",nombre)
    
#funcion con argumentos variados
def sumador(*args):
    return sum(args)
    
        
#llamar a la funcion
print(sumador(1,2,3,4,5))
print(sumador(4,5,6))