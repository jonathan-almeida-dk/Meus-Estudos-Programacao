from aluno import *

def main():
    a = Aluno('Gustavo', 1999, 'ADM')
    b = Aluno('Pedro', 2010, 'ENG' \
    '')
    a.add_curso('MODA')
    
    print(b.cursos_oficiais)
    print(a.__dict__)







if __name__ == '__main__':
    main()