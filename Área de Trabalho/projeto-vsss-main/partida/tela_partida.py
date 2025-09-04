# tela_partida.py

import tkinter as tk
import threading
import time

class Painel:
    def __init__(self, controller):
        self.controller = controller

        self.root = tk.Tk()
        self.root.title("Informações da Partida")

        # Text box para informações
        self.text_info = tk.Text(self.root, height=25, width=50)
        self.text_info.pack()

        # Frame para botões
        frame = tk.Frame(self.root)
        frame.pack()
        tk.Button(frame, text="Iniciar", command=self.controller.start).grid(row=0, column=0)
        tk.Button(frame, text="Parar", command=self.controller.stop).grid(row=0, column=1)
        # tk.Button(frame, text="Resetar", command=self.controller.reset).grid(row=0, column=2)

        # Thread para atualizar posições
        threading.Thread(target=self.update_positions, daemon=True).start()

        self.root.mainloop()

    def update_positions(self):
        while True:
            try:
                self.text_info.delete('1.0', tk.END)

                # Substituição feita aqui: usar get_field_data() se disponível
                fd = getattr(self.controller, 'vision', None)
                if fd is not None and hasattr(fd, 'get_field_data'):
                    fd = fd.get_field_data()
                else:
                    fd = getattr(self.controller, 'field_data', None)

                if fd is None:
                    self.text_info.insert(tk.END, "FieldData não disponível\n")
                    time.sleep(0.1)
                    continue

                # --- Bola ---
                bola = getattr(fd, 'ball', None)
                if bola and hasattr(bola, 'position'):
                    self.text_info.insert(tk.END,
                        f"Bola: x={bola.position.x:.2f}, y={bola.position.y:.2f}\n\n"
                    )
                else:
                    self.text_info.insert(tk.END, "Bola: posição não disponível\n\n")

                # --- Robôs do time azul ---
                nomes_azul = ["Goleiro", "Zagueiro", "Atacante"]
                for papel in nomes_azul:
                    try:
                        robo = getattr(fd, f"{papel.lower()}_azul")()
                        self.text_info.insert(tk.END,
                            f"{papel} Team Azul: x={robo.position.x:.2f}, y={robo.position.y:.2f}\n"
                        )
                    except Exception:
                        self.text_info.insert(tk.END, f"{papel} Team Azul: não disponível\n")

                # --- Robôs do time amarelo ---
                nomes_amarelo = ["Goleiro", "Zagueiro", "Atacante"]
                for papel in nomes_amarelo:
                    try:
                        robo = getattr(fd, f"{papel.lower()}_amarelo")()
                        self.text_info.insert(tk.END,
                            f"{papel} Team Amarelo: x={robo.position.x:.2f}, y={robo.position.y:.2f}\n"
                        )
                    except Exception:
                        self.text_info.insert(tk.END, f"{papel} Team Amarelo: não disponível\n")

                # --- Gols ---
                gols_azul = getattr(fd, 'goals_blue', 0)
                gols_amarelo = getattr(fd, 'goals_yellow', 0)
                self.text_info.insert(tk.END, f"\nGols - Azul: {gols_azul} | Amarelo: {gols_amarelo}\n")

            except Exception as e:
                self.text_info.insert(tk.END, f"Erro lendo posições: {e}\n")

            time.sleep(0.1)
