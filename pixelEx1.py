import cv2 
import matplotlib.pyplot as plt

# Carregar a imagem
imagem = cv2.imread('imagens/ponte.jpg')

# Pegar o pixel da posição (0,0)
(b, g, r) = imagem[0, 0] #veja que a ordem BGR e não RGB

print('O pixel (0, 0) tem as seguintes cores:') 
print('Vermelho:', r, 'Verde:', g, 'Azul:', b)