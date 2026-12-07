
from PyQt6.QtWidgets import QFrame, QLabel, QLineEdit, QHBoxLayout, QVBoxLayout


class CardApp(QFrame):

    def __init__(self):
        super().__init__()

        self.initUI()
        self.set_defaults()
        self.show()


    def initUI(self):

        self.resize(500, 200)
        self.move(300, 200)

        self.setWindowTitle('Business Card App')

        # add objects
        vlyt = QVBoxLayout(self)

        # ... First Row
        hlyt = QHBoxLayout()
        vlyt.addLayout(hlyt)

        LB_name = QLabel("Name:")
        hlyt.addWidget(LB_name)

        LE_name = QLineEdit()
        hlyt.addWidget(LE_name)

        # ... Second ROW
        hlyt = QHBoxLayout()
        vlyt.addLayout(hlyt)

        LB_address = QLabel("Address:")
        hlyt.addWidget(LB_address)

        LE_address = QLineEdit()
        hlyt.addWidget(LE_address)

    def set_defaults(self):
        pass