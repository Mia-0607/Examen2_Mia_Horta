from PyQt5.QtCore import QPropertyAnimation
from PyQt5 import QtCore, QtGui, QtWidgets, uic  
from modelo.productodao import ProductoDAO
from load.frameless_mixin import FramelessWindow

#2.- Cargar archivo .ui
class Load_ui_productos(FramelessWindow):
    def __init__(self, parent_menu=None):
        super().__init__()
        uic.loadUi("ui/ui_productos.ui", self)
        self.show()

        self.parent_menu = parent_menu
        self.productodao = ProductoDAO()
        
#3.- Configurar contenedores
       
        #Cerrar ventana
        self.boton_salir.clicked.connect(lambda: self.close())
        #menu lateral
        self.boton_menu.clicked.connect(self.mover_menu)
        #Fijar ancho columnas
        self.tabla_consulta.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)
        

#4.- Conectar botones a funciones
        #Botones para cambiar de página
        self.boton_agregar.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_agregar))
        self.boton_buscar.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_buscar))
        self.boton_actualizar.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_actualizar))
        self.boton_eliminar.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_eliminar))
        self.boton_consultar.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_consultar))
        self.boton_regresar.clicked.connect(self.regresar_menu)
        

        #Botones para guardar, buscar, actualizar, eliminar y salir
        self.accion_guardar.clicked.connect(self.guardar_producto)
        self.accion_actualizar.clicked.connect(self.actualizar_producto)
        self.accion_eliminar.clicked.connect(self.eliminar_producto)
        self.accion_limpiar.clicked.connect(self.limpiar_producto)
        self.buscar_actualizar.clicked.connect(self.buscar_producto_actualizar)
        self.buscar_eliminar.clicked.connect(self.buscar_producto_eliminar)
        self.buscar_buscar.clicked.connect(self.buscar_producto_buscar)


        # Cargar tabla al iniciar
        self.actualizar_tabla()

#5.- Operaciones con el modelo de datos  
    def regresar_menu(self):
        if self.parent_menu is not None:
            self.parent_menu.show()
        self.close()
 
    def actualizar_tabla(self):
        datos = self.productodao.listarProductos() 
        contador = self.tabla_consulta.setRowCount(len(datos))
        fila = 0
        for item in datos:
            self.tabla_consulta.setItem(fila , 0 , QtWidgets.QTableWidgetItem(str(item[1])))    # SKU
            self.tabla_consulta.setItem(fila , 1 , QtWidgets.QTableWidgetItem(str(item[2])))    # Descripción
            self.tabla_consulta.setItem(fila , 2 , QtWidgets.QTableWidgetItem(str(item[3])))    # Existencia
            self.tabla_consulta.setItem(fila , 3 , QtWidgets.QTableWidgetItem(str(item[4])))    # Precio
            fila += 1
    
    def limpiar_producto(self):
        # Limpiar campos de búsqueda
        self.sku_buscar.clear()
        self.descripcion_buscar.clear()
        self.existencia_buscar.clear()
        self.precio_buscar.clear()
        
    def buscar_producto(self, clave):
        # Buscar producto por clave y retornar los datos
        self.productodao.producto.clave = clave
        filas = self.productodao.buscarProducto()
        
        if filas and len(filas) > 0:
            producto = filas[0]
            return {
                'id_producto': producto[0],
                'clave': producto[1],
                'descripcion': producto[2],
                'existencia': producto[3],
                'precio': producto[4]
            }
        return None
    
    def buscar_producto_actualizar(self):
        # Buscar producto para actualizar
        clave = self.sku_actualizar.text().strip()
        if not clave:
            QtWidgets.QMessageBox.warning(self, "Advertencia", "Ingrese un SKU para buscar")
            return
        
        producto = self.buscar_producto(clave)
        if producto:
            self.descripcion_actualizar.setText(producto['descripcion'])
            self.existencia_actualizar.setText(str(producto['existencia']))
            self.precio_actualizar.setText(str(producto['precio']))
            # Guardar ID del producto para la actualización
            self.producto_actualizar_clave = producto['clave']
        else:
            QtWidgets.QMessageBox.warning(self, "Advertencia", "Producto no encontrado")
            self.limpiar_campos_actualizar()
    
    def buscar_producto_eliminar(self):
        # Buscar producto para eliminar
        clave = self.sku_eliminar.text().strip()
        if not clave:
            QtWidgets.QMessageBox.warning(self, "Advertencia", "Ingrese un SKU para buscar")
            return
        
        producto = self.buscar_producto(clave)
        if producto:
            self.descripcion_eliminar.setText(producto['descripcion'])
            self.existencia_eliminar.setText(str(producto['existencia']))
            self.precio_eliminar.setText(str(producto['precio']))
            # Guardar ID del producto para la eliminación
            self.producto_eliminar_clave = producto['clave']
        else:
            QtWidgets.QMessageBox.warning(self, "Advertencia", "Producto no encontrado")
            self.limpiar_campos_eliminar()
    
    def buscar_producto_buscar(self):
        # Buscar producto en página de búsqueda
        clave = self.sku_buscar.text().strip()
        if not clave:
            QtWidgets.QMessageBox.warning(self, "Advertencia", "Ingrese un SKU para buscar")
            return
        
        producto = self.buscar_producto(clave)
        if producto:
            self.descripcion_buscar.setText(producto['descripcion'])
            self.existencia_buscar.setText(str(producto['existencia']))
            self.precio_buscar.setText(str(producto['precio']))
        else:
            QtWidgets.QMessageBox.warning(self, "Advertencia", "Producto no encontrado")
            self.limpiar_campos_buscar()
                    
    def guardar_producto(self):
        try:
            # Validar campos
            if not all([self.sku_agregar.text(), self.descripcion_agregar.text(), 
                       self.existencia_agregar.text(), self.precio_agregar.text()]):
                QtWidgets.QMessageBox.warning(self, "Advertencia", "Todos los campos son obligatorios")
                return

            # Asignar valores al producto
            self.productodao.producto.clave = self.sku_agregar.text()
            self.productodao.producto.descripcion = self.descripcion_agregar.text()
            self.productodao.producto.existencia = int(self.existencia_agregar.text())
            self.productodao.producto.precio = float(self.precio_agregar.text()) 
            # Guardar producto
            self.productodao.guardarProducto()
            
            QtWidgets.QMessageBox.information(self, "Éxito", "Producto guardado correctamente")
            self.limpiar_campos_agregar()
            self.actualizar_tabla()
            
        except ValueError:
            QtWidgets.QMessageBox.warning(self, "Error", "Existencia y Precio deben ser números válidos")
        except Exception as e:
            QtWidgets.QMessageBox.critical(self, "Error", f"Error al guardar producto: {str(e)}")
        

    def actualizar_producto(self):
        #Actualizar producto existente
        try:
            # Verificar que se haya buscado un producto primero
            if not hasattr(self, 'producto_actualizar_clave'):
                QtWidgets.QMessageBox.warning(self, "Advertencia", "Primero busque un producto para actualizar")
                return
            
            # Validar campos
            if not all([self.sku_actualizar.text(), self.descripcion_actualizar.text(), 
                       self.existencia_actualizar.text(), self.precio_actualizar.text()]):
                QtWidgets.QMessageBox.warning(self, "Advertencia", "Todos los campos son obligatorios")
                return
            
            # Asignar valores al producto
            self.productodao.producto.clave = self.sku_actualizar.text()
            self.productodao.producto.descripcion = self.descripcion_actualizar.text()
            self.productodao.producto.existencia = int(self.existencia_actualizar.text())
            self.productodao.producto.precio = float(self.precio_actualizar.text())
            
            # Actualizar producto
            self.productodao.actualizarProducto()
            
            # Mostrar mensaje de éxito
            QtWidgets.QMessageBox.information(self, "Éxito", "Producto actualizado correctamente")
            
            # Limpiar campos y actualizar tabla
            self.limpiar_campos_actualizar()
            self.actualizar_tabla()
            delattr(self, 'producto_actualizar_clave')
            
        except ValueError:
            QtWidgets.QMessageBox.warning(self, "Error", "Existencia y Precio deben ser números válidos")
        except Exception as e:
            QtWidgets.QMessageBox.critical(self, "Error", f"Error al actualizar producto: {str(e)}")   
    
    
    def eliminar_producto(self):
        try:
            # Verificar que se haya buscado un producto primero
            if not hasattr(self, 'producto_eliminar_clave'):
                QtWidgets.QMessageBox.warning(self, "Advertencia", "Primero busque un producto para eliminar")
                return
            
            # Confirmar eliminación
            respuesta = QtWidgets.QMessageBox.question(
                self, "Confirmar", 
                "¿Está seguro de que desea eliminar este producto?",
                QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No
            )
            
            if respuesta == QtWidgets.QMessageBox.Yes:
                # Asignar ID del producto
                self.productodao.producto.clave_producto = self.producto_eliminar_clave
                
                # Eliminar producto
                self.productodao.eliminarProducto()
                
                # Mostrar mensaje de éxito
                QtWidgets.QMessageBox.information(self, "Éxito", "Producto eliminado correctamente")
                
                # Limpiar campos y actualizar tabla
                self.limpiar_campos_eliminar()
                self.actualizar_tabla()
                delattr(self, 'producto_eliminar_clave')
                
        except Exception as e:
            QtWidgets.QMessageBox.critical(self, "Error", f"Error al eliminar producto: {str(e)}")
    
    def limpiar_campos_actualizar(self):
        # Limpiar campos de actualizar
        self.sku_actualizar.clear()
        self.descripcion_actualizar.clear()
        self.existencia_actualizar.clear()
        self.precio_actualizar.clear()
    
    def limpiar_campos_eliminar(self):
        # Limpiar campos de eliminar
        self.sku_eliminar.clear()
        self.descripcion_eliminar.clear()
        self.existencia_eliminar.clear()
        self.precio_eliminar.clear()
    
    def limpiar_campos_buscar(self):
        # Limpiar campos de buscar
        self.sku_buscar.clear()
        self.descripcion_buscar.clear()
        self.existencia_buscar.clear()
        self.precio_buscar.clear()
    
    def limpiar_campos_agregar(self):
        # Limpiar campos de agregar
        self.sku_agregar.clear()
        self.descripcion_agregar.clear()
        self.existencia_agregar.clear()
        self.precio_agregar.clear()
        
       

#6.- Mover menú
    def mover_menu(self):
        if True:			
            width = self.frame_lateral.width()
            widthb = self.boton_menu.width()
            normal = 0
            if width == 0:
                extender = 200
                self.boton_menu.setText("Menú")
            else:
                extender = normal
                self.boton_menu.setText("")
                
            self.animacion = QPropertyAnimation(self.frame_lateral, b'minimumWidth')
            self.animacion.setDuration(300)
            self.animacion.setStartValue(width)
            self.animacion.setEndValue(extender)
            self.animacion.setEasingCurve(QtCore.QEasingCurve.InOutQuart)
            self.animacion.start()
            
            self.animacionb = QPropertyAnimation(self.boton_menu, b'minimumWidth')
        
            self.animacionb.setStartValue(width)
            self.animacionb.setEndValue(extender)
            self.animacionb.setEasingCurve(QtCore.QEasingCurve.InOutQuart)
            self.animacionb.start()