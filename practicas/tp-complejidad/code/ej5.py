def contiene_suma(A:list, n:int) -> bool:
    
    vistos = {0}

    for i in A: 
        
        if i == n: 
            return True 
        
        elif i < n: 

            nuevas_combinaciones = set()

            for suma in vistos: 
               
                nueva_combinacion = suma + i  

                if nueva_combinacion == n: 
                    return True
                
                elif nueva_combinacion < n: 
                    
                    nuevas_combinaciones.add(nueva_combinacion)

            vistos.update(nuevas_combinaciones)
          
            
    return False
 

lista = [1,4,15,6,7,3]
print(contiene_suma(lista,2))            
