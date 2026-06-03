from django.shortcuts import render

def inicio(request):

    resultado = ''
    numeros = []
    mensaje = ''

    if request.method == 'POST':

        numeros_texto = request.POST.get('numeros')

        opcion = request.POST.get('opcion')

        lista = numeros_texto.split(',')

        numeros = list(map(int, lista))

        if opcion == 'suma':
            resultado = sum(numeros)
            mensaje = 'Resultado de la suma'

        elif opcion == 'promedio':
            resultado = sum(numeros) / len(numeros)
            mensaje = 'Resultado del promedio'

        elif opcion == 'mayor':
            resultado = max(numeros)
            mensaje = 'Número mayor'

        elif opcion == 'menor':
            resultado = min(numeros)
            mensaje = 'Número menor'

        elif opcion == 'pares':
            resultado = list(filter(lambda x: x % 2 == 0, numeros))
            mensaje = 'Números pares'

        elif opcion == 'impares':
            resultado = list(filter(lambda x: x % 2 != 0, numeros))
            mensaje = 'Números impares'

        elif opcion == 'cuadrados':
            resultado = list(map(lambda x: x ** 2, numeros))
            mensaje = 'Números al cuadrado'

        elif opcion == 'mayores_10':
            resultado = list(filter(lambda x: x > 10, numeros))
            mensaje = 'Números mayores a 10'

    return render(request, 'index.html', {
        'resultado': resultado,
        'numeros': numeros,
        'mensaje': mensaje
    })