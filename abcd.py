import mysql.connector
from tkinter import *
from tkinter import ttk, messagebox, filedialog
import csv
from PIL import Image, ImageTk

class Prisoner:
    def __init__(self, root):
        self.root = root
        self.root.geometry('1550x800+0+0')
        self.root.title('Prisoner Management System')

        # Variables
        self.var_Case_id = StringVar()
        self.var_prisoner_no = StringVar()
        self.var_name = StringVar()
        self.var_nickname = StringVar()
        self.var_arrest_date = StringVar()
        self.var_date_of_crime = StringVar()
        self.var_address = StringVar()
        self.var_age = StringVar()
        self.var_occupation = StringVar()
        self.var_birthMark = StringVar()
        self.var_crime_type = StringVar()
        self.var_father_name = StringVar()
        self.var_gender = StringVar()
        self.var_wanted = StringVar()
        self.var_photo = StringVar()

        # Title
        lbl_title = Label(self.root, text='PRISONER MANAGEMENT SYSTEM SOFTWARE', font=('system', 40, 'bold'), fg='red', bg='black')
        lbl_title.place(x=0, y=0, width=1530, height=70)

        # Main frame
        Main_frame = Frame(self.root, bd=2, relief=RIDGE, bg='white')
        Main_frame.place(x=10, y=80, width=1500, height=560)

        # Upper frame
        upper_frame = LabelFrame(Main_frame, bd=2, relief=RIDGE, text='Prisoner Information', font=('system', 20, 'bold'), fg='#aaa662', bg='black')
        upper_frame.place(x=5, y=5, width=1485, height=270)

        # Case ID
        lbl_case_id = Label(upper_frame, font=('system', 12, 'bold'), text="Case ID:", fg='red', bg='black')
        lbl_case_id.grid(row=0, column=0, sticky=W, padx=2, pady=7)

        txt_case_id = ttk.Entry(upper_frame, textvariable=self.var_Case_id, width=22, font=('system', 11, 'bold'))
        txt_case_id.grid(row=0, column=1, sticky=W, padx=2, pady=7)

        # Prisoner No
        lbl_prisoner_no = Label(upper_frame, font=('system', 12, 'bold'), text="Prisoner No:", fg='red', bg='black')
        lbl_prisoner_no.grid(row=0, column=2, sticky=W, padx=2, pady=7)

        txt_prisoner_no = ttk.Entry(upper_frame, textvariable=self.var_prisoner_no, width=22, font=('system', 11, 'bold'))
        txt_prisoner_no.grid(row=0, column=3, sticky=W, padx=2, pady=7)

        # Prisoner_name
        lbl_name = Label(upper_frame, font=('system', 12, 'bold'), text="Prisoner_name:", fg='red', bg='black')
        lbl_name.grid(row=1, column=0, sticky=W, padx=2, pady=7)

        txt_name = ttk.Entry(upper_frame, textvariable=self.var_name, width=22, font=('system', 11, 'bold'))
        txt_name.grid(row=1, column=1, sticky=W, padx=2, pady=7)

        # Nickname
        lbl_nickname = Label(upper_frame, font=('system', 12, 'bold'), text="Nickname:", fg='red', bg='black')
        lbl_nickname.grid(row=1, column=2, sticky=W, padx=2, pady=7)

        txt_nickname = ttk.Entry(upper_frame, textvariable=self.var_nickname, width=22, font=('system', 11, 'bold'))
        txt_nickname.grid(row=1, column=3, sticky=W, padx=2, pady=7)

        # Arrest Date
        lbl_arrest_date = Label(upper_frame, font=('system', 12, 'bold'), text="Arrest Date:", fg='red', bg='black')
        lbl_arrest_date.grid(row=2, column=0, sticky=W, padx=2, pady=7)

        txt_arrest_date = ttk.Entry(upper_frame, textvariable=self.var_arrest_date, width=22, font=('system', 11, 'bold'))
        txt_arrest_date.grid(row=2, column=1, sticky=W, padx=2, pady=7)

        # Date of Crime
        lbl_date_of_crime = Label(upper_frame, font=('system', 12, 'bold'), text="Date of Crime:", fg='red', bg='black')
        lbl_date_of_crime.grid(row=2, column=2, sticky=W, padx=2, pady=7)

        txt_date_of_crime = ttk.Entry(upper_frame, textvariable=self.var_date_of_crime, width=22, font=('system', 11, 'bold'))
        txt_date_of_crime.grid(row=2, column=3, sticky=W, padx=2, pady=7)

        # Address
        lbl_address = Label(upper_frame, font=('system', 12, 'bold'), text="Address:", fg='red', bg='black')
        lbl_address.grid(row=3, column=0, sticky=W, padx=2, pady=7)

        txt_address = ttk.Entry(upper_frame, textvariable=self.var_address, width=22, font=('system', 11, 'bold'))
        txt_address.grid(row=3, column=1, sticky=W, padx=2, pady=7)

        # Age
        lbl_age = Label(upper_frame, font=('system', 12, 'bold'), text="Age:", fg='red', bg='black')
        lbl_age.grid(row=3, column=2, sticky=W, padx=2, pady=7)

        txt_age = ttk.Entry(upper_frame, textvariable=self.var_age, width=22, font=('system', 11, 'bold'))
        txt_age.grid(row=3, column=3, sticky=W, padx=2, pady=7)

        # Occupation
        lbl_occupation = Label(upper_frame, font=('system', 12, 'bold'), text="Occupation:", fg='red', bg='black')
        lbl_occupation.grid(row=4, column=0, sticky=W, padx=2, pady=7)

        txt_occupation = ttk.Entry(upper_frame, textvariable=self.var_occupation, width=22, font=('system', 11, 'bold'))
        txt_occupation.grid(row=4, column=1, sticky=W, padx=2, pady=7)

        # Birth Mark
        lbl_birthMark = Label(upper_frame, font=('system', 12, 'bold'), text="Birth Mark:", fg='red', bg='black')
        lbl_birthMark.grid(row=4, column=2, sticky=W, padx=2, pady=7)

        txt_birthMark = ttk.Entry(upper_frame, textvariable=self.var_birthMark, width=22, font=('system', 11, 'bold'))
        txt_birthMark.grid(row=4, column=3, sticky=W, padx=2, pady=7)

        # Crime Type
        lbl_crimeType = Label(upper_frame, font=('system', 12, 'bold'), text="Crime Type:", fg='red', bg='black')
        lbl_crimeType.grid(row=0, column=4, sticky=W, padx=2, pady=7)

        txt_crimeType = ttk.Entry(upper_frame, textvariable=self.var_crime_type, width=22, font=('system', 11, 'bold'))
        txt_crimeType.grid(row=0, column=5, sticky=W, padx=2, pady=7)

        # Father Prisoner_name
        lbl_fatherName = Label(upper_frame, font=('system', 12, 'bold'), text="Father Prisoner_name:", fg='red', bg='black')
        lbl_fatherName.grid(row=1, column=4, sticky=W, padx=2, pady=7)

        txt_fatherName = ttk.Entry(upper_frame, textvariable=self.var_father_name, width=22, font=('system', 11, 'bold'))
        txt_fatherName.grid(row=1, column=5, sticky=W, padx=2, pady=7)

        # Gender
        lbl_gender = Label(upper_frame, font=('system', 12, 'bold'), text="Gender:", fg='red', bg='black')
        lbl_gender.grid(row=2, column=4, sticky=W, padx=2, pady=7)

        combo_gender = ttk.Combobox(upper_frame, textvariable=self.var_gender, font=('system', 11, 'bold'), width=20, state="readonly")
        combo_gender['value'] = ('Male', 'Female', 'Other')
        combo_gender.current(0)
        combo_gender.grid(row=2, column=5, sticky=W, padx=2, pady=7)

        # Wanted
        lbl_wanted = Label(upper_frame, font=('system', 12, 'bold'), text="Wanted:", fg='red', bg='black')
        lbl_wanted.grid(row=3, column=4, sticky=W, padx=2, pady=7)

        combo_wanted = ttk.Combobox(upper_frame, textvariable=self.var_wanted, font=('system', 11, 'bold'), width=20, state="readonly")
        combo_wanted['value'] = ('Yes', 'No')
        combo_wanted.current(0)
        combo_wanted.grid(row=3, column=5, sticky=W, padx=2, pady=7)

        # Photo
        lbl_photo = Label(upper_frame, font=('system', 12, 'bold'), text="Photo:", fg='red', bg='black')
        lbl_photo.grid(row=4, column=4, sticky=W, padx=2, pady=7)

        txt_photo = ttk.Entry(upper_frame, textvariable=self.var_photo, width=22, font=('system', 11, 'bold'))
        txt_photo.grid(row=4, column=5, sticky=W, padx=2, pady=7)

        btn_photo = Button(upper_frame, command=self.upload_photo, text="Upload Photo", font=('system', 11, 'bold'), bg='blue', fg='white')
        btn_photo.grid(row=4, column=6, padx=2, pady=7)

        # Buttons frame
        button_frame = Frame(upper_frame, bd=2, relief=RIDGE, bg='black')
        button_frame.place(x=1270, y=5, width=200, height=230)

        btn_add = Button(button_frame, command=self.add_data, text="Add Record", font=('system', 11, 'bold'), width=14, bg='blue', fg='white')
        btn_add.grid(row=0, column=0, padx=1, pady=5)

        btn_update = Button(button_frame, command=self.update_data, text="Update Record", font=('system', 11, 'bold'), width=14, bg='blue', fg='white')
        btn_update.grid(row=1, column=0, padx=1, pady=5)

        btn_delete = Button(button_frame, command=self.delete_data, text="Delete Record", font=('system', 11, 'bold'), width=14, bg='blue', fg='white')
        btn_delete.grid(row=2, column=0, padx=1, pady=5)

        btn_clear = Button(button_frame, command=self.clear_data, text="Clear Fields", font=('system', 11, 'bold'), width=14, bg='blue', fg='white')
        btn_clear.grid(row=3, column=0, padx=1, pady=5)

        btn_export = Button(button_frame, command=self.export_data, text="Export Data", font=('system', 11, 'bold'), width=14, bg='blue', fg='white')
        btn_export.grid(row=4, column=0, padx=1, pady=5)

        # Lower frame
        lower_frame = LabelFrame(Main_frame, bd=2, relief=RIDGE, text='Prisoner Records', font=('system', 20, 'bold'), fg='#aaa662', bg='black')
        lower_frame.place(x=5, y=280, width=1485, height=270)

        search_frame = LabelFrame(lower_frame, bd=2, relief=RIDGE, text='Search Prisoner Record', font=('system', 12, 'bold'), fg='red', bg='black')
        search_frame.place(x=0, y=0, width=1475, height=60)

        search_by = Label(search_frame, font=('system', 11, 'bold'), text="Search By:", fg='white', bg='red')
        search_by.grid(row=0, column=0, sticky=W, padx=5)

        self.var_com_search = StringVar()
        com_txt_search = ttk.Combobox(search_frame, textvariable=self.var_com_search, font=('system', 11, 'bold'), width=18, state='readonly')
        com_txt_search['value'] = ('Case_id', 'Prisoner_no', 'Prisoner_name')
        com_txt_search.grid(row=0, column=1, sticky=W, padx=5)

        self.var_search = StringVar()
        txt_search = ttk.Entry(search_frame, textvariable=self.var_search, width=18, font=('system', 11, 'bold'))
        txt_search.grid(row=0, column=2, sticky=W, padx=5)

        btn_search = Button(search_frame, command=self.search_data, text="Search", font=('system', 11, 'bold'), width=14, bg='blue', fg='white')
        btn_search.grid(row=0, column=3, padx=5)

        btn_show_all = Button(search_frame, command=self.fetch_data, text="Show All", font=('system', 11, 'bold'), width=14, bg='blue', fg='white')
        btn_show_all.grid(row=0, column=4, padx=5)

        # Table frame
        table_frame = Frame(lower_frame, bd=3, relief=RIDGE)
        table_frame.place(x=0, y=60, width=1475, height=180)

        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)

        self.prisoner_table = ttk.Treeview(table_frame, column=(
            '1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13', '14', '15'), xscrollcommand=scroll_x.set,
                                           yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        scroll_x.config(command=self.prisoner_table.xview)
        scroll_y.config(command=self.prisoner_table.yview)

        self.prisoner_table.heading('1', text='Case ID')
        self.prisoner_table.heading('2', text='Prisoner No')
        self.prisoner_table.heading('3', text='Prisoner_name')
        self.prisoner_table.heading('4', text='Nickname')
        self.prisoner_table.heading('5', text='Arrest Date')
        self.prisoner_table.heading('6', text='Date of Crime')
        self.prisoner_table.heading('7', text='Address')
        self.prisoner_table.heading('8', text='Age')
        self.prisoner_table.heading('9', text='Occupation')
        self.prisoner_table.heading('10', text='Birth Mark')
        self.prisoner_table.heading('11', text='Crime Type')
        self.prisoner_table.heading('12', text='Father Prisoner_name')
        self.prisoner_table.heading('13', text='Gender')
        self.prisoner_table.heading('14', text='Wanted')
        self.prisoner_table.heading('15', text='Photo')

        self.prisoner_table['show'] = 'headings'

        self.prisoner_table.column('1', width=100)
        self.prisoner_table.column('2', width=100)
        self.prisoner_table.column('3', width=100)
        self.prisoner_table.column('4', width=100)
        self.prisoner_table.column('5', width=100)
        self.prisoner_table.column('6', width=100)
        self.prisoner_table.column('7', width=100)
        self.prisoner_table.column('8', width=100)
        self.prisoner_table.column('9', width=100)
        self.prisoner_table.column('10', width=100)
        self.prisoner_table.column('11', width=100)
        self.prisoner_table.column('12', width=100)
        self.prisoner_table.column('13', width=100)
        self.prisoner_table.column('14', width=100)
        self.prisoner_table.column('15', width=150)

        self.prisoner_table.pack(fill=BOTH, expand=1)

        self.prisoner_table.bind("<ButtonRelease>", self.get_cursor)
        self.fetch_data()

    def upload_photo(self):
        file_path = filedialog.askopenfilename(filetypes=[("Image files", "*.jpg;*.png;*.jpeg")])
        self.var_photo.set(file_path)

    def add_data(self):
        if self.var_Case_id.get() == "" or self.var_prisoner_no.get() == "" or self.var_name.get() == "":
            messagebox.showerror("Error", "All fields are required")
        else:
            try:
                conn = mysql.connector.connect(host='localhost', username='root', password='Aj@MySql007', database='management')
                my_cursor = conn.cursor()
                my_cursor.execute('INSERT INTO prisoner VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)', (
                    self.var_Case_id.get(),
                    self.var_prisoner_no.get(),
                    self.var_name.get(),
                    self.var_nickname.get(),
                    self.var_arrest_date.get(),
                    self.var_date_of_crime.get(),
                    self.var_address.get(),
                    self.var_age.get(),
                    self.var_occupation.get(),
                    self.var_birthMark.get(),
                    self.var_crime_type.get(),
                    self.var_father_name.get(),
                    self.var_gender.get(),
                    self.var_wanted.get(),
                    self.var_photo.get()
                ))
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success", "Prisoner record has been added")
            except Exception as es:
                messagebox.showerror("Error", f"Due To: {str(es)}")

    def fetch_data(self):
        conn = mysql.connector.connect(host='localhost', username='root', password='Aj@MySql007', database='management')
        my_cursor = conn.cursor()
        my_cursor.execute('SELECT * FROM prisoner')
        rows = my_cursor.fetchall()
        if len(rows) != 0:
            self.prisoner_table.delete(*self.prisoner_table.get_children())
            for i in rows:
                self.prisoner_table.insert('', END, values=i)
            conn.commit()
        conn.close()

    def get_cursor(self, event=""):
        cursor_row = self.prisoner_table.focus()
        content = self.prisoner_table.item(cursor_row)
        row = content['values']
        self.var_Case_id.set(row[0])
        self.var_prisoner_no.set(row[1])
        self.var_name.set(row[2])
        self.var_nickname.set(row[3])
        self.var_arrest_date.set(row[4])
        self.var_date_of_crime.set(row[5])
        self.var_address.set(row[6])
        self.var_age.set(row[7])
        self.var_occupation.set(row[8])
        self.var_birthMark.set(row[9])
        self.var_crime_type.set(row[10])
        self.var_father_name.set(row[11])
        self.var_gender.set(row[12])
        self.var_wanted.set(row[13])
        self.var_photo.set(row[14])

    def update_data(self):
        if self.var_Case_id.get() == "":
            messagebox.showerror("Error", "All fields are required")
        else:
            try:
                update = messagebox.askyesno("Update", "Are you sure update this criminal record")
                if update > 0:
                    conn = mysql.connector.connect(host='localhost', username='root', password='Aj@MySql007', database='management')
                    my_cursor = conn.cursor()
                    my_cursor.execute(
                        'UPDATE prisoner SET prisoner_no=%s, prisoner_name=%s, nick_name=%s, arrest_date=%s, dateOfCrime=%s, address=%s, age=%s, occupation=%s, birthMark=%s, crimeType=%s, fatherName=%s, gender=%s, wanted=%s, photo=%s WHERE Case_id=%s',
                        (
                            self.var_prisoner_no.get(),
                            self.var_name.get(),
                            self.var_nickname.get(),
                            self.var_arrest_date.get(),
                            self.var_date_of_crime.get(),
                            self.var_address.get(),
                            self.var_age.get(),
                            self.var_occupation.get(),
                            self.var_birthMark.get(),
                            self.var_crime_type.get(),
                            self.var_father_name.get(),
                            self.var_gender.get(),
                            self.var_wanted.get(),
                            self.var_photo.get(),
                            self.var_Case_id.get()
                        ))
                else:
                    if not update:
                        return
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success", "Prisoner record successfully updated")
            except Exception as es:
                messagebox.showerror("Error", f"Due To: {str(es)}")

    def delete_data(self):
        if self.var_Case_id.get() == "":
            messagebox.showerror("Error", "All fields are required")
        else:
            try:
                delete = messagebox.askyesno("Delete", "Are you sure delete this criminal record")
                if delete > 0:
                    conn = mysql.connector.connect(host='localhost', username='root', password='Aj@MySql007', database='management')
                    my_cursor = conn.cursor()
                    sql = 'DELETE FROM prisoner WHERE Case_id=%s'
                    value = (self.var_Case_id.get(),)
                    my_cursor.execute(sql, value)
                else:
                    if not delete:
                        return
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success", "Prisoner record successfully deleted")
            except Exception as es:
                messagebox.showerror("Error", f"Due To: {str(es)}")

    def clear_data(self):
        self.var_Case_id.set("")
        self.var_prisoner_no.set("")
        self.var_name.set("")
        self.var_nickname.set("")
        self.var_arrest_date.set("")
        self.var_date_of_crime.set("")
        self.var_address.set("")
        self.var_age.set("")
        self.var_occupation.set("")
        self.var_birthMark.set("")
        self.var_crime_type.set("")
        self.var_father_name.set("")
        self.var_gender.set("")
        self.var_wanted.set("")
        self.var_photo.set("")

    def search_data(self):
        if self.var_com_search.get() == "":
            messagebox.showerror("Error", "All fields are required")
        else:
            try:
                conn = mysql.connector.connect(host='localhost', username='root', password='Aj@MySql007', database='management')
                my_cursor = conn.cursor()
                my_cursor.execute('SELECT * FROM prisoner WHERE ' + str(self.var_com_search.get()) + " LIKE '%" + str(self.var_search.get()) + "%'")
                rows = my_cursor.fetchall()
                if len(rows) != 0:
                    self.prisoner_table.delete(*self.prisoner_table.get_children())
                    for i in rows:
                        self.prisoner_table.insert("", END, values=i)
                    conn.commit()
                conn.close()
            except Exception as es:
                messagebox.showerror("Error", f"Due To: {str(es)}")

    def export_data(self):
        try:
            if not self.prisoner_table.get_children():
                messagebox.showerror("Error", "No data available to export")
                return False
            file_path = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV files", "*.csv")])
            if file_path:
                with open(file_path, mode='w', newline='', encoding='utf-8') as file:
                    writer = csv.writer(file)
                    writer.writerow(['Case ID', 'Prisoner No', 'Prisoner_name', 'Nickname', 'Arrest Date', 'Date of Crime', 'Address', 'Age', 'Occupation', 'Birth Mark', 'Crime Type', 'Father Prisoner_name', 'Gender', 'Wanted', 'Photo'])
                    for row in self.prisoner_table.get_children():
                        writer.writerow(self.prisoner_table.item(row)['values'])
                messagebox.showinfo("Success", "Data exported successfully")
        except Exception as es:
            messagebox.showerror("Error", f"Due to: {str(es)}")

if __name__ == '__main__':
    root = Tk()
    obj = Prisoner(root)
    root.mainloop()
