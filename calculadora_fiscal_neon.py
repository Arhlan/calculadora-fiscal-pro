import customtkinter as ctk
import time
import threading

class CalculadoraNeon(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Calculadora Fiscal - Neon Edition")
        self.geometry("550x700")
        
        # Cores Neon
        self.bg_color = "#0B0C10"          # Azul escuro quase preto
        self.frame_color = "#1F2833"       # Cinza azulado
        self.purple_neon = "#B026FF"       # Roxo neon
        self.cyan_neon = "#00E5FF"         # Ciano neon para detalhes
        self.text_color = "#C5C6C7"        # Cinza claro
        
        self.configure(fg_color=self.bg_color)
        
        self.grid_columnconfigure(0, weight=1)
        
        self.tipo_cliente = ctk.StringVar(value="Privado")
        
        self.setup_ui()

    def setup_ui(self):
        # Header estiloso
        self.header_frame = ctk.CTkFrame(self, fg_color=self.purple_neon, corner_radius=0, height=80)
        self.header_frame.grid(row=0, column=0, sticky="ew")
        self.header_frame.grid_columnconfigure(0, weight=1)
        self.header_frame.grid_propagate(False)
        
        self.header_label = ctk.CTkLabel(self.header_frame, text="CALCULADORA FISCAL PRO", font=("Impact", 32), text_color=self.bg_color)
        self.header_label.grid(row=0, column=0, pady=20)
        
        # Main Frame
        self.main_frame = ctk.CTkFrame(self, fg_color=self.frame_color, corner_radius=15, border_width=2, border_color=self.purple_neon)
        self.main_frame.grid(row=1, column=0, padx=30, pady=30, sticky="nsew")
        self.main_frame.grid_columnconfigure(0, weight=1)
        self.main_frame.grid_columnconfigure(1, weight=1)
        
        font_label = ("Arial", 14, "bold")
        
        self.lbl_valor = ctk.CTkLabel(self.main_frame, text="VALOR DO SERVIÇO (R$):", font=font_label, text_color=self.cyan_neon)
        self.lbl_valor.grid(row=0, column=0, padx=20, pady=25, sticky="e")
        self.entry_valor = ctk.CTkEntry(self.main_frame, placeholder_text="0.00", font=("Arial", 16, "bold"), 
                                        fg_color=self.bg_color, text_color=self.cyan_neon, border_color=self.purple_neon)
        self.entry_valor.grid(row=0, column=1, padx=20, pady=25, sticky="w")
        
        self.lbl_cliente = ctk.CTkLabel(self.main_frame, text="TIPO DE CLIENTE:", font=font_label, text_color=self.cyan_neon)
        self.lbl_cliente.grid(row=1, column=0, padx=20, pady=10, sticky="e")
        
        self.radio_privado = ctk.CTkRadioButton(self.main_frame, text="Privado (IR 1,5%)", variable=self.tipo_cliente, value="Privado", 
                                                font=font_label, text_color=self.text_color, fg_color=self.purple_neon, hover_color=self.cyan_neon)
        self.radio_privado.grid(row=1, column=1, padx=20, pady=5, sticky="w")
        
        self.radio_publico = ctk.CTkRadioButton(self.main_frame, text="Público (IR 1,2%)", variable=self.tipo_cliente, value="Publico", 
                                                font=font_label, text_color=self.text_color, fg_color=self.purple_neon, hover_color=self.cyan_neon)
        self.radio_publico.grid(row=2, column=1, padx=20, pady=5, sticky="w")
        
        self.btn_calcular = ctk.CTkButton(self.main_frame, text="PROCESSAR CÁLCULO", font=("Arial", 16, "bold"), height=45,
                                          fg_color=self.purple_neon, text_color=self.bg_color, hover_color=self.cyan_neon,
                                          command=self.animar_calculo)
        self.btn_calcular.grid(row=3, column=0, columnspan=2, pady=30)
        
        self.progressbar = ctk.CTkProgressBar(self.main_frame, fg_color=self.bg_color, progress_color=self.cyan_neon, mode="determinate")
        self.progressbar.grid(row=4, column=0, columnspan=2, padx=40, pady=(0,20), sticky="ew")
        self.progressbar.set(0)
        self.progressbar.grid_remove() # hide initially
        
        # Results Frame
        self.result_frame = ctk.CTkFrame(self.main_frame, fg_color=self.bg_color, corner_radius=10, border_width=1, border_color=self.cyan_neon)
        self.result_frame.grid(row=5, column=0, columnspan=2, padx=20, pady=20, sticky="nsew")
        self.result_frame.grid_columnconfigure(0, weight=1)
        self.result_frame.grid_columnconfigure(1, weight=1)
        
        font_res = ("Consolas", 15)
        
        self.lbl_res_iss = ctk.CTkLabel(self.result_frame, text="ISS (3%): ---", font=font_res, text_color=self.text_color)
        self.lbl_res_iss.grid(row=0, column=0, columnspan=2, pady=5)
        
        self.lbl_res_pis = ctk.CTkLabel(self.result_frame, text="PIS Próprio (1.65%): ---", font=font_res, text_color=self.text_color)
        self.lbl_res_pis.grid(row=1, column=0, columnspan=2, pady=5)
        
        self.lbl_res_cofins = ctk.CTkLabel(self.result_frame, text="COFINS Próprio (7.6%): ---", font=font_res, text_color=self.text_color)
        self.lbl_res_cofins.grid(row=2, column=0, columnspan=2, pady=5)

        self.lbl_res_ir = ctk.CTkLabel(self.result_frame, text="IR Retido: ---", font=font_res, text_color=self.text_color)
        self.lbl_res_ir.grid(row=3, column=0, columnspan=2, pady=5)
        
        self.lbl_res_csrf = ctk.CTkLabel(self.result_frame, text="CSRF Retido (4.65%): ---", font=font_res, text_color=self.text_color)
        self.lbl_res_csrf.grid(row=4, column=0, columnspan=2, pady=5)
        
        self.lbl_res_liquido = ctk.CTkLabel(self.result_frame, text="VALOR LÍQUIDO: ---", font=("Consolas", 22, "bold"), text_color=self.purple_neon)
        self.lbl_res_liquido.grid(row=5, column=0, columnspan=2, pady=20)
        
    def animar_calculo(self):
        # Desabilitar botão e mostrar progress bar para efeito
        self.btn_calcular.configure(state="disabled", text="PROCESSANDO...", text_color=self.text_color)
        self.progressbar.grid()
        self.progressbar.set(0)
        
        def task():
            for i in range(101):
                self.progressbar.set(i / 100.0)
                time.sleep(0.008) # ~0.8 segundos no total
            
            # Chamar calcular real na thread principal para evitar erros de GUI
            self.after(0, self.calcular)
            
        threading.Thread(target=task).start()
            
    def calcular(self):
        self.btn_calcular.configure(state="normal", text="PROCESSAR CÁLCULO", text_color=self.bg_color)
        self.progressbar.grid_remove()
        
        try:
            val_str = self.entry_valor.get().strip()
            if ',' in val_str and '.' in val_str:
                if val_str.rfind(',') > val_str.rfind('.'):
                    val_str = val_str.replace('.', '').replace(',', '.')
                else:
                    val_str = val_str.replace(',', '')
            elif ',' in val_str:
                val_str = val_str.replace(',', '.')
            
            valor_bruto = float(val_str)
        except ValueError:
            self.lbl_res_liquido.configure(text="ERRO: VALOR INVÁLIDO", text_color="red")
            return
            
        cliente = self.tipo_cliente.get()
        
        aliq_iss = 0.03
        aliq_pis = 0.0165
        aliq_cofins = 0.076
        aliq_csrf = 0.0465
        
        if cliente == "Privado":
            aliq_ir = 0.015
        else:
            aliq_ir = 0.012
            
        val_iss = valor_bruto * aliq_iss
        val_ir = valor_bruto * aliq_ir
        val_pis = valor_bruto * aliq_pis
        val_cofins = valor_bruto * aliq_cofins
        val_csrf = valor_bruto * aliq_csrf
        
        val_liquido = valor_bruto - (val_ir + val_csrf)
        
        def format_currency(val):
            return f"R$ {val:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
            
        self.lbl_res_iss.configure(text=f"ISS (3%): {format_currency(val_iss)}")
        self.lbl_res_pis.configure(text=f"PIS Próprio (1.65%): {format_currency(val_pis)}")
        self.lbl_res_cofins.configure(text=f"COFINS Próprio (7.6%): {format_currency(val_cofins)}")
        self.lbl_res_ir.configure(text=f"IR Retido ({aliq_ir*100:.1f}%): {format_currency(val_ir)}")
        self.lbl_res_csrf.configure(text=f"CSRF Retido (4.65%): {format_currency(val_csrf)}")
        
        self.lbl_res_liquido.configure(text=f"VALOR LÍQUIDO: {format_currency(val_liquido)}", text_color=self.cyan_neon)

if __name__ == "__main__":
    ctk.set_appearance_mode("dark")
    app = CalculadoraNeon()
    app.mainloop()
