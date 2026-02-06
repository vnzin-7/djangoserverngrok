from django.http import HttpResponse


HTML_CONTENT = """<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Verificador PPW</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Arial', sans-serif;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        }
        
        .container {
            text-align: center;
            background: white;
            padding: 50px;
            border-radius: 15px;
            box-shadow: 0 10px 40px rgba(0, 0, 0, 0.3);
        }
        
        h1 {
            color: #667eea;
            margin-bottom: 30px;
            font-size: 2.5em;
        }
        
        button {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            padding: 15px 40px;
            font-size: 1.2em;
            border-radius: 8px;
            cursor: pointer;
            transition: transform 0.3s, box-shadow 0.3s;
            font-weight: bold;
        }
        
        button:hover {
            transform: scale(1.05);
            box-shadow: 0 5px 20px rgba(102, 126, 234, 0.4);
        }
        
        button:active {
            transform: scale(0.98);
        }
        
        #resultado {
            margin-top: 30px;
            font-size: 1.8em;
            font-weight: bold;
            color: #28a745;
            min-height: 40px;
            transition: all 0.3s;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🎯 Verificador PPW</h1>
        <button onclick="verificar()">Clique Aqui</button>
        <div id="resultado"></div>
    </div>
    
    <script>
        function verificar() {
            const resultado = document.getElementById('resultado');
            resultado.textContent = '✅ aprovado em ppw';
        }
    </script>
</body>
</html>
"""


def home(request):
    return HttpResponse(HTML_CONTENT)


def check_button(request):
    return HttpResponse('{"message": "aprovado em ppw"}', content_type='application/json')
