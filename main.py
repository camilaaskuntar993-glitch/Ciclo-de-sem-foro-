# main.py -- put your code here!
from time import sleep, sleep_ms
from machine import Pin, mem32, ADC, TouchPad

#configuracion semaforo 

GPIO_OUT_REG = 0x3FF44004

# bloque A semáforos 1 y 2

#semaforo  1
ledrojo1 = Pin(22, Pin.OUT)
ledamarillo1 = Pin(21, Pin.OUT)
ledverde1 = Pin(18, Pin.OUT)

#semaforo 2
ledrojo2 = Pin(19, Pin.OUT)
ledamarillo2 = Pin(23, Pin.OUT) 
ledverde2 = Pin(5, Pin.OUT)

# bloque B semáforos 3 y 4

#semaforo 3
ledrojo3 = Pin(13, Pin.OUT)
ledamarillo3 = Pin(12, Pin.OUT)
ledverde3 = Pin(14, Pin.OUT)

#semaforo 4
ledrojo4 = Pin(27, Pin.OUT)
ledamarillo4 = Pin(16, Pin.OUT)
ledverde4 = Pin(17, Pin.OUT)

# semáforos peatonales 

# peatonal 1 bloque A
ledrojoP1 = Pin(25, Pin.OUT)
ledverdeP1 = Pin(26, Pin.OUT)

# peatonal 2 bloque B
ledrojoP2 = Pin(2, Pin.OUT) 
ledverdeP2 = Pin(0, Pin.OUT)

btn_p1=Pin(4, Pin.IN, Pin.PULL_UP)  # Botón peatonal 1 bloque A
btn_p2=Pin(36, Pin.IN, Pin.PULL_UP)  # Botón peatonal 2 bloque B
btn_cardiaco=Pin(39, Pin.IN) # sin pull_up interno porque, el pin 39 no lo tiene

# CONFIGURACION DEL PULSO CARDIACO 
touch = TouchPad(Pin(32))  # Pin táctil para el sensor de pulso cardiaco 
buzzer = Pin(15, Pin.OUT)  # Buzzer para señal del pulso cardiaco
led_pulso= Pin(0, Pin.OUT)  # LED indicador de pulso cardiaco
banderapulsocardiaco=0
banderaPverde=0
banderapeaton1=0
banderapeaton2=0

def boton_p1(Pin):  #interrupcion boton peatonal 1
    global banderapeaton1
    banderapeaton1= 1
    print("peatonal 1 solicito paso")
    
def boton_p2(Pin):  #interrupcion boton peatonal 2
    global banderapeaton2
    banderapeaton2= 1
    print("peatonal 2 solicito paso")

def parpadearverde(Pin):  #interrupcion de banderaPverde
    global banderaPverde
    banderaPverde=1
    print("parpadeo verde activado")    
    sleep_ms(5000)  # parpadea por 5 segundos

def banderapulsocardiaco_func(pin):
    global banderapulsocardiaco
    banderapulsocardiaco = not banderapulsocardiaco
    print("banderapulsocardiaco:", banderapulsocardiaco)

#interrupciones
btn_cardiaco=Pin(39, Pin.IN, Pin.PULL_DOWN) # sin pull_up interno porque, el pin 39 no lo tiene
buzercardiaco=Pin(33, Pin.IN, Pin.PULL_DOWN)  # Buzzer para señal del pulso cardiaco
btn_cardiaco.irq(trigger=Pin.IRQ_RISING, handler=parpadearverde)  # Interrupción para botón pulso cardiaco

btn_p1.irq(trigger=Pin.IRQ_FALLING, handler=boton_p1)  # Interrupción para botón peatonal 1
btn_p2.irq(trigger=Pin.IRQ_FALLING, handler=boton_p2)  # Interrupción para botón peatonal 2
btn_cardiaco.irq(trigger=Pin.IRQ_FALLING, handler=banderapulsocardiaco_func)  # Interrupción para botón pulso cardiaco


# ADC PARA CAMBIO DE TIEMPOS (POTENCIOMETRO)
pot=ADC(34)  # Pin analógico donde está conectado el potenciómetro
pot.atten(ADC.ATTN_11DB) # 0-3.6V, 11dB attenuation (150mV - 2450mV), EVITA QUEMAR ESP32
pot.width(ADC.WIDTH_12BIT)  # Resolución de 12 bits (0-4095)

while True: 
     valor_pot= pot.read()  # Lee el valor del potenciómetro
     print(valor_pot)  # Muestra el valor leído (0-4095)

# bloque A y B semáforos 1,2,3 y 4

     mem32[GPIO_OUT_REG] =0B1010000001000010000000100100 # SEMAFOROS 1 Y 2 EN VERDE, SEMAFOROS 3 Y 4 EN ROJO, PEATONAL EN ROJO 
     sleep_ms(valor_pot+2000)
       #PARPADEA VERDE VEHICULAR SEMAFORO 1
     mem32[GPIO_OUT_REG] =0B1010000001000010000000100100 # VERDE SEMAFOROS 1 Y 2, SEMAFOROS 3 Y 4 EN ROJO, PEATONAL EN ROJO
     sleep_ms(valor_pot+500)
     mem32[GPIO_OUT_REG] =0B1010000000000010000000100100 # APAGA SEMAFORO 1
     sleep_ms(valor_pot+500)
    
     mem32[GPIO_OUT_REG] =0B1010001000000010000000100100 # AMARILLO SEMAFORO 1 
     sleep_ms(valor_pot+1000)
     mem32[GPIO_OUT_REG] =0B0010010000100010000000100100 # ROJO SEMAFORO 1 Y SEMAFORO 4 EN VERDE
     sleep_ms(valor_pot+2000)
        #PARPADEA VERDE VEHICULAR 2
     mem32[GPIO_OUT_REG] =0B0010010000100010000000100100 # ROJO SEMAFORO 1 Y SEMAFORO 4 EN VERDE
     sleep_ms(valor_pot+500)
     mem32[GPIO_OUT_REG] =0B0010010000100010000000000100 # APAGA SEMAFORO 2
     sleep_ms(valor_pot+500)

        
     mem32[GPIO_OUT_REG] =0B0010110000100010000000000100 # AMARILLO SEMAFORO 2
     sleep_ms(valor_pot+1000)
     mem32[GPIO_OUT_REG] =0B0010010010100100000000000100 # ROJO SEMAFORO 2 Y SEMAFOROS 3 EN VERDE
     sleep_ms(valor_pot+1000)
     mem32[GPIO_OUT_REG] =0B0010010010100100000000000100 # ROJO SEMAFORO 2 Y SEMAFOROS 3 EN VERDE
     sleep_ms(valor_pot+1000)
     mem32[GPIO_OUT_REG] =0B0010010010100100000000000100 # ROJO SEMAFORO 2 Y SEMAFOROS 3 EN VERDE
     sleep_ms(valor_pot+1000)
        #PARPADEA VERDE VEHICULAR 3 y 4
     mem32[GPIO_OUT_REG] =0B0010010010100100000000000100 # VERDE SEMAFOROS 3 y 4, SEMAFOROS 2 Y 1 EN ROJO, PEATONAL EN ROJO
     sleep_ms(valor_pot+500)
     mem32[GPIO_OUT_REG] =0B0010010010000000000000000100 # APAGA SEMAFOROS 3 Y 4 
     sleep_ms(valor_pot+500)

     mem32[GPIO_OUT_REG] =0B0010010010010001000000000100 # AMARILLO SEMAFOROS 3 y 4  
     sleep_ms(valor_pot+2000)
     mem32[GPIO_OUT_REG] =0B1100010010000010000000000001 # TODOS LOS SEMAFOROS EN ROJO, PEATONAL EN VERDE
     sleep_ms(valor_pot+4000)

        #PARPADEA VERDE PEATONAL A y B
     mem32[GPIO_OUT_REG] =0B1100010010000010000000000001 # TODOS LOS SEMAFOROS EN ROJO, PEATONAL EN VERDE
     sleep_ms(valor_pot+500)
     mem32[GPIO_OUT_REG] =0B1000010010000010000000000000 # APAGA PEATONAL A y B
     sleep_ms(valor_pot+500)
    
     mem32[GPIO_OUT_REG] =0B1010010010000010000000000100 # TODOS LOS SEMAFOROS EN ROJO
     sleep_ms(valor_pot+5000)

    
#verifica si algun boton peatonal fue presionado si es asi entra en modo peatonal, si no sigue en ciclo normal

     
     if banderapeaton1==1 or banderapeaton2==1:
        print("Entrando en modo peatonal")
        
        #todos los semaforos vehiculares en rojo, peatonales en verde
        mem32[GPIO_OUT_REG] =0B1100010010000010000000000001
        sleep_ms(5000)

       #parpadea verde peatonal 
        mem32[GPIO_OUT_REG] =0B1100010010000010000000000001
        sleep_ms(500)
        mem32[GPIO_OUT_REG] =0B1000010010000010000000000000
        sleep_ms(500)

        #  regresa a ciclo normal
        banderapeaton1=0
        banderapeaton2=0

     if banderaPverde==1: #si la bandera del semaforo peatonal verde esta activa entra en modo peatonal
        mem32[0x3FF44004] =0B1000000000000000000000000000000000
        sleep_ms(5000)  # en 5000 milisegundos
        banderaPverde=0 #reinicia la bandera

     if banderapulsocardiaco == 1:
        print("Entrando en modo pulso cardiaco")
        while banderapulsocardiaco == 1:
            valor = touch.read()
            print("TouchPad valor:", valor)  # <-- Agrega esta línea
            if valor < 200:
                buzzer.on()
                led_pulso.on()
            else:
                buzzer.off()
                led_pulso.off()
            sleep_ms(100)  # Pequeña pausa para no saturar el micro
        # Al salir del ciclo, apaga todo
        buzzer.off()
        led_pulso.off()
        print("Saliendo de modo pulso cardiaco")