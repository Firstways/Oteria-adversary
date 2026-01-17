import tkinter as tk
from tkinter import filedialog, messagebox
import modules.cypher as cypher
import modules.dll as dll
import modules.halos_gate as halos_gate
import modules.hells_gate as hells_gate
import modules.iat as iat
import modules.main as template

import subprocess
import os



class OteriaAdversaryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Oteria Adversary")
        self.root.geometry("700x700")  # Fenêtre plus grande
        
        # Variables pour les checkboxes - Techniques d'évasion
        self.dll_var = tk.BooleanVar()
        self.iat_var = tk.BooleanVar()
        self.halosgate_var = tk.BooleanVar()
        self.hellsgate_var = tk.BooleanVar()
        
        # Variables pour les checkboxes - Chiffrement
        self.xor_var = tk.BooleanVar()
        self.aes_var = tk.BooleanVar()
        
        # Variables pour les chemins de fichiers
        self.input_file = ""
        self.output_folder = ""
        self.dll_name =""
        self.dll_function =""
        
        self.create_widgets()

     
    def generate_nim_code(self, evasion_options, encryption_options, shellcode_declaration):
        """Génère le code Nim complet basé sur les options sélectionnées"""
        code_parts = []
        code_parts.append(template.add_import())

        
        # Ajouter le shellcode directement depuis le fichier
        code_parts.append(shellcode_declaration)
        # Ajouter les fonctions selon les options
        
        # === Techniques d'évasion ===
        if evasion_options["dll"]:
            code_parts.append(dll.inject_dll(dll_function.get()))

        if evasion_options["iat"]:
            code_parts.append(iat.apply_iat_spoofing())
        
        if evasion_options["hellsgate"]:
            code_parts.append(hells_gate.hells_gate())
        
        if evasion_options["halosgate"]:
            code_parts.append(halos_gate.halos_gate())
        
        # === Chiffrement ===
        if encryption_options["xor"]:
            code_parts.append(cypher.xor_cypher())
        
        if encryption_options["aes"]:
            code_parts.append(cypher.aes_cypher())
        
        # === Fonction Main ===
        main_code = template.generate_main_function(evasion_options, encryption_options)

        #main_code = self.generate_main_function(evasion_options, encryption_options)
        code_parts.append(main_code)
        

        
        return "\n".join(code_parts)

    def update_encryption_state(self):
        """Gère l'exclusion mutuelle entre XOR et AES"""
        if self.xor_var.get():
            self.aes_checkbox.config(state="disabled")
        elif self.aes_var.get():
            self.xor_checkbox.config(state="disabled")
        else:
            self.xor_checkbox.config(state="normal")
            self.aes_checkbox.config(state="normal")

    def create_widgets(self):
        # Frame pour les techniques d'évasion
        evasion_frame = tk.LabelFrame(self.root, text="Techniques d'évasion", padx=20, pady=20)
        evasion_frame.pack(padx=20, pady=10, fill="both", expand=True)
        
        # Checkboxes d'évasion
        dll_frame = tk.Frame(evasion_frame)
        dll_frame.pack(anchor="w", pady=5, fill="x")
        
        self.dll_checkbox = tk.Checkbutton(
                evasion_frame, 
                text="DLL Injection", 
                variable=self.dll_var,
                command=self.update_dll_state
            )
        self.dll_checkbox.pack(anchor="w", pady=5)

        dll_fields_frame = tk.Frame(evasion_frame)
        dll_fields_frame.pack(anchor="w", padx=30, pady=5, fill="x")
        dll_name_label = tk.Label(dll_name_frame, text="Nom DLL:", width=15, anchor="w")
        dll_name_label.pack(side="left")
            
    
        self.dll_entry = tk.Entry(dll_name_frame, width=30)
        self.dll_entry.pack(side="left", padx=5)
        self.dll_entry.config(state="disabled", fg="gray")

        dll_func_frame = tk.Frame(dll_fields_frame)
        dll_func_frame.pack(anchor="w", pady=2, fill="x")
        
        dll_func_label = tk.Label(dll_func_frame, text="Fonction:", width=15, anchor="w")
        dll_func_label.pack(side="left")
        
        self.dll_function_entry = tk.Entry(dll_func_frame, width=30)
        self.dll_function_entry.pack(side="left", padx=5)
        self.dll_function_entry.config(state="disabled", fg="gray")


        self.iat_checkbox = tk.Checkbutton(
            evasion_frame,
            text="IAT Spoofing",
            variable=self.iat_var,
            command=self.update_state
        )
        self.iat_checkbox.pack(anchor="w", pady=5)
        
        self.halosgate_checkbox = tk.Checkbutton(
            evasion_frame,
            text="Halo's Gate",
            variable=self.halosgate_var,
            command=self.update_state
        )
        self.halosgate_checkbox.pack(anchor="w", pady=5)
        
        self.hellsgate_checkbox = tk.Checkbutton(
            evasion_frame,
            text="Hell's Gate",
            variable=self.hellsgate_var,
            command=self.update_state
        )
        self.hellsgate_checkbox.pack(anchor="w", pady=5)
        
        # Frame pour le chiffrement
        encryption_frame = tk.LabelFrame(self.root, text="Chiffrement", padx=20, pady=20)
        encryption_frame.pack(padx=20, pady=10, fill="both")
        
        self.xor_checkbox = tk.Checkbutton(
            encryption_frame,
            text="XOR Cipher",
            variable=self.xor_var,
            command=self.update_encryption_state
        )
        self.xor_checkbox.pack(anchor="w", pady=5)
        
        self.aes_checkbox = tk.Checkbutton(
            encryption_frame,
            text="AES-256 GCM",
            variable=self.aes_var,
            command=self.update_encryption_state
        )
        self.aes_checkbox.pack(anchor="w", pady=5)
        
        # Frame pour les fichiers (reste identique)
        files_frame = tk.LabelFrame(self.root, text="Fichiers", padx=20, pady=20)
        files_frame.pack(padx=20, pady=10, fill="both")
        
        file_button = tk.Button(
            files_frame,
            text="Choisir fichier d'entrée (shellcode)",
            command=self.choose_file,
            width=30
        )
        file_button.pack(pady=5)
        
        self.file_label = tk.Label(
            files_frame,
            text="Aucun fichier sélectionné",
            fg="gray"
        )
        self.file_label.pack(pady=5)
        
        folder_button = tk.Button(
            files_frame,
            text="Choisir dossier de sortie",
            command=self.choose_folder,
            width=30
        )
        folder_button.pack(pady=5)
        
        self.folder_label = tk.Label(
            files_frame,
            text="Aucun dossier sélectionné",
            fg="gray"
        )
        self.folder_label.pack(pady=5)
        
        # Bouton de validation
        validate_button = tk.Button(
            self.root,
            text="Générer Loader",
            command=self.validate,
            bg="#4CAF50",
            fg="white",
            width=20,
            height=2
        )
        validate_button.pack(pady=20)

    def update_dll_state(self):
        """Gère l'activation/désactivation des champs DLL"""
        if self.dll_var.get():
            # Activer les champs
            self.dll_entry.config(state="normal", fg="black")
            self.dll_function_entry.config(state="normal", fg="black")
            
            # Effacer le placeholder si c'est la valeur par défaut
            if self.dll_entry.get() == "kernel32.dll":
                self.dll_entry.delete(0, tk.END)
            if self.dll_function_entry.get() == "VirtualAlloc":
                self.dll_function_entry.delete(0, tk.END)
        else:
            # Désactiver les champs
            self.dll_entry.config(state="disabled", fg="gray")
            self.dll_function_entry.config(state="disabled", fg="gray")
            
            # Remettre les placeholders
            self.dll_entry.delete(0, tk.END)
            self.dll_entry.insert(0, "kernel32.dll")
            self.dll_function_entry.delete(0, tk.END)
            self.dll_function_entry.insert(0, "VirtualAlloc")
        
        # Appeler update_state pour gérer les autres checkboxes
        self.update_state()

    def update_state(self):
        """Gère la logique d'activation/désactivation des checkboxes"""
        
        # Si DLL est coché, désactiver toutes les autres options
        if self.dll_var.get():
            self.iat_checkbox.config(state="disabled")
            self.halosgate_checkbox.config(state="disabled")
            self.hellsgate_checkbox.config(state="disabled")
            return  # Important : sortir de la fonction ici
            self.dll_entry.config(state="normal", fg="black")
            if self.dll_entry.get() == "nom_de_la_dll.dll":
                self.dll_entry.delete(0, tk.END)
            
        # Si on arrive ici, DLL n'est pas coché
        # On peut donc réactiver IAT (sauf si Hell's ou Halo's Gate est coché)
        if not self.hellsgate_var.get() and not self.halosgate_var.get():
            self.iat_checkbox.config(state="normal")
        
        # Gestion de Hell's Gate et Halo's Gate (exclusion mutuelle)
        if self.hellsgate_var.get():
            self.halosgate_checkbox.config(state="disabled")
            self.dll_checkbox.config(state="disabled")
        elif self.halosgate_var.get():
            self.hellsgate_checkbox.config(state="disabled")
            self.dll_checkbox.config(state="disabled")
        else:
            # Aucun des deux n'est coché, on peut réactiver tout
            self.halosgate_checkbox.config(state="normal")
            self.hellsgate_checkbox.config(state="normal")
            if not self.iat_var.get():
                self.dll_checkbox.config(state="normal")
        
        # Si IAT Spoofing est coché, désactiver DLL
        if self.iat_var.get():
            self.dll_checkbox.config(state="disabled")

    def choose_file(self):
        """Ouvre une boîte de dialogue pour sélectionner un fichier"""
        filename = filedialog.askopenfilename(
            title="Choisir un fichier d'entrée",
            filetypes=[
                ("Fichiers texte", "*.txt"),
                ("Tous les fichiers", "*.*")
            ]
        )
        if filename:
            self.input_file = filename
            # Afficher seulement le nom du fichier si le chemin est trop long
            display_name = filename.split("/")[-1] if len(filename) > 50 else filename
            self.file_label.config(text=display_name, fg="black")
            print(f"Fichier sélectionné: {filename}")
    
    def choose_folder(self):
        """Ouvre une boîte de dialogue pour sélectionner un dossier"""
        foldername = filedialog.askdirectory(initialdir=os.getcwd(),title="Choisir un dossier de sortie")
        if foldername:
            self.output_folder = foldername
            # Afficher seulement le nom du dossier si le chemin est trop long
            display_name = foldername.split("/")[-1] if len(foldername) > 50 else foldername
            self.folder_label.config(text=display_name, fg="black")
            print(f"Dossier sélectionné: {foldername}")
    
    

    def validate(self):
        if not self.input_file:
            messagebox.showwarning("Attention", "Veuillez sélectionner un fichier d'entrée (shellcode)")
            return
    
        if self.dll_var.get():
            dll_name = self.dll_entry.get().strip()
        if not dll_name or dll_name == "nom_de_la_dll.dll":
            messagebox.showwarning("Attention", "Veuillez renseigner le nom de la DLL")
            return
        if not dll_name.endswith(".dll"):
            messagebox.showwarning("Attention", "Le nom de la DLL doit se terminer par .dll")
            return
        self.dll_name = dll_name
        
        if self.dll_var.get():
            dll_name = self.dll_entry.get().strip()
            dll_function = self.dll_function_entry.get().strip()
            
            # Vérifier le nom de la DLL
            if not dll_name:
                messagebox.showwarning("Attention", "Veuillez renseigner le nom de la DLL")
                return
            if dll_name.endswith(".dll"):
                messagebox.showwarning("Attention", "Merci de mettre seulement le nom de la dll sans l'extension")
                return
            
            # Vérifier le nom de la fonction
            if not dll_function:
                messagebox.showwarning("Attention", "Veuillez renseigner le nom de la fonction")
                return

        # Récupérer les options d'évasion
        evasion_options = {
            "dll": self.dll_var.get(),
            "iat": self.iat_var.get(),
            "halosgate": self.halosgate_var.get(),
            "hellsgate": self.hellsgate_var.get()
        }
        
        # Récupérer les options de chiffrement
        encryption_options = {
            "xor": self.xor_var.get(),
            "aes": self.aes_var.get()
        }
        
        # Vérifier qu'au moins une option d'évasion est sélectionnée
        if not any(evasion_options.values()):
            messagebox.showwarning("Attention", "Veuillez sélectionner au moins une technique d'évasion")
            return
        
        try:
            # Lire le shellcode depuis le fichier d'entrée
            with open(self.input_file, 'r', encoding='utf-8') as f:
                shellcode_declaration = f.read().strip()
            
            # Générer le code Nim
            nim_code = self.generate_nim_code(evasion_options, encryption_options, shellcode_declaration)
            
            # Sauvegarder le fichier .nim
            nim_file_path = os.path.join(self.output_folder, "loader.nim")
            with open(nim_file_path, "w", encoding="utf-8") as f:
                f.write(nim_code)
            
            print(f"✓ Fichier Nim généré: {nim_file_path}")
            
            # Compiler avec Nim
            messagebox.showinfo("Compilation", "Compilation en cours... Cela peut prendre quelques instants.")
            
            exe_path = os.path.join(self.output_folder, "loader.exe")
            
            if evasion_options["dll"]:
                compile_result = subprocess.run(
                    ["nim", "-d=mingw", "--app=lib","--nomain", f"--out:{self.dll_name+".dll"}", nim_file_path],
                    capture_output=True,
                    text=True,
                    check=True
                )
            else:
                compile_result = subprocess.run(
                    ["nim", "c", "-d:release", f"--out:{exe_path}", nim_file_path],
                    capture_output=True,
                    text=True,
                    check=True
                )
            
            print(f"✓ Compilation réussie!")
            print(f"✓ Exécutable généré: {exe_path}")
            
            messagebox.showinfo(
                "Succès", 
                f"Loader généré avec succès!\n\n"
                f"Fichier Nim: {nim_file_path}\n"
                f"Exécutable: {exe_path}"
            )
            
        except FileNotFoundError as e:
            messagebox.showerror("Erreur", f"Fichier introuvable: {e}")
        except subprocess.CalledProcessError as e:
            messagebox.showerror(
                "Erreur de compilation", 
                f"La compilation a échoué:\n\n{e.stderr}"
            )
        except Exception as e:
            messagebox.showerror("Erreur", f"Une erreur est survenue: {str(e)}")


def main():
    root = tk.Tk()
    app = OteriaAdversaryApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()