import os
from pytubefix import YouTube
from pytubefix.cli import on_progress
from pydub import AudioSegment

def convert_to_mp3(downloaded_file_path):
    try:
        # Separa o nome do arquivo da sua extensão
        base_name, original_extension = os.path.splitext(downloaded_file_path)
        output_file_path = base_name + ".mp3"
        
        original_format = original_extension.strip('.')
        if not original_format:
            original_format = "mp4" 

        print(f"\nConvertendo '{downloaded_file_path}' para MP3...")
        
        # Carrega o arquivo de áudio
        audio = AudioSegment.from_file(downloaded_file_path, format=original_format)
        
        # Exporta como MP3
        audio.export(output_file_path, format="mp3")
        print(f"Sucesso! Convertido para '{output_file_path}'")
        
        # Remove o arquivo original baixado (.m4a)
        try:
            os.remove(downloaded_file_path)
            print(f"Arquivo original '{downloaded_file_path}' removido.")
        except OSError as e:
            print(f"Erro ao remover arquivo original: {e}")

    except Exception as e:
        print(f"Erro durante a conversão: {e}")
        print("Lembrete: A conversão requer que o 'ffmpeg' esteja instalado")
        print("e acessível no PATH do seu sistema.")

# VIDEO(s) URL(s)
urls = [
    "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
    ]

for url in urls:
    try:
        yt = YouTube(url, on_progress_callback=on_progress)
        print(f"Baixando áudio para: {yt.title}")

        ys = yt.streams.get_audio_only()
        
        downloaded_file_path = ys.download()
        
        print(f"\nDownload completo: {downloaded_file_path}")
        
        convert_to_mp3(downloaded_file_path)

    except Exception as e:
        print(f"Ocorreu um erro (download ou inicialização): {e}")