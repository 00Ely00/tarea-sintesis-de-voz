from voz import speak

speak('Ingresa tu nota por favor')
nota=int(input())

if nota>=90 and nota<= 100:
    speak('En hora buena. Estás aprobado con una nota excelente')
elif nota>=60 and nota<=89:
    speak('Esfuerzate mas. Tu nota es regular.')
else:
    speak('Gracias por intentarlo, pero estás reprobado')

#---------------
