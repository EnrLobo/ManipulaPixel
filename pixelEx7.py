# Desenhando outras formas na imagem
# Importando as bibliotecas necessárias
import cv2
import numpy as np
import matplotlib.pyplot as plt
import os

# Criar pasta de resultados se não existir
os.makedirs("resultados", exist_ok=True)

# Lendo a figura com a função imread
# Ajuste o caminho da imagem se necessário
imagem = cv2.imread('imagens/ponte.jpg')

# Verificar se a imagem foi carregada corretamente
if imagem is None:
    raise FileNotFoundError("A imagem 'imagens/ponte.jpg' não foi encontrada! Verifique o caminho.")

# Converter BGR (padrão do OpenCV) para RGB (padrão do matplotlib)
imagem = cv2.cvtColor(imagem, cv2.COLOR_BGR2RGB)

# Guardar cópia da original
imagemOriginal = imagem.copy()

# Carregando as cores para variáveis
vermelho = (255, 0, 0)
verde   = (0, 255, 0)
azul    = (0, 0, 255)

# Desenhando uma linha
cv2.line(imagem, (0, 0), (300, 400), verde, 2)
cv2.line(imagem, (100, 200), (120, 120), vermelho, 5)

# Desenhando um retângulo
cv2.rectangle(imagem, (100, 200), (400, 300), azul, 10)   # contorno azul
cv2.rectangle(imagem, (700, 100), (400, 180), verde, -1)  # preenchido de verde

# Escrevendo na imagem
fonte = cv2.FONT_HERSHEY_SIMPLEX
cv2.putText(imagem, "Usando OpenCV", (20, 50),
            fonte, 2, (255, 255, 255), 2, cv2.LINE_AA)

# Mostrar imagem com Matplotlib
plt.imshow(imagem)
plt.title("Imagem modificada")
plt.axis("off")  # remove os eixos
plt.show()

# Salvar imagem no diretório resultados
saida = "resultados/saida.jpg"
cv2.imwrite(saida, cv2.cvtColor(imagem, cv2.COLOR_RGB2BGR))
print(f"Imagem salva em {saida}")
