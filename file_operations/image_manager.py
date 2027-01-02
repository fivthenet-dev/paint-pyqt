from PyQt6.QtWidgets import QFileDialog

def save_image_dialog(parent_widget, pixmap):
    """Открывает диалог сохранения и записывает изображение холста на диск."""
    file_path, _ = QFileDialog.getSaveFileName(
        parent_widget,
        "Сохранить рисунок",
        "",
        "PNG Files (*.png);;JPEG Files (*.jpg *.jpeg);;All Files (*)"
    )
    if file_path:
        pixmap.save(file_path)
        return True
    return False

def load_image_dialog(parent_widget, canvas):
    """Открывает диалог загрузки и заменяет изображение на холсте."""
    file_path, _ = QFileDialog.getOpenFileName(
        parent_widget,
        "Открыть рисунок",
        "",
        "Images (*.png *.jpg *.jpeg);;All Files (*)"
    )
    if file_path:
        canvas.pixmap.load(file_path)
        canvas.update()
        return True
    return False
