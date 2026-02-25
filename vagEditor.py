import sys
import os
from os.path import expanduser
import wave
import pyaudio
import time
#import re
from PySide2.QtWidgets import (QMainWindow,QApplication,QFrame,QAction,QVBoxLayout,QHBoxLayout,QGridLayout,QGroupBox,QListWidget,
                                QPushButton,QLabel,QLineEdit,
                                QFileDialog,QProgressBar,QMessageBox)
from PySide2.QtGui import Qt#QPixmap
from PySide2.QtGui import QIcon
from PySide2.QtCore import QCoreApplication

#from functools import partial
#from PySide2 import QtCore
def resolver_ruta(ruta_relativa):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS,ruta_relativa)
    return os.path.join(os.path.abspath('.'), ruta_relativa)

class Aplication(QMainWindow):
    
    def __init__(self):
        
        super(Aplication, self).__init__()
        #iconos#
        self.icon = resolver_ruta('ico64x64.ico')
        #icon = 'ico64x64.png'
        #self.setWindowTitle('Icon')
        self.setWindowIcon(QIcon(self.icon))
        
        self.resize(880,600)
            
        self.setWindowTitle("D.O.N Vag editor 1.1")
        #
        self.menu_bar()
        self.pes_1()

        self.listWidget.itemClicked.connect(self.clicked_listbox)
        #self.listWidget.itemPressed.connect(self.clicked_listbox)
        self.btnExportVag.clicked.connect(self.export_vag)
        self.btnExportAllVag.clicked.connect(self.export_all_vag)
        self.btnRempVagSel.clicked.connect(self.reemp_vag)
        self.btnPlayWav.clicked.connect(self.play_wav)
        self.btnStopWav.clicked.connect(self.stop_wav)
        #self.btnImportVag.setEnabled(False)
        self.btnPlayWav.setEnabled(False)
        self.btnStopWav.setEnabled(False)
    
    def pes_1(self):
        #Frame contnedor and layout
        self.contFr = QFrame(self)
        self.setCentralWidget(self.contFr)
        self.lytVent = QHBoxLayout(self.contFr)
        self.lytVent.setContentsMargins(0,0,0,0)
        self.lytVent.setSpacing(0)
        #GroupBox Contenedor and layouts
        self.groupBox = QGroupBox('Groupbox')
        self.lytgroupBox = QHBoxLayout(self.groupBox)

        #Frame de GroupBox izq
        self.frIzq = QFrame()
        self.lytfrIzq = QVBoxLayout(self.frIzq)
        self.lytgroupBox.addWidget(self.frIzq)
        #listbox
        self.listWidget = QListWidget()
        self.lytfrIzq.addWidget(self.listWidget)


        #Frame de GroupBox der
        self.frDer = QFrame()
        self.lytfrDer = QGridLayout(self.frDer)
        self.lytgroupBox.addWidget(self.frDer)
        
        #lbl
        lblOffsetIn = QLabel("Offset Start")
        lblOffsetIn.setFixedHeight(15)
        self.lytfrDer.addWidget(lblOffsetIn, 0,0, 1,1)
        lblOffsetFin = QLabel("Offset End")
        lblOffsetFin.setFixedHeight(15)
        self.lytfrDer.addWidget(lblOffsetFin, 0,1, 1,1)
        #entry
        self.lineEditStart = QLineEdit("")
        self.lytfrDer.addWidget(self.lineEditStart, 1,0, 1,1)
        self.lineEditEnd = QLineEdit("")
        self.lytfrDer.addWidget(self.lineEditEnd, 1,1, 1,1)
        #btn
        self.btnExportVag = QPushButton("Exportar vag Seleccionado")
        self.lytfrDer.addWidget(self.btnExportVag, 2,0, 1,1)
        self.btnExportAllVag = QPushButton("Exportar Todos 'vag'")
        self.lytfrDer.addWidget(self.btnExportAllVag, 2,1, 1,1)##################
        self.btnRempVagSel = QPushButton("Reemplazar vag Seleccionado")
        self.lytfrDer.addWidget(self.btnRempVagSel, 3,0, 1,2)
        
        self.btnPlayWav = QPushButton("Play")
        self.lytfrDer.addWidget(self.btnPlayWav, 5,0, 1,1)
        self.btnStopWav = QPushButton("Stop")
        self.lytfrDer.addWidget(self.btnStopWav, 5,1, 1,1)

        #Progres bar
        self.ProgessBar = QProgressBar()
        self.ProgessBar.setValue(0)
        self.ProgessBar.setAlignment(Qt.AlignCenter)
        self.lytfrDer.addWidget(self.ProgessBar, 4,0, 1,2)

        #self.lytfrDer.addStretch(1)
        #self.lytfrDer.rowStretch(10)

        self.lytVent.addWidget(self.groupBox)

    def menu_bar(self):
        menubar = self.menuBar()
        fileMenu = menubar.addMenu('Archivo')
        #editMenu = menubar.addMenu('Edit')
        self.resize(500, 500)

        openAction = QAction('Abrir Archivo', self)  
        openAction.triggered.connect(self.open_file) 
        fileMenu.addAction(openAction)

        saveAction = QAction('Guardar Archivo', self)  
        saveAction.triggered.connect(self.guardar_como) 
        fileMenu.addAction(saveAction)

        closeAction = QAction('Salir', self)  
        closeAction.triggered.connect(self.close) 
        fileMenu.addAction(closeAction)
        self.label = QLabel()
        self.setCentralWidget(self.label)

        #indo
        helpMenu = menubar.addMenu("&Help")
        openAction = QAction('Info', self)  
        openAction.triggered.connect(self.info) 
        helpMenu.addAction(openAction)


    def info(self):
        print("info")
        msg = QMessageBox()
        msg.setWindowIcon(QIcon('ico64x64.ico'))###
        msg.setIcon(QMessageBox.Information)
        msg.setText("App: D.O.N Vag editor.\n\nVersion: 1.0.\n\nBy: Nelson.\n\nCreditos: Lord Izen(informacion) ,Kaiba(icono).")
        msg.setWindowTitle("Information MessageBox")
        msg.setStandardButtons(QMessageBox.Ok)
        ###
        msg.setStyleSheet("text-align:center; ")#color: red;
        # start the app
        retval = msg.exec_()
        
    def open_file(self):       
        #direccion = Ruta(False); direccion = direccion.direccion
        #self.modoCarp = 0
        print('abrir')
        option = QFileDialog.Options()
        #nameOpen = QFileDialog.getOpenFileName(self, 'Guardar Como', "AllFiles(*)", options=option)
        #nameOpen = QFileDialog.getOpenFileName(self, "Abrir Como", direccion, "Archivo Unk(*.unk);; AllFiles()")
        nameOpen = QFileDialog.getOpenFileName(self,"Open File", "","All Files (*);;Vag Files (*.vag)", options=option)
        if nameOpen != ('', ''):
            path = nameOpen[0]
            sep = os.path.basename(path)
            self.groupBox.setTitle(f"Archivo 1: {sep}")
            archivo = open(path, 'rb+')
            self.datotemp = archivo.read()
            archivo.close()
            self.ProgessBar.setValue(0)
            self.listWidget.clear()
            self.data()

            #Activar btn Play
            self.btnPlayWav.setEnabled(True)
            self.btnStopWav.setEnabled(True)
            #guardar nueva direccion#
            #direccion = Ruta(True,path)
            #print(os.path.dirname(path))
        else:
            print('Cancelado')

    def guardar_como(self):
        print('Guardar Como')
        option = QFileDialog.Options()
        #nameSave = QFileDialog.getSaveFileName(self, 'Guardar Como', 'Unk files', '(*.unk)', options=option)
        nameSave = QFileDialog.getSaveFileName(self, 'Guardar Como',"", "unknown (*.unk);;All Files (*)", options=option)
        if nameSave != ('', ''):
            pathSave = nameSave[0]
            archivo = open(pathSave, 'wb+')
            archivo.write(self.datotemp)
            archivo.close()
        else:
            print('Cancelado')

    def data(self):
        ###vag###
        self.inVag = int.from_bytes(self.datotemp[28:32], "little")
        self.finVag = int.from_bytes(self.datotemp[self.inVag+12:self.inVag+16], "little")+self.inVag
        self.vag = self.datotemp[self.inVag:self.finVag] #parrafo con todos los vags
        #print(self.inVag)
        #print(self.finVag)
        #with open("vagNew.vag","wb") as f:
        #    f.write(vag)
        self.offsetInCantVag = int.from_bytes(self.datotemp[184:188], "little") #offset indice vags
        cantVags = int.from_bytes(self.datotemp[self.offsetInCantVag:self.offsetInCantVag+4], "little")
        self.offsetInVag = self.offsetInCantVag+4
        self.listInVag = []
        self.listFinVag = []
        self.listlenVag = []
        self.listFrameVag = []
        for i in range(cantVags+1):
            #print(self.offsetInVag+12)
            vagOffsetIn = int.from_bytes(self.datotemp[self.offsetInVag:self.offsetInVag+4], "little")
            vagsizeByte = self.datotemp[self.offsetInVag+12:self.offsetInVag+16]
            vagzise = int.from_bytes(vagsizeByte, "little")
            frame = self.datotemp[self.offsetInVag+8:self.offsetInVag+12][::-1];frame = frame[2:4] + frame[0:2] #b'\xff\xff\xff\xff'
            self.listInVag.append(vagOffsetIn)
            self.listFinVag.append(vagOffsetIn+vagzise)
            self.listFrameVag.append(frame)
            vagsizeByte = vagsizeByte[::-1]; vagsizeByte[2:4] + vagsizeByte[0:2] #inverter
            self.listlenVag.append(vagsizeByte)#vag[self.offsetInVag+12:self.offsetInVag+16]
            self.offsetInVag += 16
        #print(self.listInVag)
        #print(self.listFinVag)
        #print(self.listlenVag)
        #for i in self.listlenVag:
            #print(f"### {i.hex()}")
        #hex_val = 'FFFFFFFF'

        #print(bytes.fromhex(hex_val))
        self.cargar_list_widget(cantVags)
            
    def cargar_list_widget(self,cantVags):
        for i in range(cantVags+1):
            self.listWidget.addItem(f"Vag {i+1}")

    def clicked_listbox(self,item):
        self.ProgessBar.setValue(0)
        self.sel = self.listWidget.currentRow()
        #print(self.sel)
        #print(item.text()) or print(self.listWidget.currentItem().text())
        
        self.lineEditStart.setText(f"{self.listInVag[self.sel]}")
        self.lineEditEnd.setText(f"{self.listFinVag[self.sel]}")

        #convertir vag a wav para reproducir sonido
        encVagFile = b'VAGp\x00\x00\x00 \x00\x00\x00\x00\x00\x00e\xe0\x00\x00V"\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x0010\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
        tam = self.listlenVag[self.sel]
        frame = self.listFrameVag[self.sel]
        #print(frame.hex())
        encVagFile = encVagFile[0:12] + tam + frame + encVagFile[20:len(encVagFile)] #tamaño y frame invertido
        encVagFile = encVagFile[0:32] + self.sel.to_bytes(4, 'little') + encVagFile[36:len(encVagFile)] #nombre
        VagFile = encVagFile + self.vag[self.listInVag[self.sel]:self.listFinVag[self.sel]] #concadenamos enc mas vag
        with open("tools/vagC.vag","wb+") as f:
            f.write(VagFile)
            f.close()
        QCoreApplication.processEvents()
        os.system(f"start tools/vag2wav tools/vagC.vag tools/wavD.wav")
        QCoreApplication.processEvents()

    def export_vag(self):
        try:
            self.ProgessBar.setValue(0)
            self.ProgessBar.setMaximum(100)
            #self.ProgessBar.setFormat(f'Exportando...{0}')

            encVagFile = b'VAGp\x00\x00\x00 \x00\x00\x00\x00\x00\x00e\xe0\x00\x00V"\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x0010\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            tam = self.listlenVag[self.sel]
            frame = self.listFrameVag[self.sel]
            #print(frame.hex())
            encVagFile = encVagFile[0:12] + tam + frame + encVagFile[20:len(encVagFile)] #tamaño y frame invertido
            encVagFile = encVagFile[0:32] + self.sel.to_bytes(4, 'little') + encVagFile[36:len(encVagFile)] #nombre
            VagFile = encVagFile + self.vag[self.listInVag[self.sel]:self.listFinVag[self.sel]] #concadenamos enc mas vag

            
            self.ProgessBar.setValue(100)
            #self.ProgessBar.setFormat(f'Exportando...{100}')

            option = QFileDialog.Options()
            #nameSave = QFileDialog.getSaveFileName(self, 'Guardar Como', "","All Files (*);;Python Files (*.py)", options=option)
            nameSave = QFileDialog.getSaveFileName(self, 'Guardar Como', "","Vag Files (*.vag);;All Files (*)", options=option)
            if nameSave != ('', ''):
                pathSave = nameSave[0]
                archivo = open(pathSave, 'wb+')
                archivo.write(VagFile)
                archivo.close()
            else:
                print('Cancelado')
        except Exception as er:
            #print(f"El error esta aqui: {er}")
            msg = QMessageBox()
            msg.setIcon(QMessageBox.Question)#Information Critical Warning Question
        
            # setting message for Message Box
            msg.setText(f"{er}")
            
            # setting Message box window title
            msg.setWindowTitle("Information MessageBox")
            
            # declaring buttons on Message Box
            msg.setStandardButtons(QMessageBox.Ok)

            msg.setWindowIcon(QIcon(self.icon))
            # start the app
            retval = msg.exec_()

    def export_all_vag(self):
        try:
            cantVags = int.from_bytes(self.datotemp[self.offsetInCantVag:self.offsetInCantVag+4], "little")
            cantVags = cantVags+1
            self.ProgessBar.setMaximum(cantVags)

            nameSave = QFileDialog.getExistingDirectory(None, 'Select a folder:', expanduser("~"))
            if nameSave != (''):

                for i in range(cantVags):
                    self.ProgessBar.setValue(i+1)
                    #self.ProgessBar.setMaximum(100)
                    #self.ProgessBar.setFormat(f'Exportando...{i+1}')

                    encVagFile = b'VAGp\x00\x00\x00 \x00\x00\x00\x00\x00\x00e\xe0\x00\x00V"\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x0010\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
                    tam = self.listlenVag[i]
                    frame = self.listFrameVag[i]
                    #print(frame.hex())
                    encVagFile = encVagFile[0:12] + tam + frame + encVagFile[20:len(encVagFile)] #tamaño y frame invertido
                    encVagFile = encVagFile[0:32] + i.to_bytes(4, 'little') + encVagFile[36:len(encVagFile)] #nombre
                    VagFile = encVagFile + self.vag[self.listInVag[i]:self.listFinVag[i]] #concadenamos enc mas vag
                    #with open(f"Vag {i+1}.vag","wb") as f:
                    #    f.write(VagFile)

                    pathSave = f"{nameSave}/Vag {i+1}.vag"
                    archivo = open(pathSave, 'wb+')
                    archivo.write(VagFile)
                    archivo.close()
            else:
                print('Cancelado')

        except Exception as er:
            
            #print(f"El error esta aqui: {er}")
            msg = QMessageBox()
            msg.setIcon(QMessageBox.Question)#Information Critical Warning Question
        
            # setting message for Message Box
            msg.setText(f"{er}")
            
            # setting Message box window title
            msg.setWindowTitle("Critical MessageBox")
            
            # declaring buttons on Message Box
            msg.setStandardButtons(QMessageBox.Ok)
            msg.setWindowIcon(QIcon(self.icon))
            # start the app
            retval = msg.exec_()

    def reemp_vag(self):
        try:
            self.ProgessBar.setValue(0)
            self.ProgessBar.setMaximum(100)

            option = QFileDialog.Options()
            nameOpen = QFileDialog.getOpenFileName(self,"Abrir vag", "","Vag Files (*.vag);;All Files (*)", options=option)
            if nameOpen != ('', ''):
                path = nameOpen[0]
                sep = os.path.basename(path)
                #self.groupBox.setTitle(f"Archivo 1: {sep}")
                archivo = open(path, 'rb+')
                file = archivo.read()
                archivo.close()
                #print(file)
                #print(self.vag)
                #print(len(self.vag))
                #print(len(archivo))
                #fin = len(self.vag)
                #reemplazamos seleccionado por nuevo vag
                #parr vag               inicio vag list             vag new                     fin vag                         
                self.vag = self.vag[0:self.listInVag[self.sel]] + file[48:len(file)] + self.vag[self.listFinVag[self.sel]:len(self.vag)]
                indice12vag = len(self.vag).to_bytes(4, 'little')
                self.vag = self.vag[0:12] + indice12vag + self.vag[16:len(self.vag)]
                
                #reparamos indices
                #print(self.listlenVag[0][::-1].hex())
                tamVagSel = int.from_bytes(self.listlenVag[0][::-1], "little")
                tamVagNew = len(file)-48
                #print(f"viejo: {tamVagSel} nuevo: {tamVagNew}")
                #resto = tamVagSel-tamVagNew
                cantVags = int.from_bytes(self.datotemp[self.offsetInCantVag:self.offsetInCantVag+4], "little")
                inicio = self.offsetInCantVag+4#inicio indice vags
                inicio = inicio + (self.sel*16) #posicion indice de vag a reparar
                fecuencia = file[18:20]+file[16:18] #frecuencia vag new
                cont = 0
                #print("####")
                #print(len(file))
                #print(tamVagNew)
                #print(tamVagNew.to_bytes(4, 'little'))
                self.datotemp = self.datotemp[0:24] + indice12vag + self.datotemp[28:len(self.datotemp)] #reparando indice 24:28
                for i in range(cantVags+1):#self.sel,
                    #print(f"#### i: {i} sel: {self.sel} ####")
                    if i < self.sel:
                        pass
                        #print("ignorar")
                    elif cont == self.sel:
                        #print(f"start {i}")
                        #no reparar inicio
                        #reparar tam
                        self.datotemp = self.datotemp[0:inicio+12] + tamVagNew.to_bytes(4, 'little') + self.datotemp[inicio+16:len(self.datotemp)]#reparado indice tam vag
                        #reparar frecuencia
                        #print(f"frecuencia vieja {fecuencia.hex()}")
                        self.datotemp = self.datotemp[0:inicio+8] + fecuencia[::-1] + self.datotemp[inicio+12:len(self.datotemp)]#reparado frecuencia tam vag
                        inicio += 16
                    else:
                        #offset tam
                        tam = int.from_bytes(self.datotemp[inicio-4:inicio], "little")
                        offsetAnt = int.from_bytes(self.datotemp[inicio-16:inicio-12], "little")
                        reparador = tam+offsetAnt
                        #print(f"siguiente {i}")
                        #inn = int.from_bytes(self.datotemp[inicio:inicio+4], "little")
                        #reparador = inn-resto
                        #print(f"in: {inn} resto: {resto} reparador: {reparador}")
                        #reparador  = reparador.to_bytes(4, 'little')
                        #reparar inicio
                        self.datotemp = self.datotemp[0:inicio] + reparador.to_bytes(4, 'little') + self.datotemp[inicio+4:len(self.datotemp)]#reparado indice inicio vag
                        #no reparar tamaño
                        #no reemplazar frecuencia
                        inicio += 16
                    cont += 1

                #agregar parr vag al file
                self.datotemp = self.datotemp[0:self.inVag] + self.vag + self.datotemp[self.finVag:len(self.datotemp)]
                
                self.datotemp = self.datotemp[0:12] + len(self.datotemp).to_bytes(4, 'little') + self.datotemp[16:len(self.datotemp)]
                #actualizat
                self.ProgessBar.setValue(100)
                self.listWidget.clear()
                self.data()

        
            else:
                print('Cancelado')       
        except Exception as er:
            
            #print(f"El error esta aqui: {er}")
            msg = QMessageBox()
            msg.setIcon(QMessageBox.Question)#Information Critical Warning Question
        
            # setting message for Message Box
            msg.setText(f"{er}")
            
            # setting Message box window title
            msg.setWindowTitle("Critical MessageBox")
            
            # declaring buttons on Message Box
            msg.setStandardButtons(QMessageBox.Ok)
            msg.setWindowIcon(QIcon(self.icon))
            # start the app
            retval = msg.exec_()

    def play_wav(self):
        self.playing = True
        # length of data to read.
        chunk = 1024
        # open the file for reading.
        wf = wave.open("tools/wavD.wav", 'rb')
        # create an audio object
        p = pyaudio.PyAudio()

        # open stream based on the wave object which has been input.
        stream = p.open(format =
                        p.get_format_from_width(wf.getsampwidth()),
                        channels = wf.getnchannels(),
                        rate = wf.getframerate(),
                        output = True)
        # read data (based on the chunk size)
        data = wf.readframes(chunk)
        #while data:
        #    # writing to the stream is what *actually* plays the sound.
        #    stream.write(data)
        #    data = wf.readframes(chunk)
        chunk_total = 0
        while data:
            QCoreApplication.processEvents()
            chunk_total += chunk
            stream.write(data)
            data = wf.readframes(chunk)
            self.current_sec = chunk_total/wf.getframerate()
            if self.playing == False:
                break
        
        self.playing = False
        stream.close()   
        p.terminate()

    def stop_wav(self):
        self.playing = False



if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = Aplication()
    window.show()
    sys.exit(app.exec_())
