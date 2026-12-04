from django.apps import AppConfig


class LoginConfig(AppConfig):
    default_auto_field = 'django.db_models.BigAutoField' #ANCHOR - Ele é so utilizado em apps que usam formularios
    name = 'apps.login' #ANCHOR - se deve utilizar o apps.nome_do_app como etapa para ativar o app
