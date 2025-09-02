import cv2
import os
import matplotlib.pyplot as plt

# Criar pasta de resultados se não existir
os.makedirs("resultados", exist_ok=True)

# Carregar a imagem
imagem = cv2.imread('imagens/ponte.jpg')

# Manipulando um pouco a aparência dos pixels 
for y in range(0, imagem.shape[0]): 
    for x in range(0, imagem.shape[1]): 
        imagem[y, x] = (y%256, x%256, y%256)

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
