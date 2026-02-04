import sys
from PyQt6.QtWidgets import QWidget,QApplication,QGridLayout,QLabel,QPushButton
from PyQt6.QtCore import Qt

class Window(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Calculator") 

        #create label to display rersult
        self.display=QLabel()
        self.display.setText("0")
        self.display.setAlignment(Qt.AlignmentFlag.AlignRight)

        #now this widget is created , we need to add it to the layout given belo
        
        #create number button and store those button inside an array
        self.buttons= [QPushButton(str(i)) for i in range(10)]

        #now add these button to layout below
        #loop through every button and attach the number button clicked method to it
        for button in self.buttons:
            button.clicked.connect(self.number_button_clicked)

        #create the operayer buttons
        self.operators=["+","-","*","/"]
        self.operator_buttons = [QPushButton(op) for op in self.operators]

        #add operator button layout 
        for button in self.operator_buttons:
            button.clicked.connect(self.operator_button_clicked)

        #crerate clear and equal button
        self.equal_button = QPushButton("=")
        self.equal_button.clicked.connect(self.calculate)
        self.clear_button=QPushButton("C")
        self.clear_button.clicked.connect(self.clear)

        #create a layout to add these button
        layout = QGridLayout()
        #add the display widgets to the layout
        layout.addWidget(self.display,0,0,1,4)
        #add widgets (widgets,row,col,rowspan,colspan)

        #adding the number button to the layout
        #loop through each button first
        #i gives the index value of the button
        for i ,button in enumerate(self.buttons):
            #divmod gives back quotitent and remainder
            row,col=divmod(i,3)
            #we divide the index of a button with 3 as we want to span 3 column for button
            #if we want buttons to 4 columns we divided by 4 in above divmod
            layout.addWidget(button,row+1,col)

            #Adding operator buttons
            for i ,op_button in enumerate(self.operator_buttons):
                layout.addWidget(op_button,i+1,3)

            #add = and c button
            layout.addWidget(self.clear_button,4,2)
            layout.addWidget(self.equal_button,4,1)

            self.setLayout(layout)

            #create three variables , current input , previous input, and current operator
            self.current_input="0"
            self.previous_input=""
            self.current_operator=""

    #create a method for number button clicked
    def number_button_clicked(self):
        #get text from button being clicked
        digit = self.sender().text()

        if self.current_input=="0":
            self.current_input=digit
        else:
            self.current_input +=digit
        self.display.setText(self.current_input)  

    #create  a method for operator button clicked
    def operator_button_clicked(self):
        #get the text from operator button
        operator = self.sender().text()
        if self.current_operator=='':
            self.previous_input=self.current_input
            self.current_input="0"
            self.current_operator=operator
            print("current operator empty")
        else:
            #call the calculater method here
            print("current operator not empty")
            self.calculate()
            self.current_input="0"
            self.previous_input=""
            self.current_operator=""

    def calculate(self):
        if self.current_operator=="+":
            result = str(float(self.previous_input)+float(self.current_input))
        elif self.current_operator=="-":
            result = str(float(self.previous_input)-float(self.current_input))
        elif self.current_operator=="*":
            result = str(float(self.previous_input)*float(self.current_input))
        elif self.current_operator=="/":
            if self.current_input=='0':
                print("division not possible")
            else:
                result = str(float(self.previous_input)/float(self.current_input))        

        else :
            result= self.current_input
        self.display.setText(result)
        self.current_input=result
        self.current_operator =""

    def clear(self):
        self.current_input="0"
        self.previous_input=""
        self.current_operator=""   
        self.display.setText(self.current_input) 

app =QApplication(sys.argv)
window=Window()
window.show()
sys.exit(app.exec())            

    
            
            



       
