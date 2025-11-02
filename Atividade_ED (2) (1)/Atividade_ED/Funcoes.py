#Gerador de senhas#
class Funcoes:
    _Contador_Normal = 0
    _Contador_Prioritario = 0

    def gerar_senha_normal():
        Funcoes._Contador_Normal += 1
        return f"N{Funcoes._Contador_Normal:03}"

    def gerar_senha_prioritaria():
        Funcoes._Contador_Prioritario += 1
        return f"P{Funcoes._Contador_Prioritario:03}"

#-----------------------------------------------------------#