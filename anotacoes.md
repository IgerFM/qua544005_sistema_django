#SECTION - 01/12/26

#NOTE - Para aprender mais sobre banco de dados, tem o curso "Administrador de Banco de Dados"

#NOTE - A partir de hoje, pararemos de utilizar o app.py

#NOTE - instalamos o django pelo comando "pip install django"

#NOTE - Metade do desenvolvimento de um sistema Django é realizada por meio do terminal (CMD ou PowerShell)

#NOTE - Sempre que formos criar um novo projeto do django, utilizamos o comando:

#ANCHOR - django-admin startproject config .

#NOTE - A parte "config" do comando é o nome da pasta que sera gerada ja o "." define a pasta onde sera gerada

#NOTE - Os programas a partir de agora não serão mais executados com o 'shift' + 'f5' ou o botão 'play'

#NOTE - Para se executar agora, nos iniciaremos o servidor do programa e utilizamos o navegador para rodar ele

#NOTE - Para iniciarmos o servidor, utilizamos o comando "py manage.py runserver"

#NOTE - Diferente do Flask, não testamos pelo site "http://localhost:5000/", nos testamos pelo "http://localhost:8000/"

#NOTE - Este programa utilizara o SQlite que ja vem baixado junto do python

#NOTE - Ele esta sendo escolhido pois o SQlite e o MySQL são gratuitas as licensas

#NOTE - Pediremos para o Django baixar e c

#NOTE - Entidades, Atibutos e as tupkas

#NOTE - Para preparar as alterações de um banco, devemos usar o comando "py manage.py makemigrations"

#NOTE - Para aplicar as mudanças, utilizamos o comando "py manage.py migrate"

#NOTE - Um programa de manipulação de banco de dados é o "Workbent", mas para este programa utilizaremos a seguinte extensão do VsCode:

#ANCHOR - DatabaseClient

#NOTE - Para o painel administrativo, temos a ideia de 3 niveis, o administrador, os moderadores (Que tem boa parte dos poderes do admin), e o usuario final

#NOTE - para criar o Administrador | Super usuario, devemos usar o comando

#NOTE - Acesso do banco de dados: (Username = admin | email = admin@admin.com | Password = admin123)

#NOTE - O projeto tera 2 aplicações, uma de login e outra de cadastro de eventos

#SECTION - 26/12/02

#NOTE - Os aplicativos dentro do Django podem ser guardados dentro da pasta "apps"

#NOTE - não precisa dar cd no terminal do cmd

#NOTE - para criar um app, nos usamos o comando:

#ANCHOR - py manage.py startapp nome_do_app ./apps/nome_do_app

#NOTE - Criamos a pasta template dentro de cada app

#NOTE - A rota que criavamos no app.py acabou virando o arquivo urls.py dentro da pasta do app

#SECTION - 26/12/03

#NOTE - Diferente do flask, no django os formularios precisam do seguinte codigo jinja

#ANCHOR - {% csrf_token %}

#SECTION - 26/12/04

#NOTE - Hoje criaremos uma classe nova no banco de dados

#NOTE - Isso é feito por meio dos arquivos "models.py" que são gerados pelo jinja

#NOTE - Se deve utilizar o "models" do respecitivo modulo a ser gerado

#SECTION - 26/12/08

#NOTE - Caso este projeto ou qualquer outro fosse feito no My SQL, dele deveria ter a chave de autenticação do banco de dados em uma variavel de ambiente

#SECTION - 26/12/11

#NOTE - o comando "py manage.py makemigrations" prepara o python para receber o codigo do models dentro do banco de dados

#NOTE - O comando "py manage.py migrate" executa os comandos SQL por meio do python

#SECTION - 26/12/15

#NOTE - Dentro do Render, diferente do Flask que roda na app.py, no Django por rodar de outra forma, ele possui um Start Command diferente

#ANCHOR - Comando Render para o Flask: gunicorn app:app

#ANCHOR - Comando Render para o Django: gunicorn config.wsgi:application
