from PyQt5 import QtCore, QtWidgets


class FramelessWindow(QtWidgets.QMainWindow):
    #Ventana sin bordes con mover + redimensionar en las orillas
    EDGE_MARGIN = 6  # grosor para detectar el borde

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # quitar borde
        self.setWindowFlag(QtCore.Qt.FramelessWindowHint)
        self.setWindowOpacity(1)

        # estado
        self._resizing = False
        self._moving = False
        self._resize_edges = (False, False, False, False)
        self._start_geo = None
        self._start_pos = None
        # instalar event filter
        self.installEventFilter(self)

    # Event filter: se interceptan eventos de hijos
    def eventFilter(self, obj, event):
        if event.type() == QtCore.QEvent.MouseMove:
            self._handle_mouse_move(event)
        elif event.type() == QtCore.QEvent.MouseButtonPress:
            self._handle_mouse_press(event)
        elif event.type() == QtCore.QEvent.MouseButtonRelease:
            self._handle_mouse_release(event)
        elif event.type() == QtCore.QEvent.HoverMove:
            self._update_cursor(event.pos())
        return super().eventFilter(obj, event)

    # Handlers
    def _handle_mouse_press(self, event):
        if event.button() == QtCore.Qt.LeftButton:
            self._start_pos = event.globalPos()
            self._start_geo = self.geometry()
            edges = self._edges_at(event.pos())
            if any(edges):
                self._resizing = True
                self._resize_edges = edges
            else:
                self._moving = True

    def _handle_mouse_move(self, event):
        if self._resizing:
            self._do_resize(event.globalPos())
        elif self._moving:
            self._do_move(event.globalPos())
        else:
            # solo se cambia el cursor si no se está arrastrando
            self._update_cursor(event.pos())

    def _handle_mouse_release(self, event):
        self._resizing = False
        self._moving = False
        self._resize_edges = (False, False, False, False)
        self.setCursor(QtCore.Qt.ArrowCursor)

    # Lógica de mover
    def _do_move(self, global_pos):
        if self._start_pos is None:
            return
        delta = global_pos - self._start_pos
        self.move(self._start_geo.topLeft() + delta)

    # Lógica de redimensionar
    def _do_resize(self, global_pos):
        if self._start_pos is None or self._start_geo is None:
            return

        dx = global_pos.x() - self._start_pos.x()
        dy = global_pos.y() - self._start_pos.y()

        left, right, top, bottom = self._resize_edges
        rect = QtCore.QRect(self._start_geo)

        if left:
            rect.setLeft(rect.left() + dx)
        if right:
            rect.setRight(rect.right() + dx)
        if top:
            rect.setTop(rect.top() + dy)
        if bottom:
            rect.setBottom(rect.bottom() + dy)

        # tamaño mínimo
        min_w, min_h = 450, 300
        if rect.width() < min_w:
            rect.setWidth(min_w)
        if rect.height() < min_h:
            rect.setHeight(min_h)

        self.setGeometry(rect)

    # Utilidades
    def _edges_at(self, pos):
        #Devuelve (left, right, top, bottom) según dónde está el mouse
        m = self.EDGE_MARGIN
        r = self.rect()
        left = pos.x() <= m
        right = pos.x() >= r.width() - m
        top = pos.y() <= m
        bottom = pos.y() >= r.height() - m
        return (left, right, top, bottom)

    def _update_cursor(self, pos):
        left, right, top, bottom = self._edges_at(pos)
        if (left and top) or (right and bottom):
            self.setCursor(QtCore.Qt.SizeFDiagCursor)
        elif (right and top) or (left and bottom):
            self.setCursor(QtCore.Qt.SizeBDiagCursor)
        elif left or right:
            self.setCursor(QtCore.Qt.SizeHorCursor)
        elif top or bottom:
            self.setCursor(QtCore.Qt.SizeVerCursor)
        else:
            self.setCursor(QtCore.Qt.ArrowCursor)
