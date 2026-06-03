import cv2 as cv
import numpy as np

# ABERTURA DA IMAGEM

imagem = cv.imread(r"C:\Users\Walter\Downloads\cachorro.webp")

# CONVERSÃO PARA ESCALA DE CINZA

imagem_em_cinza = cv.cvtColor(imagem,cv.COLOR_BGR2GRAY)

# DIMINUIÇÃO DO TAMANHO DA IMAGEM PARA PODER SER VISUALIZADA

imagem_em_cinza = cv.resize(imagem_em_cinza, (600,480))


cv.imshow("Cachorro Cinza", imagem_em_cinza)
cv.waitKey(0)
cv.destroyAllWindows()

# AUMENTANDO OS LIMITES DA IMAGEM (ANTES DE 0 A 255) PARA O COMPUTADOR NÃO FAZER AS CONVERSÕES AUTOMÁTICAS DE VALOR

imagem_numpy = imagem_em_cinza.astype(np.int16)

# ADIÇÃO POR 50

imagem_numpy_soma_50 = imagem_numpy + 50

imagem_numpy_soma_50 = np.clip(imagem_numpy_soma_50,0,255)

imagem_mais_50 = imagem_numpy_soma_50.astype(np.uint8)

cv.imshow("Cachorro cinza + 50", imagem_mais_50)
cv.waitKey(0)
cv.destroyAllWindows()

# SUBTRAÇÃO POR 50

imagem_numpy_subtrai_50 = imagem_numpy - 50

imagem_numpy_subtrai_50 = np.clip(imagem_numpy_subtrai_50,0,255)

imagem_menos_50 = imagem_numpy_subtrai_50.astype(np.uint8)

cv.imshow("Cachorro cinza - 50", imagem_menos_50)
cv.waitKey(0)
cv.destroyAllWindows()

# MULTIPLICAÇÃO POR 2

imagem_numpy_vezes_2 = imagem_numpy * 2

imagem_numpy_vezes_2 = np.clip(imagem_numpy_vezes_2, 0, 255)

imagem_vezes_2 = imagem_numpy_vezes_2.astype(np.uint8)

cv.imshow("Cachorro cinza * 2", imagem_vezes_2)
cv.waitKey(0)
cv.destroyAllWindows()

# DIVISÃO POR 2

imagem_numpy_dividindo_2 = imagem_numpy / 2

imagem_numpy_dividindo_2 = np.clip(imagem_numpy_dividindo_2, 0, 255)

imagem_dividindo_2 = imagem_numpy_dividindo_2.astype(np.uint8)

cv.imshow("Cachorro cinza / 2", imagem_dividindo_2)
cv.waitKey(0)
cv.destroyAllWindows()

# ABRINDO IMAGEM 2

imagem_2 = cv.imread(r"C:\Users\Walter\Downloads\logo_opencv.jpg")

imagem_2 = cv.resize(imagem_2, (600,480))

imagem_2_cinza = cv.cvtColor(imagem_2, cv.COLOR_BGR2GRAY)

cv.imshow("Logo OpenCV", imagem_2_cinza)
cv.waitKey(0)
cv.destroyAllWindows()

imagem_2_numpy = imagem_2_cinza.astype(np.int16)

# SUBTRAÇÃO ENTRE IMAGENS

sub_imagens = imagem_numpy - imagem_2_numpy

sub_imagens = np.clip(sub_imagens,0,255)

sub_imagens = sub_imagens.astype(np.uint8)

cv.imshow("Cachorro - OpenCV", sub_imagens)
cv.waitKey(0)
cv.destroyAllWindows()

# ADIÇÃO ENTRE IMAGENS

soma_imagens = imagem_numpy + imagem_2_numpy

soma_imagens = np.clip(soma_imagens,0,255)

soma_imagens = soma_imagens.astype(np.uint8)

cv.imshow("Cachorro + OpenCV", soma_imagens)
cv.waitKey(0)
cv.destroyAllWindows()

# MULTIPLICAÇÃO ENTRE IMAGENS

produto_imagens = imagem_numpy * imagem_2_numpy

produto_imagens = np.clip(produto_imagens,0,255)

produto_imagens = produto_imagens.astype(np.uint8)

cv.imshow("Cachorro * OpenCV", produto_imagens)
cv.waitKey(0)
cv.destroyAllWindows()

# DIVISÃO ENTRE IMAGENS

divisao_imagens = np.zeros_like(imagem_numpy, dtype=np.float64)

divisao_imagens[imagem_2_numpy > 0] = imagem_numpy[imagem_2_numpy > 0] / imagem_2_numpy[imagem_2_numpy > 0]

divisao_imagens = divisao_imagens.astype(np.uint8)

cv.imshow("Cachorro / OpenCV", divisao_imagens)
cv.waitKey(0)
cv.destroyAllWindows()