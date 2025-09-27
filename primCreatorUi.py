try:
	from PySide6 import QtCore, QtGui, QtWidgets
	from shiboken6 import wrapInstance
except:
	from PySide2 import QtCore, QtGui, QtWidgets
	from shiboken2 import wrapInstance

import maya.OpenMayaUi as omui

class  Mywidget(QtWidgets.QDialog):
	"""docstring for  Mywidget"""
	def __init__(self, parent=None):
		super().__init__(parent)
		self.resize(300,300)
		self.setWindowTitle('Primitive Creator') 

def run():
	global ui

	try:
		ui.close()
	except:
		pass

	ptr = wrapInstance(int(omui.MQutil.mainWindow()), QtWidgets.QtWidget)
	ui = Mywidget(parent=ptr)
	ui.show()