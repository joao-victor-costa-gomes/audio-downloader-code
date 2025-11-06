import os
from pytubefix import YouTube, Playlist
from pytubefix.cli import on_progress
from pydub import AudioSegment

def convert_to_mp3(downloaded_file_path):
    """
    Converte o arquivo de áudio baixado para .mp3
    e depois exclui o arquivo original.
    """
    try:
        base_name, original_extension = os.path.splitext(downloaded_file_path)
        output_file_path = base_name + ".mp3"
        
        original_format = original_extension.strip('.')
        if not original_format:
            original_format = "mp4" 

        print(f"\nConvertendo '{downloaded_file_path}' para MP3...")
        
        audio = AudioSegment.from_file(downloaded_file_path, format=original_format)
        
        audio.export(output_file_path, format="mp3")
        print(f"Sucesso! Convertido para '{output_file_path}'")
        
        # Remove o arquivo original baixado
        try:
            os.remove(downloaded_file_path)
            print(f"Arquivo original '{downloaded_file_path}' removido.")
        except OSError as e:
            print(f"Erro ao remover arquivo original: {e}")

    except Exception as e:
        print(f"Erro durante a conversão: {e}")
    

# PLAYLIST URL
playlist_url = "" 

try:
    pl = Playlist(playlist_url)
    print(f"Iniciando download da playlist: {pl.title} ({len(pl.videos)} vídeos)")

    # Itera sobre cada vídeo na playlist
    for video in pl.videos:
        try:
            # Adiciona o callback de progresso a cada vídeo
            video.register_on_progress_callback(on_progress)
            
            print(f"\n--- Baixando áudio para: {video.title} ---")

            ys = video.streams.get_audio_only()
            
            downloaded_file_path = ys.download()
            
            print(f"\nDownload completo: {downloaded_file_path}")
            
            # Chama a conversão para este arquivo específico
            convert_to_mp3(downloaded_file_path)

        except Exception as e:
            # Se um vídeo falhar, registra o erro e continua para o próximo
            print(f"!!! Ocorreu um erro com o vídeo '{video.title}': {e} !!!")
            print("Continuando para o próximo vídeo...")

    print("\nDownload da playlist concluído!")

except Exception as e:
    print(f"Ocorreu um erro fatal ao carregar a playlist: {e}")