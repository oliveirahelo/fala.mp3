from gtts import gTTS # Importa a biblioteca para converter texto em fala 
import pygame # Importa a biblioteca para tocar áudio

texto = " o tempo não pode acabar nosso amor, eu irei contigo para onde for!"# Texto que será convertido em voz

# Criar o objeto que converte texto para áudio em português 
tts = gTTS(texto, lang="pt-br")

# Salvar o áudio gerado em um arquivo MP3
tts.save ("fala.mp3")

#Inicializada o mexer de áudio do pygame
pygame.mixer.init()

# Carrega o arquivo  de áudio
pygame.mixer.music.load("fala.mp3")

# Começa a tocar o áudio
pygame.mixer.music.play()

# Mantém o programa rodando até o audio terminar
while pygame.mixer.music.get_busy():
    pass