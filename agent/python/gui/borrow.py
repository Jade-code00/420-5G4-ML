import customtkinter as ctk

class BorrowManagementScreen(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent)

        self.parent = parent

        ctk.CTkLabel(
            self,
            text="Gestion des Emprunts",
            font=("Arial", 20, "bold")
        ).pack(pady=10)

        ctk.CTkLabel(
            self,
            text="ISBN du livre"
        ).pack()

        self.isbn_entry = ctk.CTkEntry(self)
        self.isbn_entry.pack(pady=5)

        ctk.CTkLabel(
            self,
            text="Identifiant utilisateur"
        ).pack()

        self.user_entry = ctk.CTkEntry(self)
        self.user_entry.pack(pady=5)

        self.borrow_button = ctk.CTkButton(
            self,
            text="Emprunter"
        )
        self.borrow_button.pack(pady=10)

        self.return_button = ctk.CTkButton(
            self,
            text="Retourner un livre"
        )
        self.return_button.pack(pady=5)

        self.back_button = ctk.CTkButton(
            self,
            text="Retour",
            command=self.back_to_main
        )
        self.back_button.pack(pady=10)

    def back_to_main(self):
        self.destroy()

        self.parent.main_frame.pack(
            pady=20,
            padx=30,
            fill="both",
            expand=True
        )