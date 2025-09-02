import cv2
import os
import matplotlib.pyplot as plt

# Criar pasta de resultados se não existir
os.makedirs("resultados", exist_ok=True)

# Carregar a imagem
imagem = cv2.imread('imagens/ponte.jpg')

#Cria um retangulo pela imagem 
imagem[30:50, :] = (255, 0, 0)

#Cria um quadrado na imagem 
imagem[70:100, 90:120] = (0, 0, 255)

#Cria um quadrado na imagem 
imagem[150:300, 250:350] = (0, 255, 0)

# Converter de BGR para RGB (para exibir corretamente no matplotlib)
imagem_rgb = cv2.cvtColor(imagem, cv2.COLOR_BGR2RGB)

# Mostrar imagem com matplotlib
plt.imshow(imagem_rgb)
plt.title("Imagem modificada")
plt.axis("off")  # remove os eixos
plt.show()

# Salvar a imagem modificada
cv2.imwrite("resultados/saida.jpg", imagem)
print("Imagem salva em resultados/saida.jpg")
