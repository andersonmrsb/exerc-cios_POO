from rich import print,inspect

class Pessoa:
    def __init__(self, nome = " ", idade = 0):
        self.nome = nome 
        self.idade = idade
    
    def fazer_aniversario(self):
        self.idade = self.idade + 1 #ou self.idade += 1


class Aluno(Pessoa):
    def __init__(self, nome, idade, curso, turma):
        super().__init__(nome, idade)
        self.curso = curso 
        self.turma = turma
    
    def fazer_matricula(self):
        print (f'{self.nome} foi matriculado!')


class Professor(Pessoa):
    def __init__(self, nome, idade, materia, nivel):
        super().__init__(nome, idade)
        self.materia = materia
        self.nivel = nivel
    
    def dar_aula(self):
        print(f'O professor{self.nome} está em sala!')

class Funcionario(Pessoa):
    def __init__(self, nome, idade, cargo, setor):
       super().__init__(nome, idade)
       self.cargo = cargo
       self.setor = setor
    
    def bater_ponto(self):
        print(f'Funcionário {self.nome} acabou de começar os trabalhos.')
   


a1 = Aluno(nome = "Anderson" , idade = 26, curso = "ADS", turma = "D.E")
a1.fazer_matricula()

p1 = Professor(nome = "Carlos" , idade = 35, materia = "Data Science", nivel = "Sênior")
p1.dar_aula()

f1 = Funcionario(nome = "Kung Fu José " , idade = 22, cargo = "estagiário", setor = "Administrativo" )
f1.fazer_aniversario()
f1.bater_ponto()




inspect(a1)
inspect(p1)
inspect(f1)