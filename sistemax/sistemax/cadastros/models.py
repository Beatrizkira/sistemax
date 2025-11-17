from django.db import models

# Usuário
class Usuario(models.Model):
    nome = models.CharField(max_length=90)
    usuario = models.CharField(max_length=45, unique=True)
    email = models.EmailField(max_length=90, unique=True)
    senha = models.CharField(max_length=128)  # Use hash no futuro

    def __str__(self):
        return self.nome

# Permissão ligada ao usuário
class Permissao(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    modulo = models.CharField(max_length=45)
    consultar = models.BooleanField(default=False)
    incluir = models.BooleanField(default=False)
    alterar = models.BooleanField(default=False)
    ocultar = models.BooleanField(default=False)
    data_criacao = models.DateTimeField(auto_now_add=True)

# Participante pode ter vários e-mails e telefones
class Participante(models.Model):
    nome = models.CharField(max_length=90)
    cpf_cnpj = models.CharField(max_length=90)
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    # ...outros campos...

class ParticipanteEmail(models.Model):
    participante = models.ForeignKey(Participante, on_delete=models.CASCADE, related_name='emails')
    email = models.EmailField(max_length=90)

class ParticipanteTelefone(models.Model):
    participante = models.ForeignKey(Participante, on_delete=models.CASCADE, related_name='telefones')
    telefone = models.CharField(max_length=20)

# Negócio e Tema independentes
class Negocio(models.Model):
    nome = models.CharField(max_length=100)
    codigo = models.CharField(max_length=10)

class Tema(models.Model):
    nome = models.CharField(max_length=90)
    descricao = models.CharField(max_length=200)

# AT relaciona com Negócio e Tema
class AT(models.Model):
    nro = models.CharField(max_length=20)
    assunto = models.CharField(max_length=200)
    data_inicio = models.DateTimeField()
    negocio = models.ForeignKey(Negocio, on_delete=models.PROTECT)
    tema = models.ForeignKey(Tema, on_delete=models.PROTECT)
    status = models.CharField(max_length=45)

# Tarefa ligada ao AT, com responsável (pode virar FK para Usuario)
class Tarefa(models.Model):
    at = models.ForeignKey(AT, on_delete=models.CASCADE)
    titulo = models.CharField(max_length=45)
    descricao = models.TextField()
    data_criacao = models.DateTimeField(auto_now_add=True)
    data_limite = models.DateTimeField()
    status = models.CharField(max_length=45)
    responsavel = models.ForeignKey(Usuario, on_delete=models.SET_NULL, null=True)
    prioridade = models.CharField(max_length=20)

# Anexo sempre ligado a uma tarefa
class Anexo(models.Model):
    tarefa = models.ForeignKey(Tarefa, on_delete=models.CASCADE)
    caminho = models.CharField(max_length=255)
    nome_arquivo = models.CharField(max_length=100)
    tipo = models.CharField(max_length=40)
    data_upload = models.DateTimeField(auto_now_add=True)

# Atividade pertencente à tarefa
class Atividade(models.Model):
    tarefa = models.ForeignKey(Tarefa, on_delete=models.CASCADE)
    descricao = models.CharField(max_length=255)
    data_inicio = models.DateTimeField()
    data_fim = models.DateTimeField()
    status = models.CharField(max_length=45)
