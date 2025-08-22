from pypdf import PdfReader
from openpyxl.workbook.workbook import Workbook
from os import listdir

class ParsePdf():
    
    def __init__(self, 
                 dir_path: str = "",
                 file_path: str = ""):
        self.dir_path: str = dir_path 
        self.file_path: str = file_path
        self.files = listdir(self.dir_path)

    
    def dump_payments(self) -> bool:
        ready_payments = list()
        for single_gp in self.files:
            reader = PdfReader(self.dir_path + "/" + single_gp)
            page = reader.pages[0]
            page_str = page.extract_text().replace('\n', ' ')
            gp_number = page_str[page_str.find("№") + 
                3:page_str.find(" ", page_str.find("№") + 3)]
            gp_date = page_str[page_str.find(" ", 
                               page_str.find(gp_number)) + 
                               1:page_str.find(gp_number) + 
                               len(gp_number) + 11]
            gp_octmo = page_str[page_str.find(" ", 
                                page_str.find("18210803010011050110")) +
                                1:page_str.find(" ", 
                                page_str.find("18210803010011050110")) + 9]
            # Extract summ
            gp_sum = page_str[page_str.find("Сумма", page_str.find("Сумма") + 1):]
            gp_sum = gp_sum[gp_sum.find(" ") + 1:]
            gp_sum = gp_sum[:gp_sum.find(" ")].replace('-', ',')
    
            temp_list = [single_gp, gp_number + "_" + gp_date[6:], gp_date, gp_sum, gp_octmo]
            ready_payments.append(temp_list)

        self.__write_table(ready_payments)
        return True 
        

    def __write_table(self, ready_payments: list):
        wb = Workbook()
        ws = wb.active
        ws.cell(row=1, column=1, value="Имя файла")
        ws.cell(row=1, column=2, value="Номер")
        ws.cell(row=1, column=3, value="Дата")
        ws.cell(row=1, column=4, value="Сумма")
        ws.cell(row=1, column=5, value="ОКТМО")


        for i in range(0, len(ready_payments)):
            for j in range(0, len(ready_payments[i])):
                ws.cell(row=i+2, column=j+1, value=ready_payments[i][j])

        wb.save(self.file_path)
            

def LaunchParser(dir_path: str,
                 file_path: str) -> bool:
    task = ParsePdf(dir_path, file_path)
    return task.dump_payments()
