from modalidades import ServicioAuto, ServicioMoto, ServicioCarga
from gestion import procesar_servicios

def main():
    print("=== SISTEMA DE GESTIÓN MOVIEXPRESS ===\n")
    
    servicios = [
        ServicioAuto("S001", "Ana López", 15, 0.80, 3),
        ServicioMoto("S002", "Luis Mora", 10, 0.60, True),
        ServicioCarga("S003", "Pedro Ruiz", 20, 1.20, 50),
        ServicioAuto("S004", "María Torres", 8, 0.80, 1)
    ]

    total_facturado = procesar_servicios(servicios)
    
    print(f"======================================")
    print(f"VALOR TOTAL FACTURADO: ${total_facturado:.2f}")
    print(f"======================================\n")

    print("--- Comprobación de Validaciones ---")
    
    try:
        print("Intentando crear un servicio con distancia negativa (-5)...")
        ServicioAuto("S999", "Prueba", -5, 1.0, 2)
    except ValueError as e:
        print(f"✔ Validación exitosa (capturada): {e}")

    try:
        print("\nIntentando modificar la tarifa base a 0 en el servicio S001...")
        servicios[0].tarifa_base = 0.0
    except ValueError as e:
        print(f" Validación exitosa (capturada): {e}")

if __name__ == "__main__":
    main()