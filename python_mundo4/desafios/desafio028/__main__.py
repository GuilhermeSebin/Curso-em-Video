
import termostato

def main():
    t = termostato.Termostato()
    try:
        t.temperatura = 21
        print(t.ftemperatura)
    except Exception:
        print("Erro. Temperatura inválida.")
        
    print(f"A temperatura atual é {t.ftemperatura}")
    
    
    
    
if __name__ == "__main__":
    main()