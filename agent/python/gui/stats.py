import customtkinter as ctk

class StatisticsScreen(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent)

        self.parent = parent

        ctk.CTkLabel(
            self,
            text="Statistiques",
            font=("Arial", 20, "bold")
        ).pack(pady=10)

        self.stats_label = ctk.CTkTextbox(
            self,
            width=400,
            height=200
        )

        self.stats_label.pack(pady=10)

        self.stats_label.insert(
            "1.0",
            "Les statistiques apparaîtront ici."
        )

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