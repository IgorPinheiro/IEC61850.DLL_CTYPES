import ctypes
import os

# Limpar tela (opcional)
os.system("cls")

# Carregar DLL compilada
lib = ctypes.CDLL(r"iec61850.dll")

# ========================
# Protótipos das funções
# ========================

# Conexão
lib.IedConnection_create.argtypes = []
lib.IedConnection_create.restype = ctypes.c_void_p

lib.IedConnection_connect.argtypes = [
    ctypes.c_void_p,                # conexão
    ctypes.POINTER(ctypes.c_int),   # erro
    ctypes.c_char_p,                # IP
    ctypes.c_int                    # porta
]
lib.IedConnection_connect.restype = None

lib.IedConnection_destroy.argtypes = [ctypes.c_void_p]
lib.IedConnection_destroy.restype = None

# Diretório de arquivos
lib.IedConnection_getFileDirectory.argtypes = [
    ctypes.c_void_p,                # conexão
    ctypes.POINTER(ctypes.c_int),   # erro
    ctypes.c_char_p                 # caminho (NULL -> raiz)
]
lib.IedConnection_getFileDirectory.restype = ctypes.c_void_p

# Baixar arquivo
lib.IedConnection_getFile.argtypes = [
    ctypes.c_void_p,                # conexão
    ctypes.POINTER(ctypes.c_int),   # erro
    ctypes.c_char_p,                # nome remoto
    ctypes.c_char_p                 # nome local
]
lib.IedConnection_getFile.restype = None

# LinkedList (retorno da lista de arquivos)
lib.LinkedList_getNext.argtypes = [ctypes.c_void_p]
lib.LinkedList_getNext.restype = ctypes.c_void_p

lib.LinkedList_getData.argtypes = [ctypes.c_void_p]
lib.LinkedList_getData.restype = ctypes.c_void_p

# Estrutura FileDirectoryEntry
class FileDirectoryEntry(ctypes.Structure):
    _fields_ = [
        ("fileName", ctypes.c_char_p),
        ("size", ctypes.c_uint32),
        ("lastModified", ctypes.c_uint64)
    ]

# ========================
# Fluxo principal
# ========================

def main():
    # Criar conexão
    conn = lib.IedConnection_create()
    err = ctypes.c_int()

    lib.IedConnection_connect(conn, ctypes.byref(err), b"192.168.10.11", 102)

    if err.value != 0:
        print(f"Erro na conexão. Código: {err.value}")
        return
    print("Conectado ao IED")

    # Listar arquivos no diretório raiz
    file_list = lib.IedConnection_getFileDirectory(conn, ctypes.byref(err), None)

    if not file_list:
        print("Nenhum arquivo encontrado ou erro.")
    else:
        print(" Arquivos disponíveis no IED:")

        element = file_list
        while element:
            # Pegar o FileDirectoryEntry*
            entry_ptr = lib.LinkedList_getData(element)
            if entry_ptr:
                entry = ctypes.cast(entry_ptr, ctypes.POINTER(FileDirectoryEntry)).contents
                
                fname = entry.fileName.decode("utf-8") # Verficar o Decoder
                print(f"- {fname} ({entry.size} bytes)")

                # Se for COMTRADE, baixa
                if fname.endswith(".CFG") or fname.endswith(".DAT"):
                    local_file = fname.encode()
                    lib.IedConnection_getFile(conn, ctypes.byref(err), entry.fileName, local_file)

                    if err.value == 0:
                        print(f" Arquivo {fname} baixado para {fname}")
                    else:
                        print(f" Erro ao baixar {fname}, código {err.value}")

            element = lib.LinkedList_getNext(element)

    # Fechar conexão
    lib.IedConnection_destroy(conn)
    print("Conexão encerrada.")


if __name__ == "__main__":
    main()



































# import ctypes
# import os
# os.system('cls')

# # Carregar DLL compilada
# lib = ctypes.CDLL(r"C:\Users\cpfl\Downloads\coleta_oscilo\iec61850.dll")

# # Definir protótipos das funções
# lib.IedConnection_create.argtypes = []
# lib.IedConnection_create.restype = ctypes.c_void_p

# lib.IedConnection_connect.argtypes = [
#     ctypes.c_void_p,                # conexão
#     ctypes.POINTER(ctypes.c_int),   # erro
#     ctypes.c_char_p,                # IP
#     ctypes.c_int                    # porta
# ]
# lib.IedConnection_connect.restype = None

# lib.IedConnection_destroy.argtypes = [ctypes.c_void_p]
# lib.IedConnection_destroy.restype = None

# # Criar conexão
# conn = lib.IedConnection_create()
# err = ctypes.c_int()

# lib.IedConnection_connect(conn, ctypes.byref(err), b"10.241.28.148", 102)

# if err.value == 0:
#     print("✅ Conectado com sucesso!")
# else:
#     print(f"❌ Erro na conexão. Código: {err.value}")

# # Destruir conexão
# lib.IedConnection_destroy(conn)







































# import ctypes
# import os
# os.system('cls')

# # Carregar DLL compilada
# lib = ctypes.CDLL(r"C:\\Users\\cpfl\\Downloads\\coleta_oscilo\\iec61850.dll")

# # Definir protótipos de funções usadas

# lib.Ied
# lib.MmsConnection_create.argtypes = []
# lib.MmsConnection_create.restype = ctypes.c_void_p

# lib.MmsConnection_connect.argtypes = [ctypes.c_void_p, ctypes.c_char_p, ctypes.c_int]
# lib.MmsConnection_connect.restype = ctypes.c_int

# # Criar conexão
# conn = lib.MmsConnection_create()
# print(conn)
# res = lib.MmsConnection_connect(conn, b"10.241.28.148", 102)
# print(res)

# if res == 0:
#     print("Conectado com sucesso!")
# else:
#     print("Erro na conexão.")
