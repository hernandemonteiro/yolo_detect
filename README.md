# YOLO Detect Webcam

Este projeto utiliza o modelo YOLO (You Only Look Once) para detecção de objetos em tempo real usando a webcam do computador.

## Funcionalidades
- Detecção de objetos em tempo real via webcam
- Suporte a modelos leves (YOLOv10n, YOLOv8n, YOLOv8x)
- Visualização dos resultados com bounding boxes
- Verificação automática de suporte à GPU CUDA

## Requisitos
- Python 3.8+
- Webcam conectada ao computador

## Instalação
1. Clone este repositório ou baixe os arquivos.
2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
3. Certifique-se de ter um dos arquivos de modelo YOLO (`yolov10n.pt`, `yolov8n.pt`, `yolov8x.pt`) no diretório do projeto.

## Uso
Execute o script principal para iniciar a detecção pela webcam:
```bash
python main.py
```
Pressione `q` para encerrar a aplicação.

## Estrutura do Projeto
- `main.py`: Script principal para detecção em tempo real
- `requirements.txt`: Dependências do projeto
- `yolov10n.pt`, `yolov8n.pt`, `yolov8x.pt`: Pesos dos modelos YOLO

## Observações
- O script verifica se há suporte à GPU CUDA e imprime o resultado no início da execução.
- Para trocar o modelo, altere o nome do arquivo de pesos na linha de carregamento do modelo em `main.py`.

## Créditos
- [Ultralytics YOLO](https://github.com/ultralytics/ultralytics)
- [OpenCV](https://opencv.org/)

---

Desenvolvido por [Seu Nome].
