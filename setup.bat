@echo off
echo Instalando Django...
pip install -r requirements.txt

echo.
echo Criando banco de dados...
python manage.py migrate

echo.
echo Criando usuário admin...
echo Digite o nome de usuário (admin): 
set /p username=
echo Digite o email (admin@example.com): 
set /p email=
echo Digite a senha:
python manage.py createsuperuser --username %username% --email %email%

echo.
echo Setup concluído! Execute 'python manage.py runserver' para iniciar.
pause
