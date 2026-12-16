import classes

def main():
    a = classes.Cachorro("Maggie")
    b = classes.Gato("Lamia")
    c = classes.Pato("Patolino")
    d = classes.Galinha("Cocoricó")
    e = classes.Pitbull("Pit")
    f = classes.Spitz("Lulu")
    
    a.emitir_som()
    b.emitir_som()
    c.emitir_som()
    d.emitir_som()
    e.emitir_som()
    f.emitir_som()

if __name__ == "__main__":
    main()