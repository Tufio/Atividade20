# crie um programa que solicite ao usuário um nome e uma senha. Se o nome for "admin" e a senha for "1234", mostre a mensagem “Login realizado com sucesso!”. Caso contrário, exiba “Usuário ou senha incorretos.”

print("Seja bem vindo!, para realizar o login digete suas credênciais")

nome_digitado_por_usuario=  input("Digete o seu nome: ")
senha_digitada_por_usuario = input("Digete a sua senha: ")

nome_correto = "admin"
senha_correta = "1234"

if nome_digitado_por_usuario == nome_correto and senha_digitada_por_usuario == senha_correta:
    print("Login realizado com sucesso!")
else:
    print("Usuario ou senha incorreta")




