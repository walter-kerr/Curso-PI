import cv2 as cv
import numpy as np

# Imagem 1 em Full HD

imagem1 = cv.imread(r"C:\Users\Walter Kerr\Downloads\imagem_HD.jpg")

# --- BINARIZANDO A IMAGEM ---

# Convertendo a imagem para escala de cinza
imagem_cinza = cv.cvtColor(imagem1, cv.COLOR_BGR2GRAY)

# Definindo um valor de threshold (limiar)
valor_threshold = 127

# Aplicando a binarização

imagem1_numpy = imagem_cinza.astype(np.int16)

imagem_binarizada = np.where(imagem1_numpy > valor_threshold, 255, 0).astype(np.uint8)

# Janela de Visualização

imagem_binarizada_visu = cv.resize(imagem_binarizada, (640, 480))

cv.imshow("Imagem Binarizada", imagem_binarizada_visu)
cv.waitKey(0)
cv.destroyAllWindows()

# Imagem 2 em Full HD

imagem2 = cv.imread(r"C:\Users\Walter Kerr\Downloads\img_2_HD.jpg")

# Convertendo a imagem para escala de cinza
imagem2_cinza = cv.cvtColor(imagem2, cv.COLOR_BGR2GRAY) 

# Aplicando a binarização   
imagem2_numpy = imagem2_cinza.astype(np.int16)
imagem2_binarizada = np.where(imagem2_numpy > valor_threshold, 255, 0).astype(np.uint8)

# Janela de Visualização
imagem2_binarizada_visu = cv.resize(imagem2_binarizada, (640, 480))
cv.imshow("Imagem 2 Binarizada", imagem2_binarizada_visu)
cv.waitKey(0)
cv.destroyAllWindows()


# --- OPERAÇÕES LÓGICAS ---

# Operação AND

imagem_vazia = np.zeros_like(imagem_binarizada)

mascara = (imagem_binarizada == 255) & (imagem2_binarizada == 255)

imagem_and = np.where(mascara, 255, 0).astype(np.uint8)

imagem_and_visu = cv.resize(imagem_and, (640, 480))

cv.imshow("AND entre as imagens", imagem_and_visu)
cv.waitKey(0)
cv.destroyAllWindows()


# Operação OR

mascara_or = (imagem_binarizada == 255) | (imagem2_binarizada == 255)

imagem_or = np.where(mascara_or, 255, 0).astype(np.uint8)

imagem_or_visu = cv.resize(imagem_or, (640, 480))

cv.imshow("OR entre as imagens", imagem_or_visu)
cv.waitKey(0)
cv.destroyAllWindows()

# Operação XOR

mascara_xor = (imagem_binarizada == 255) ^ (imagem2_binarizada == 255)

imagem_xor = np.where(mascara_xor, 255, 0).astype(np.uint8)

imagem_xor_visu = cv.resize(imagem_xor, (640, 480))

cv.imshow("XOR entre as imagens", imagem_xor_visu)
cv.waitKey(0)
cv.destroyAllWindows()

# Operação NOT para a imagem 1

mascara1_not = imagem_binarizada == 255

imagem1_not = np.where(mascara1_not, 0, 255).astype(np.uint8)

imagem1_not_visu = cv.resize(imagem1_not, (640, 480))

cv.imshow("NOT da imagem 1", imagem1_not_visu)
cv.waitKey(0)
cv.destroyAllWindows()

# Operação NOT para a imagem 2

mascara2_not = imagem2_binarizada == 255

imagem2_not = np.where(mascara2_not, 0, 255).astype(np.uint8)

imagem2_not_visu = cv.resize(imagem2_not, (640, 480))

cv.imshow("NOT da imagem 2", imagem2_not_visu)
cv.waitKey(0)
cv.destroyAllWindows()


# --- MUDANDO A RESOLUÇÃO DAS IMAGENS ---

# Reduzindo a resolução da imagem 1 para 640x320

altura,largura,canais = imagem1.shape

nova_largura = 640

nova_altura = 320

escala_largura = largura / nova_largura

escala_altura = altura / nova_altura

imagem1_redimensionada = np.zeros((nova_altura, nova_largura, canais), dtype=np.uint8)

for y in range(nova_altura):
    for x in range(nova_largura):
        origem_x = int(x * escala_largura)
        origem_y = int(y * escala_altura)
        imagem1_redimensionada[y, x] = imagem1[origem_y, origem_x]

cv.imwrite(r"C:\Users\Walter Kerr\Downloads\imagem1_redimensionada.jpg", imagem1_redimensionada)

cv.imshow("Imagem 1 Redimensionada", imagem1_redimensionada)
cv.waitKey(0)
cv.destroyAllWindows()

# Reduzindo a resolução da imagem 2 para 640x320

altura2, largura2, canais2 = imagem2.shape

nova_largura2 = 640

nova_altura2 = 320

escala_largura2 = largura2 / nova_largura2

escala_altura2 = altura2 / nova_altura2

imagem2_redimensionada = np.zeros((nova_altura2, nova_largura2, canais2), dtype=np.uint8)

for y in range(nova_altura2):
    for x in range(nova_largura2):
        origem_x = int(x * escala_largura2)
        origem_y = int(y * escala_altura2)
        imagem2_redimensionada[y, x] = imagem2[origem_y, origem_x]

cv.imwrite(r"C:\Users\Walter Kerr\Downloads\imagem2_redimensionada.jpg", imagem2_redimensionada)

cv.imshow("Imagem 2 Redimensionada", imagem2_redimensionada)
cv.waitKey(0)
cv.destroyAllWindows()






