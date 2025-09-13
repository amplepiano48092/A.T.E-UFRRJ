import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from datetime import datetime

class ChamadoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Recebimento de Chamados")
        self.root.geometry("900x600")
        
        # Dados de exemplo (em um sistema real, isso viria de um banco de dados)
        self.chamados = self.carregar_chamados()
        
        # Configurar interface
        self.criar_interface()
        
        # Atualizar a lista de chamados
        self.atualizar_lista_chamados()
    
    def carregar_chamados(self):
        # Tenta carregar chamados de um arquivo JSON
        if os.path.exists("chamados.json"):
            try:
                with open("chamados.json", "r", encoding="utf-8") as f:
                    return json.load(f)
            except:
                return []
        return []
    
    def salvar_chamados(self):
        # Salva os chamados em um arquivo JSON
        with open("chamados.json", "w", encoding="utf-8") as f:
            json.dump(self.chamados, f, ensure_ascii=False, indent=2)
    
    def criar_interface(self):
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configurar weights para redimensionamento
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(1, weight=1)
        
        # Título
        ttk.Label(main_frame, text="Sistema de Chamados Recebidos", 
                 font=("Arial", 16, "bold")).grid(row=0, column=0, columnspan=2, pady=10)
        
        # Lista de chamados
        ttk.Label(main_frame, text="Chamados Recebidos:").grid(row=1, column=0, sticky=tk.W, pady=5)
        
        # Treeview para lista de chamados
        columns = ("numero", "assunto", "remetente", "data")
        self.tree = ttk.Treeview(main_frame, columns=columns, show="headings", selectmode="browse")
        
        # Definir cabeçalhos
        self.tree.heading("numero", text="Número")
        self.tree.heading("assunto", text="Assunto")
        self.tree.heading("remetente", text="Remetente")
        self.tree.heading("data", text="Data")
        
        # Definir largura das colunas
        self.tree.column("numero", width=100)
        self.tree.column("assunto", width=200)
        self.tree.column("remetente", width=150)
        self.tree.column("data", width=120)
        
        self.tree.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        
        # Barra de rolagem para a treeview
        scrollbar = ttk.Scrollbar(main_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.grid(row=2, column=2, sticky=(tk.N, tk.S))
        
        # Botões
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=3, column=0, columnspan=2, pady=10)
        
        ttk.Button(button_frame, text="Visualizar", command=self.visualizar_chamado).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Responder", command=self.responder_chamado).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Fechar Chamado", command=self.fechar_chamado).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Atualizar", command=self.atualizar_lista_chamados).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Novo Chamado de Teste", command=self.novo_chamado_teste).pack(side=tk.LEFT, padx=5)
        
        # Área de visualização do chamado
        ttk.Label(main_frame, text="Detalhes do Chamado:", font=("Arial", 12, "bold")).grid(
            row=4, column=0, sticky=tk.W, pady=(20, 5))
        
        detail_frame = ttk.LabelFrame(main_frame, text="Conteúdo")
        detail_frame.grid(row=5, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        detail_frame.columnconfigure(0, weight=1)
        
        self.detail_text = tk.Text(detail_frame, wrap=tk.WORD, width=80, height=10)
        self.detail_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=5, pady=5)
        
        # Barra de rolagem para a área de detalhes
        detail_scrollbar = ttk.Scrollbar(detail_frame, orient=tk.VERTICAL, command=self.detail_text.yview)
        self.detail_text.configure(yscrollcommand=detail_scrollbar.set)
        detail_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Configurar redimensionamento
        detail_frame.rowconfigure(0, weight=1)
        detail_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(2, weight=1)
        main_frame.rowconfigure(5, weight=1)
        
        # Bind para seleção na treeview
        self.tree.bind("<<TreeviewSelect>>", self.on_item_select)
    
    def atualizar_lista_chamados(self):
        # Limpar a treeview
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Adicionar os chamados à treeview
        for chamado in self.chamados:
            self.tree.insert("", "end", values=(
                chamado.get("numero", "N/A"),
                chamado.get("assunto", "Sem assunto"),
                chamado.get("remetente", "Remetente desconhecido"),
                chamado.get("data", "Data desconhecida")
            ))
    
    def on_item_select(self, event):
        # Quando um item é selecionado na treeview
        selection = self.tree.selection()
        if not selection:
            return
        
        item = self.tree.item(selection[0])
        numero_chamado = item["values"][0]
        
        # Encontrar o chamado correspondente
        for chamado in self.chamados:
            if chamado.get("numero") == numero_chamado:
                self.mostrar_detalhes_chamado(chamado)
                break
    
    def mostrar_detalhes_chamado(self, chamado):
        # Exibir os detalhes do chamado na área de texto
        self.detail_text.delete(1.0, tk.END)
        
        detalhes = f"""Número: {chamado.get('numero', 'N/A')}
Data: {chamado.get('data', 'N/A')}
Remetente: {chamado.get('remetente', 'N/A')}
Email: {chamado.get('email', 'N/A')}
Assunto: {chamado.get('assunto', 'Sem assunto')}

Mensagem:
{chamado.get('mensagem', 'Sem mensagem')}

Status: {chamado.get('status', 'Recebido')}
"""
        self.detail_text.insert(1.0, detalhes)
    
    def visualizar_chamado(self):
        # Visualizar o chamado selecionado
        selection = self.tree.selection()
        if not selection:
            messagebox.showwarning("Seleção necessária", "Por favor, selecione um chamado para visualizar.")
            return
        
        self.on_item_select(None)  # Força a atualização da visualização
    
    def responder_chamado(self):
        # Responder ao chamado selecionado
        selection = self.tree.selection()
        if not selection:
            messagebox.showwarning("Seleção necessária", "Por favor, selecione um chamado para responder.")
            return
        
        item = self.tree.item(selection[0])
        numero_chamado = item["values"][0]
        
        # Encontrar o chamado correspondente
        for chamado in self.chamados:
            if chamado.get("numero") == numero_chamado:
                email = chamado.get("email", "")
                assunto = f"Re: {chamado.get('assunto', '')}"
                messagebox.showinfo("Responder", 
                                   f"Preparando resposta para: {email}\nAssunto: {assunto}")
                # Em um sistema real, aqui você abriria uma janela para compor a resposta
                break
    
    def fechar_chamado(self):
        # Fechar o chamado selecionado
        selection = self.tree.selection()
        if not selection:
            messagebox.showwarning("Seleção necessária", "Por favor, selecione um chamado para fechar.")
            return
        
        item = self.tree.item(selection[0])
        numero_chamado = item["values"][0]
        
        # Encontrar o chamado correspondente e atualizar status
        for chamado in self.chamados:
            if chamado.get("numero") == numero_chamado:
                chamado["status"] = "Fechado"
                messagebox.showinfo("Chamado Fechado", f"Chamado {numero_chamado} foi marcado como fechado.")
                self.salvar_chamados()
                self.mostrar_detalhes_chamado(chamado)
                break
    
    def novo_chamado_teste(self):
        # Adicionar um novo chamado de teste
        from faker import Faker
        fake = Faker('pt_BR')
        
        numero = f"CH-{datetime.now().strftime('%Y%m%d')}-{len(self.chamados) + 1:04d}"
        novo_chamado = {
            "numero": numero,
            "assunto": fake.sentence(),
            "remetente": fake.name(),
            "email": fake.email(),
            "data": datetime.now().strftime("%d/%m/%Y %H:%M"),
            "mensagem": fake.text(),
            "status": "Recebido"
        }
        
        self.chamados.append(novo_chamado)
        self.salvar_chamados()
        self.atualizar_lista_chamados()
        
        messagebox.showinfo("Novo Chamado", f"Chamado de teste {numero} adicionado com sucesso!")

def main():
    root = tk.Tk()
    app = ChamadoApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()