# 📝 Blog Django - Aplicação Simples Mas Funcional

Uma aplicação Django completa e funcional para criar, ler, editar e excluir posts.

## 🚀 Início Rápido

### 1. Instalar Dependências

```bash
pip install -r requirements.txt
```

### 2. Executar as Migrações

```bash
python manage.py migrate
```

### 3. Criar Usuário Admin (Super Usuário)

```bash
python manage.py createsuperuser
```

Você será solicitado a fornecer:
- Nome de usuário
- Email
- Senha

### 4. Iniciar o Servidor

```bash
python manage.py runserver
```

O servidor estará disponível em: `http://127.0.0.1:8000/`

## 🌐 URLs Disponíveis

- **Início (Lista de Posts)**: `http://127.0.0.1:8000/`
- **Ver Post**: `http://127.0.0.1:8000/post/<id>/`
- **Criar Post**: `http://127.0.0.1:8000/post/novo/`
- **Editar Post**: `http://127.0.0.1:8000/post/<id>/editar/`
- **Excluir Post**: `http://127.0.0.1:8000/post/<id>/delete/`
- **Painel Admin**: `http://127.0.0.1:8000/admin/`

## ✨ Funcionalidades

✅ Criar novos posts com título e conteúdo
✅ Visualizar lista de todos os posts
✅ Ver detalhes de cada post
✅ Editar posts existentes
✅ Excluir posts
✅ Interface moderna e responsiva
✅ Painel de administração Django
✅ Banco de dados SQLite integrado

## 📁 Estrutura do Projeto

```
djangoserver/
├── config/              # Configurações do projeto
│   ├── settings.py      # Configurações gerais
│   ├── urls.py          # URLs do projeto
│   └── wsgi.py          # Configuração WSGI
├── app/                 # Aplicação principal
│   ├── models.py        # Modelos (Post)
│   ├── views.py         # Views
│   ├── urls.py          # URLs da app
│   ├── admin.py         # Configuração admin
│   └── apps.py          # Configuração da app
├── templates/           # Templates HTML
│   ├── base.html        # Template base
│   └── app/
│       ├── post_list.html
│       ├── post_detail.html
│       ├── post_form.html
│       └── post_confirm_delete.html
├── manage.py            # Script de gerenciamento Django
├── requirements.txt     # Dependências
└── db.sqlite3          # Banco de dados (criado automaticamente)
```

## 🛠️ Comandos Úteis

```bash
# Criar um novo post via shell
python manage.py shell

# Fazer migrações após alterar modelos
python manage.py makemigrations

# Aplicar migrações
python manage.py migrate

# Acessar o painel admin
# Navegue para http://127.0.0.1:8000/admin/
```

## 🎨 Estilo

A aplicação usa:
- Gradiente roxo/azul no header
- Design responsivo
- Cards elegantes para posts
- Ícones emojis para melhor UX
- Hover effects e transições suaves

## 📝 Exemplo de Uso

1. Acesse `http://127.0.0.1:8000/`
2. Clique em "➕ Novo Post"
3. Preencha título e conteúdo
4. Clique em "✅ Criar Post"
5. Veja seu post na lista!
6. Edite ou exclua conforme necessário

## 🔒 Segurança

⚠️ **IMPORTANTE**: Para produção:
- Altere `SECRET_KEY` em `config/settings.py`
- Defina `DEBUG = False`
- Configure `ALLOWED_HOSTS` com seus domínios
- Use um banco de dados mais robusto (PostgreSQL, MySQL)

## 📝 Licença

Livre para usar e modificar!

---

Desenvolvido com ❤️ usando Django 4.2.7
