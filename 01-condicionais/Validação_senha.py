# Projeto: Sistema de Validção de senha | Autor: Marcus Vinícius

senha_pedida = int(input('Qual a sua senha? '))
senha_correta = 1234 #senha para liberar acesso

while senha_pedida != senha_correta: 
#o simbolo != significa diferente de , demostra que toda vez que a senha for digitada errada , ele vai comparar e mostrar como senha errada
      print("Senha errada")
      senha_pedida = int(input('Qual a sua senha: ')) #pede a senha novamente até estar correta
print('Acesso Liberado')
