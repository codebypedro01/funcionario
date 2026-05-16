from models.funcionario import Funcionario

def main():
    c1 = Funcionario("Maria", "Administração", "Diretora")
    print(c1.apresentacao())

    c2 = Funcionario("Pedro", "TI", "Programador")
    print(c2.apresentacao())

if __name__ == "__main__":
    main()