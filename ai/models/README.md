# Модель ONNX: SSD-MobileNet v1

- **Призначення:** виявлення та підрахунок покупців (клас \person\, ID = 1 у наборі COCO) у проході біля розумного стелажа (Smart Shelf Unit).
- **Файл:** \ssd_mobilenet_v1_12.onnx\ (не додається до Git згідно з \.gitignore\).
- **Джерело завантаження:** [ONNX Model Zoo](https://github.com/onnx/models/raw/main/validated/vision/object_detection_segmentation/ssd-mobilenetv1/model/ssd_mobilenet_v1_12.onnx)
- **Ліцензія:** MIT
- **Контрольна сума SHA-256:** \8fba5e404077d4048d27fcd1667e85e27e192eb9bf51e696c46a3acd7d21058\
- **Версія набору операторів (opset):** 12
- **Вхід моделі:** \image_tensor:0\ — \uint8\, форма \1 × H × W × 3\ (використовується \1 × 300 × 300 × 3\), порядок каналів RGB.
- **Виходи моделі:**
  - \detection_boxes:0\ — координати рамок \[y0, x0, y1, x1]\ у частках кадру;
  - \detection_classes:0\ — індекси класів COCO (\1\ — \person\);
  - \detection_scores:0\ — упевненість виявлення \[0..1]\;
  - \
um_detections:0\ — кількість виявлень.
