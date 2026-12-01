# Desenvolvimento

## Estrutura

```
main.py                    Ponto de entrada: cria a janela (pywebview, sem moldura)
tesseractdl/
  api.py                   Ponte JS ⇄ Python (window.pywebview.api)
  engine.py                Análise de links, seleção de formatos, fila e downloads (yt-dlp)
  config.py                Configurações em %APPDATA%\TesseractDownloader\config.json
  ffmpeg.py                Localiza e instala o FFmpeg
ui/
  index.html · styles.css  Interface
  app.js                   Lógica da interface
  icons.js                 Ícones em traço (estilo SF Symbols)
  mock.js                  API simulada para pré-visualizar a interface no navegador
assets/                    Ícone do app (gerado por tools/make_icon.py)
installer/TesseractDownloader.iss  Script do instalador (Inno Setup)
build.py                   Gera o .exe e o instalador
```

## Rodar

```bash
pip install -r requirements.txt
python main.py            # app
python main.py --debug    # com DevTools do WebView2
```

Para só ajustar o visual, sirva a pasta `ui/` (`python -m http.server 8765 --directory ui`) e abra no navegador: sem o pywebview, a interface usa a API simulada de `mock.js`.

## Como funciona

- **Análise:** `Engine.analyze` extrai as informações do link e resume as resoluções, fps, HDR e codecs disponíveis.
- **Formatos:** `Engine._format_spec` monta o seletor do yt-dlp a partir das escolhas, com uma cadeia de alternativas para sempre baixar algo coerente.
- **Modo áudio:** baixa em forma de vídeo (vídeo leve + melhor áudio, mesclados em MKV), extrai o áudio com `FFmpegExtractAudio` e descarta o vídeo. Se falhar, tenta `AUDIO_STRATEGIES` seguintes.
- **Downloads:** cada item roda numa thread; o limite de simultâneos vem dos Ajustes. Cada download usa uma pasta temporária própria em `<destino>/.temp/<id>`.
- **Eventos:** o Python avisa a interface via `window.TesseractDL.onEvent(...)` (progresso, conclusão, erros).
- **Erros:** `_classify` traduz as mensagens do yt-dlp e as marca como `auth`, `geo`, `cookies` ou `drm`, para a interface sugerir a solução.

## Migração do antigo "Max Downloader"

Até a 1.1.0 o app se chamava Max Downloader. A partir da 2.0.0:

- As configurações passam a ficar em `%APPDATA%\TesseractDownloader`. Na primeira abertura, o `config.json` de `%APPDATA%\MaxDownloader` é copiado para lá (`config.app_data_dir`).
- O FFmpeg já baixado em `%LOCALAPPDATA%\MaxDownloader\ffmpeg` continua sendo encontrado (`ffmpeg.find_ffmpeg`).
- O instalador mantém o mesmo `AppId`, então atualiza a instalação antiga: instala em `Tesseract Downloader`, apaga a pasta `Max Downloader` e os atalhos antigos (`[InstallDelete]`).
- A pasta de destino salva nas configurações não muda; quem instala do zero usa `Downloads\Tesseract Downloader`.

## Paleta e assinatura

- **Cores:** todas vêm dos tokens `--color-*` da paleta Dusty Blue Suede, no topo de `ui/styles.css`, com valores para os temas claro e escuro (`prefers-color-scheme` e `[data-theme="dark"]`). Os papéis da interface (`--accent`, `--bg`, `--fill`…) apontam para esses tokens. Não use cores fora da paleta, exceto os estados de sucesso, aviso e erro.
- **Ícone:** um tesseract (quadrado externo, quadrado interno e as arestas entre os cantos) com a seta de download, no gradiente `#7A96B8 → #425C7A → #1C2733`. `python tools/make_icon.py` gera `assets/icon.ico` e `assets/icon.png`; o mesmo desenho está em SVG nos `.app-icon` de `ui/index.html` (classes `tg-*`), no mesmo grid 24×24.
- **Assinatura:** "Tesseract Studio / Emerson de Souza Gonçalves", com link para o [portfólio](https://portifolio-henna-omega.vercel.app/), aparece no rodapé da barra lateral, na seção Sobre dos Ajustes, na meta `author` do `ui/index.html`, como publicador do instalador e no README. O ano é gerado no código (`new Date().getFullYear()`).

## Gerar executável e instalador

Pré-requisitos: dependências do `requirements.txt`, PyInstaller e Inno Setup 6.

```bash
pip install pyinstaller pillow
winget install JRSoftware.InnoSetup
python build.py
```

Saídas:

- `dist/Tesseract Downloader/Tesseract Downloader.exe` — app portátil
- `dist/installer/TesseractDownloader-Setup-<versão>.exe` — instalador

`python build.py --no-installer` gera só o executável. A versão vem de `tesseractdl/__init__.py`.

O instalador não pede administrador (instala para o usuário atual), cria atalho no Menu Iniciar, oferece atalho na área de trabalho e tem desinstalador.

## Publicar uma versão

1. Atualize `__version__` em `tesseractdl/__init__.py`.
2. `python build.py`
3. Crie a release no GitHub e anexe o instalador:

```bash
gh release create v2.0.0 "dist/installer/TesseractDownloader-Setup-2.0.0.exe" --title "Tesseract Downloader 2.0.0"
```

## Autoria

Desenvolvido por [Tesseract Studio / Emerson de Souza Gonçalves](https://portifolio-henna-omega.vercel.app/).
