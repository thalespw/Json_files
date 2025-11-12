
import customtkinter as ctk
from PIL import Image

#Configurações iniciais
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

#Criar janela principal
root = ctk.CTk()
root.title("Purchasing App")
root.geometry("711x646")
root.resizable(False, False)

#Frame principal
main_frame = ctk.CTkFrame(root)
main_frame.pack(fill="both", expand=True, padx=20, pady=20)

#Título centralizado
title_label = ctk.CTkLabel(
    main_frame,
    text="Purchasing",
    font=ctk.CTkFont(size=32, weight="bold")
)
title_label.pack(pady=(10, 20))

#Frame para imagem
image_frame = ctk.CTkFrame(main_frame, height=150)
image_frame.pack(fill="x", padx=20, pady=(0, 20))
image_frame.pack_propagate(False)

#Carregar imagem (substitua "sua_imagem.png" pelo caminho da sua imagem)
try:
    image = ctk.CTkImage(
        light_image=Image.open("window/purchasing_dep"),
        dark_image=Image.open("window/purchasing_dep"),
        size=(200, 130)
    )
    image_label = ctk.CTkLabel(image_frame, image=image, text="")
    image_label.pack(expand=True)
except:
    # Se não encontrar a imagem, mostra um placeholder
    placeholder_label = ctk.CTkLabel(
        image_frame,
        text="[Sua Imagem Aqui]",
        font=ctk.CTkFont(size=16)
    )
    placeholder_label.pack(expand=True)

#Label para a caixa de lista
list_label = ctk.CTkLabel(
    main_frame,
    text="Listas de Compras:",
    font=ctk.CTkFont(size=16, weight="bold")
)
list_label.pack(anchor="w", padx=20, pady=(0, 10))

#Frame para a caixa de lista
list_frame = ctk.CTkFrame(main_frame)
list_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))

#Caixa de lista scrollável
list_box = ctk.CTkScrollableFrame(
    list_frame,
    fg_color="white",
    border_width=2,
    border_color="gray"
)
list_box.pack(fill="both", expand=True, padx=5, pady=5)

#Frame para os botões
button_frame = ctk.CTkFrame(main_frame)
button_frame.pack(fill="x", padx=20)

#Configurar grid para os botões
button_frame.grid_columnconfigure((0, 1, 2, 3), weight=1)

#Botão New List
new_list_btn = ctk.CTkButton(
    button_frame,
    text="New List",
    font=ctk.CTkFont(size=14)
)
new_list_btn.grid(row=0, column=0, padx=5, pady=10, sticky="ew")

#Botão Loading
load_btn = ctk.CTkButton(
    button_frame,
    text="Loading",
    font=ctk.CTkFont(size=14),
    fg_color="green",
    hover_color="darkgreen"
)
load_btn.grid(row=0, column=1, padx=5, pady=10, sticky="ew")

#Botão Edit
edit_btn = ctk.CTkButton(
    button_frame,
    text="Edit",
    font=ctk.CTkFont(size=14),
    fg_color="orange",
    hover_color="darkorange"
)
edit_btn.grid(row=0, column=2, padx=5, pady=10, sticky="ew")

#Botão Delete
delete_btn = ctk.CTkButton(
    button_frame,
    text="Delete",
    font=ctk.CTkFont(size=14),
    fg_color="red",
    hover_color="darkred"
)
delete_btn.grid(row=0, column=3, padx=5, pady=10, sticky="ew")

#Executar aplicação
root.mainloop()