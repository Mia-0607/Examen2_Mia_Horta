#1.- Importar librerias
from PyQt5.QtCore import QPropertyAnimation
from PyQt5 import QtCore, QtGui, QtWidgets, uic 
from modelo.clientedao import ClienteDAO
from load.frameless_mixin import FramelessWindow

#2.- Cargar archivo .ui
class Load_ui_clientes(FramelessWindow):
    def __init__(self, parent_menu=None):
        super().__init__()
        uic.loadUi("ui/ui_clientes.ui", self)
        self.show()

        self.parent_menu = parent_menu
        self.clientedao = ClienteDAO()
        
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
        self.accion_guardar.clicked.connect(self.guardar_cliente)
        self.accion_actualizar.clicked.connect(self.actualizar_cliente)
        self.accion_eliminar.clicked.connect(self.eliminar_cliente)
        self.accion_limpiar.clicked.connect(self.limpiar_cliente)
        self.buscar_actualizar.clicked.connect(self.buscar_cliente_actualizar)
        self.buscar_eliminar.clicked.connect(self.buscar_cliente_eliminar)
        self.buscar_buscar.clicked.connect(self.buscar_cliente_buscar)
        
        # Cargar tabla al iniciar
        self.actualizar_tabla()

#5.- Operaciones con el modelo de datos   
    def regresar_menu(self):
        if self.parent_menu is not None:
            self.parent_menu.show()
        self.close()

    def actualizar_tabla(self):
        datos = self.clientedao.listarClientes() 
        if datos:
            contador = self.tabla_consulta.setRowCount(len(datos))
            fila = 0
            for item in datos:
                self.tabla_consulta.setItem(fila , 0 , QtWidgets.QTableWidgetItem(str(item[1])))    # Teléfono
                self.tabla_consulta.setItem(fila , 1 , QtWidgets.QTableWidgetItem(str(item[2])))    # Nombre
                self.tabla_consulta.setItem(fila , 2 , QtWidgets.QTableWidgetItem(str(item[3])))    # Correo Electrónico
                self.tabla_consulta.setItem(fila , 3 , QtWidgets.QTableWidgetItem(str(item[4])))    # Dirección
                fila += 1
    
    def limpiar_cliente(self):
        # Limpiar campos de búsqueda
        self.numero_buscar.clear()
        self.nombre_buscar.clear()
        self.correo_buscar.clear()
        self.direccion_buscar.clear()
        
    def buscar_cliente(self, numero):
        # Buscar cliente por numero y retornar los datos
        self.clientedao.cliente.numero = numero
        filas = self.clientedao.buscarCliente()
        
        if filas and len(filas) > 0:
            cliente = filas[0]
            return {
                'id_cliente': cliente[0],
                'numero': cliente[1],
                'nombre': cliente[2],
                'correo_electronico': cliente[3],
                'direccion': cliente[4]
            }
        return None
    
    def buscar_cliente_actualizar(self):
        # Buscar cliente para actualizar
        numero = self.numero_actualizar.text().strip()
        if not numero:
            QtWidgets.QMessageBox.warning(self, "Advertencia", "Ingrese un numero para buscar")
            return
        
        cliente = self.buscar_cliente(numero)
        if cliente:
            self.nombre_actualizar.setText(cliente['nombre'])
            self.correo_actualizar.setText(cliente['correo_electronico'])
            self.direccion_actualizar.setText(cliente['direccion'])
            # Guardar ID del cliente para la actualización
            self.cliente_actualizar_numero = cliente['numero']
        else:
            QtWidgets.QMessageBox.warning(self, "Advertencia", "cliente no encontrado")
            self.limpiar_campos_actualizar()
    
    def buscar_cliente_eliminar(self):
        # Buscar cliente para eliminar
        numero = self.numero_eliminar.text().strip()
        if not numero:
            QtWidgets.QMessageBox.warning(self, "Advertencia", "Ingrese un numero para buscar")
            return
        
        cliente = self.buscar_cliente(numero)
        if cliente:
            self.nombre_eliminar.setText(cliente['nombre'])
            self.correo_eliminar.setText(cliente['correo_electronico'])
            self.direccion_eliminar.setText(cliente['direccion'])
            self.cliente_eliminar_numero = cliente['numero']
        else:
            QtWidgets.QMessageBox.warning(self, "Advertencia", "cliente no encontrado")
            self.limpiar_campos_eliminar()
    
    def buscar_cliente_buscar(self):
        # Buscar cliente en página de búsqueda
        numero = self.numero_buscar.text().strip()
        if not numero:
            QtWidgets.QMessageBox.warning(self, "Advertencia", "Ingrese un numero para buscar")
            return
        
        cliente = self.buscar_cliente(numero)
        if cliente:
            self.nombre_buscar.setText(cliente['nombre'])
            self.correo_buscar.setText(cliente['correo_electronico'])
            self.direccion_buscar.setText(cliente['direccion'])
        else:
            QtWidgets.QMessageBox.warning(self, "Advertencia", "cliente no encontrado")
            self.limpiar_campos_buscar()
                    
    def guardar_cliente(self):
        try:
            # Validar campos
            if not all([self.numero_agregar.text(), self.nombre_agregar.text(), 
                       self.correo_agregar.text(), self.direccion_agregar.text()]):
                QtWidgets.QMessageBox.warning(self, "Advertencia", "Todos los campos son obligatorios")
                return

            # Asignar valores al cliente
            self.clientedao.cliente.numero = self.numero_agregar.text()
            self.clientedao.cliente.nombre = self.nombre_agregar.text()
            self.clientedao.cliente.correo_electronico = self.correo_agregar.text()
            self.clientedao.cliente.direccion = self.direccion_agregar.text()
            # Guardar cliente
            self.clientedao.guardarCliente()
            
            QtWidgets.QMessageBox.information(self, "Éxito", "cliente guardado correctamente")
            self.limpiar_campos_agregar()
            self.actualizar_tabla()
            
        except Exception as e:
            QtWidgets.QMessageBox.critical(self, "Error", f"Error al guardar cliente: {str(e)}")
        

    def actualizar_cliente(self):
        #Actualizar cliente existente
        try:
            # Verificar que se haya buscado un cliente primero
            if not hasattr(self, 'cliente_actualizar_numero'):
                QtWidgets.QMessageBox.warning(self, "Advertencia", "Primero busque un cliente para actualizar")
                return
            
            # Validar campos
            if not all([self.numero_actualizar.text(), self.nombre_actualizar.text(), 
                       self.correo_actualizar.text(), self.direccion_actualizar.text()]):
                QtWidgets.QMessageBox.warning(self, "Advertencia", "Todos los campos son obligatorios")
                return
            
            # Asignar valores al cliente
            self.clientedao.cliente.numero = self.numero_actualizar.text()
            self.clientedao.cliente.nombre = self.nombre_actualizar.text()
            self.clientedao.cliente.correo_electronico = self.correo_actualizar.text()
            self.clientedao.cliente.direccion = self.direccion_actualizar.text()
            
            # Actualizar cliente
            self.clientedao.actualizarCliente()
            
            # Mostrar mensaje de éxito
            QtWidgets.QMessageBox.information(self, "Éxito", "cliente actualizado correctamente")
            
            # Limpiar campos y actualizar tabla
            self.limpiar_campos_actualizar()
            self.actualizar_tabla()
            delattr(self, 'cliente_actualizar_numero')
            
        except ValueError:
            QtWidgets.QMessageBox.warning(self, "Error", "correo y direccion deben ser valores válidos")
        except Exception as e:
            QtWidgets.QMessageBox.critical(self, "Error", f"Error al actualizar cliente: {str(e)}")
                
    
    
    def eliminar_cliente(self):
        try:
            # Verificar que se haya buscado un cliente primero
            if not hasattr(self, 'cliente_eliminar_numero'):
                QtWidgets.QMessageBox.warning(self, "Advertencia", "Primero busque un cliente para eliminar")
                return
            
            # Confirmar eliminación
            respuesta = QtWidgets.QMessageBox.question(
                self, "Confirmar", 
                "¿Está seguro de que desea eliminar este cliente?",
                QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No
            )
            
            if respuesta == QtWidgets.QMessageBox.Yes:
                # Asignar ID del cliente
                self.clientedao.cliente.numero = self.cliente_eliminar_numero
                
                # Eliminar cliente
                self.clientedao.eliminarCliente()
                
                # Mostrar mensaje de éxito
                QtWidgets.QMessageBox.information(self, "Éxito", "cliente eliminado correctamente")
                
                # Limpiar campos y actualizar tabla
                self.limpiar_campos_eliminar()
                self.actualizar_tabla()
                delattr(self, 'cliente_eliminar_numero')
                
        except Exception as e:
            QtWidgets.QMessageBox.critical(self, "Error", f"Error al eliminar cliente: {str(e)}")
    
    def limpiar_campos_actualizar(self):
        # Limpiar campos de actualizar
        self.numero_actualizar.clear()
        self.nombre_actualizar.clear()
        self.correo_actualizar.clear()
        self.direccion_actualizar.clear()
    
    def limpiar_campos_eliminar(self):
        # Limpiar campos de eliminar
        self.numero_eliminar.clear()
        self.nombre_eliminar.clear()
        self.correo_eliminar.clear()
        self.direccion_eliminar.clear()
    
    def limpiar_campos_buscar(self):
        # Limpiar campos de buscar
        self.numero_buscar.clear()
        self.nombre_buscar.clear()
        self.correo_buscar.clear()
        self.direccion_buscar.clear()
    
    def limpiar_campos_agregar(self):
        # Limpiar campos de agregar
        self.numero_agregar.clear()
        self.nombre_agregar.clear()
        self.correo_agregar.clear()
        self.direccion_agregar.clear()
        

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