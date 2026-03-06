import sys
import os
os.add_dll_directory(r"F:\ProgramFiles\PostgreSQL\10\bin")
import psycopg2
import psycopg2
from PyQt5 import QtCore, QtGui, QtWidgets


class LoginApp(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        self.drag_position = None
        self.setupUi(self)
        self.pushButton_L_sure.clicked.connect(self.login)
        self.pushButton_R_sure.clicked.connect(self.register)
        self.pushButton_Login.clicked.connect(self.show_login_page)
        self.pushButton_Register.clicked.connect(self.show_register_page)

    def setupUi(self, loginWindow):
        loginWindow.setObjectName("loginWindow")
        loginWindow.resize(749, 519)
        # 设置窗口无边框且背景透明
        loginWindow.setWindowFlags(QtCore.Qt.FramelessWindowHint)
        loginWindow.setAttribute(QtCore.Qt.WA_TranslucentBackground)

        self.centralwidget = QtWidgets.QWidget(loginWindow)
        self.centralwidget.setObjectName("centralwidget")

        # 右侧白色渐变背景框架
        self.frame_2 = QtWidgets.QFrame(self.centralwidget)
        # 假设上下各小 10 像素，高度减少 20 像素，垂直位置向下偏移 10 像素
        self.frame_2.setGeometry(QtCore.QRect(360, 6, 391, 509))
        self.frame_2.setStyleSheet("#frame_2 {"
                                   "background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:0.5, y2:1, stop:0 rgba(240, 248, 255, 255), stop:1 rgba(255, 255, 255, 255));"
                                   "border-top-right-radius: 20px;"
                                   "border-bottom-right-radius: 20px;"
                                   "}")
        self.frame_2.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_2.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_2.setObjectName("frame_2")

        # 右上角关闭按钮
        self.pushButton = QtWidgets.QPushButton(self.frame_2)
        self.pushButton.setGeometry(QtCore.QRect(340, 2, 51, 31))
        self.pushButton.setStyleSheet("QPushButton {"
                                      "border: none;"
                                      "background-color: rgba(255, 255, 255, 0);"
                                      "} "
                                      "QPushButton:hover {"
                                      "background-color: rgba(230, 230, 230, 255);"
                                      "}")
        self.pushButton.setText("")
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap("icon/cancel.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.pushButton.setIcon(icon)
        self.pushButton.setIconSize(QtCore.QSize(25, 25))
        self.pushButton.setObjectName("pushButton")

        # 内部框架，放置登录和注册相关部件
        self.frame_3 = QtWidgets.QFrame(self.frame_2)
        self.frame_3.setGeometry(QtCore.QRect(20, 30, 355, 451))
        self.frame_3.setMinimumSize(QtCore.QSize(355, 391))
        self.frame_3.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_3.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_3.setObjectName("frame_3")

        self.verticalLayout = QtWidgets.QVBoxLayout(self.frame_3)
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout.setSpacing(0)
        self.verticalLayout.setObjectName("verticalLayout")

        # 主要操作区域框架
        self.frame_4 = QtWidgets.QFrame(self.frame_3)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Preferred, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(10)
        sizePolicy.setHeightForWidth(self.frame_4.sizePolicy().hasHeightForWidth())
        self.frame_4.setSizePolicy(sizePolicy)
        self.frame_4.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_4.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_4.setObjectName("frame_4")

        self.verticalLayout_3 = QtWidgets.QVBoxLayout(self.frame_4)
        self.verticalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_3.setSpacing(0)
        self.verticalLayout_3.setObjectName("verticalLayout_3")

        # 账号密码输入及按钮所在框架
        self.frame_6 = QtWidgets.QFrame(self.frame_4)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Preferred, QtWidgets.QSizePolicy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(9)
        sizePolicy.setHeightForWidth(self.frame_6.sizePolicy().hasHeightForWidth())
        self.frame_6.setSizePolicy(sizePolicy)
        self.frame_6.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_6.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_6.setObjectName("frame_6")

        self.verticalLayout_4 = QtWidgets.QVBoxLayout(self.frame_6)
        self.verticalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_4.setSpacing(0)
        self.verticalLayout_4.setObjectName("verticalLayout_4")

        # 堆叠式部件，用于切换登录和注册页面
        self.stackedWidget_2 = QtWidgets.QStackedWidget(self.frame_6)
        self.stackedWidget_2.setStyleSheet("QLineEdit {"
                                           "background-color: rgba(240, 248, 255, 255);"
                                           "border: 1px solid #DCDCDC;"
                                           "border-radius: 5px;"
                                           "padding: 5px;"
                                           "}"
                                           "QPushButton {"
                                           "background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:0.5, y2:1, stop:0 rgba(135, 206, 250, 255), stop:1 rgba(240, 248, 255, 255));"
                                           "color: rgb(0, 0, 0);"
                                           "border-radius: 7px;"
                                           "padding: 5px 10px;"
                                           "}"
                                           "QPushButton:pressed {"
                                           "background-color: rgba(100, 190, 240, 255);"
                                           "padding-top: 6px;"
                                           "padding-left: 6px;"
                                           "}")
        self.stackedWidget_2.setObjectName("stackedWidget_2")

        # 登录页面
        self.page_Login = QtWidgets.QWidget()
        self.page_Login.setObjectName("page_Login")
        self.verticalLayout_5 = QtWidgets.QVBoxLayout(self.page_Login)

        self.lineEdit_L_account = QtWidgets.QLineEdit(self.page_Login)
        self.lineEdit_L_account.setMinimumSize(QtCore.QSize(0, 35))
        self.lineEdit_L_account.setPlaceholderText("账号：")
        self.verticalLayout_5.addWidget(self.lineEdit_L_account)

        self.lineEdit_L_password = QtWidgets.QLineEdit(self.page_Login)
        self.lineEdit_L_password.setMinimumSize(QtCore.QSize(0, 35))
        self.lineEdit_L_password.setEchoMode(QtWidgets.QLineEdit.Password)
        self.lineEdit_L_password.setPlaceholderText("密码：")
        self.verticalLayout_5.addWidget(self.lineEdit_L_password)

        self.pushButton_L_sure = QtWidgets.QPushButton(self.page_Login)
        self.pushButton_L_sure.setMinimumSize(QtCore.QSize(40, 35))
        self.pushButton_L_sure.setText("确认")
        self.verticalLayout_5.addWidget(self.pushButton_L_sure)

        self.stackedWidget_2.addWidget(self.page_Login)

        # 注册页面
        self.page_Register = QtWidgets.QWidget()
        self.page_Register.setObjectName("page_Register")
        self.verticalLayout_6 = QtWidgets.QVBoxLayout(self.page_Register)

        self.lineEdit_R_account = QtWidgets.QLineEdit(self.page_Register)
        self.lineEdit_R_account.setMinimumSize(QtCore.QSize(0, 35))
        self.lineEdit_R_account.setPlaceholderText("账号：")
        self.verticalLayout_6.addWidget(self.lineEdit_R_account)

        self.lineEdit_R_password1 = QtWidgets.QLineEdit(self.page_Register)
        self.lineEdit_R_password1.setMinimumSize(QtCore.QSize(0, 35))
        self.lineEdit_R_password1.setPlaceholderText("密码：")
        self.verticalLayout_6.addWidget(self.lineEdit_R_password1)

        self.lineEdit_R_password2 = QtWidgets.QLineEdit(self.page_Register)
        self.lineEdit_R_password2.setMinimumSize(QtCore.QSize(0, 35))
        self.lineEdit_R_password2.setPlaceholderText("确认密码：")
        self.verticalLayout_6.addWidget(self.lineEdit_R_password2)

        self.pushButton_R_sure = QtWidgets.QPushButton(self.page_Register)
        self.pushButton_R_sure.setMinimumSize(QtCore.QSize(0, 35))
        self.pushButton_R_sure.setText("注册")
        self.verticalLayout_6.addWidget(self.pushButton_R_sure)

        self.stackedWidget_2.addWidget(self.page_Register)

        self.verticalLayout_4.addWidget(self.stackedWidget_2)
        self.verticalLayout_3.addWidget(self.frame_6)

        # 切换登录/注册按钮所在框架
        self.frame_7 = QtWidgets.QFrame(self.frame_4)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Preferred, QtWidgets.QSizePolicy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(1)
        sizePolicy.setHeightForWidth(self.frame_7.sizePolicy().hasHeightForWidth())
        self.frame_7.setSizePolicy(sizePolicy)
        self.frame_7.setStyleSheet("QPushButton {"
                                   "background-color: rgba(240, 248, 255, 255);"
                                   "border: 1px solid #DCDCDC;"
                                   "border-radius: 10px;"
                                   "padding: 5px 10px;"
                                   "}"
                                   "QPushButton:pressed {"
                                   "background-color: rgba(230, 230, 230, 255);"
                                   "padding-top: 6px;"
                                   "padding-left: 6px;"
                                   "}")
        self.frame_7.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_7.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_7.setObjectName("frame_7")

        self.horizontalLayout = QtWidgets.QHBoxLayout(self.frame_7)
        self.horizontalLayout.setObjectName("horizontalLayout")

        self.pushButton_Login = QtWidgets.QPushButton(self.frame_7)
        icon1 = QtGui.QIcon()
        icon1.addPixmap(QtGui.QPixmap("icon/move.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.pushButton_Login.setIcon(icon1)
        self.pushButton_Login.setText("登录")
        self.horizontalLayout.addWidget(self.pushButton_Login)

        self.pushButton_Register = QtWidgets.QPushButton(self.frame_7)
        icon2 = QtGui.QIcon()
        icon2.addPixmap(QtGui.QPixmap("icon/chatGroup 2.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.pushButton_Register.setIcon(icon2)
        self.pushButton_Register.setText("注册")
        self.horizontalLayout.addWidget(self.pushButton_Register)

        self.verticalLayout_3.addWidget(self.frame_7)
        self.verticalLayout.addWidget(self.frame_4)

        # 下方辅助框架
        self.frame_5 = QtWidgets.QFrame(self.frame_3)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Preferred, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(1)
        sizePolicy.setHeightForWidth(self.frame_5.sizePolicy().hasHeightForWidth())
        self.frame_5.setSizePolicy(sizePolicy)
        self.frame_5.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_5.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_5.setObjectName("frame_5")

        self.verticalLayout_2 = QtWidgets.QVBoxLayout(self.frame_5)
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_2.setSpacing(0)
        self.verticalLayout_2.setObjectName("verticalLayout_2")

        self.stackedWidget = QtWidgets.QStackedWidget(self.frame_5)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Preferred, QtWidgets.QSizePolicy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.stackedWidget.sizePolicy().hasHeightForWidth())
        self.stackedWidget.setSizePolicy(sizePolicy)
        self.stackedWidget.setObjectName("stackedWidget")

        self.page = QtWidgets.QWidget()
        self.page.setObjectName("page")
        self.stackedWidget.addWidget(self.page)

        self.page_2 = QtWidgets.QWidget()
        self.page_2.setObjectName("page_2")
        self.stackedWidget.addWidget(self.page_2)

        self.verticalLayout_2.addWidget(self.stackedWidget)
        self.verticalLayout.addWidget(self.frame_5)

        # 左侧红色渐变背景框架
        self.frame = QtWidgets.QFrame(self.centralwidget)
        self.frame.setGeometry(QtCore.QRect(0, 0, 370, 520))
        # 添加阴影效果的样式
        shadow_style = "box-shadow: 0px 0px 20px rgba(0, 0, 0, 0);"
        self.frame.setStyleSheet("#frame {"
                                 "background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(135, 206, 250, 255), stop:1 rgba(240, 248, 255, 255));"
                                 "border-top-left-radius: 20px;"
                                 "border-bottom-left-radius: 20px;"
                                 "overflow: hidden; "
                                 + shadow_style +
                                 "}")
        self.frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame.setObjectName("frame")

        self.label = QtWidgets.QLabel(self.frame)
        self.label.setGeometry(QtCore.QRect(30, 60, 311, 121))
        self.label.setStyleSheet("color: rgb(0, 0, 0);"
                                 "font: 18pt \"华文新魏\";"
                                 "")
        self.label.setText("欢迎使用火灾预警系统")
        self.label.setObjectName("label")

        self.label_2 = QtWidgets.QLabel(self.frame)
        self.label_2.setGeometry(QtCore.QRect(60, 260, 211, 81))
        self.label_2.setStyleSheet("color: rgb(0, 0, 0);"
                                   "font: 12pt \"幼圆\";"
                                   "")
        self.label_2.setText("感谢您的使用！！！\n本产品为深度学习产品\n使用YOLOv8-SE模型开发")
        self.label_2.setObjectName("label_2")

        # 移除 setCentralWidget 调用
        # loginWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(loginWindow)
        self.stackedWidget_2.setCurrentIndex(0)
        self.pushButton.clicked.connect(loginWindow.close)
        QtCore.QMetaObject.connectSlotsByName(loginWindow)

    def retranslateUi(self, loginWindow):
        _translate = QtCore.QCoreApplication.translate
        loginWindow.setWindowTitle(_translate("loginWindow", "MainWindow"))

    def login(self):
        account = self.lineEdit_L_account.text()
        password = self.lineEdit_L_password.text()
        # 这里简单假设正确的账号是 'admin'，密码是 '123456'，你可以根据实际情况修改
        account_list=[]
        password_list=[]
        conn = psycopg2.connect(database="DataMy", user="postgres", password="203109",host="127.0.0.1", port="5432")
        cur = conn.cursor()
        cur.execute("select * from users")
        rows = cur.fetchall()   #数据传递
        for row in rows:
            account_list.append(row[0])
            password_list.append(row[1])
        conn.commit()
        conn.close()
        if account and password:
            login_success = False
            for i in range(len(account_list)):
                if account == account_list[i] and password == password_list[i]:
                    login_success = True
                    self.accept()  # 登录成功，关闭对话框并返回 Accepted
                    break

            if not login_success:
                QtWidgets.QMessageBox.warning(self, "登录提示", "账号或密码错误！")
        else:
            QtWidgets.QMessageBox.warning(self, "登录提示", "请输入账号和密码！")


    def register(self):
        account = self.lineEdit_R_account.text()
        password1 = self.lineEdit_R_password1.text()
        password2 = self.lineEdit_R_password2.text()
        if account and password1 and password2:
            if password1 == password2:
                conn = psycopg2.connect(database="DataMy", user="postgres", password="203109", host="127.0.0.1",
                                        port="5432")
                cur = conn.cursor()
                cur.execute("insert into users values (%s, %s)", (account, password1))
                conn.commit()
                conn.close()
                QtWidgets.QMessageBox.information(self, "注册提示", "注册成功！")

            else:
                QtWidgets.QMessageBox.warning(self, "注册提示", "两次输入的密码不一致，请重新输入。")
        else:
            QtWidgets.QMessageBox.warning(self, "注册提示", "请输入账号和密码！")

    def show_login_page(self):
        self.stackedWidget_2.setCurrentIndex(0)

    def show_register_page(self):
        self.stackedWidget_2.setCurrentIndex(1)

    def mousePressEvent(self, event):
        if event.button() == QtCore.Qt.LeftButton:
            self.drag_position = event.globalPos() - self.frameGeometry().topLeft()
            event.accept()

    def mouseMoveEvent(self, event):
        if event.buttons() == QtCore.Qt.LeftButton:
            self.move(event.globalPos() - self.drag_position)
            event.accept()




if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    login_app = LoginApp()
    login_app.show()
    sys.exit(app.exec_())
