from Funcoes import Funcoes
from Pilha import Pilha
from collections import deque

class Atividade_ED:

      def __init__(self):
            # Pilhas para armazenar o histórico de senhas geradas
            self.pilha_senhas_normais = Pilha()
            self.pilha_senhas_prioritarias = Pilha()
            # Filas de atendimento separadas e contador para a regra de negócio
            self.fila_normal = deque()
            self.fila_prioritaria = deque()
            self.contador_normais_chamadas = 0
            # Inicializa com 3 postos de atendimento ativos e livres
            self.MAX_POSTOS = 5
            self.postos_atendimento = {}
            for i in range(1, 4): # Cria os postos de 1 a 3
                  self.postos_atendimento[i] = {'estado': 'livre', 'senha_atual': None}


      def menu(self):
            while True:
                        print("\n=== SISTEMA DE SENHAS ===")
                        print("[1] Gerar senha NORMAL")
                        print("[2] Gerar senha PRIORITÁRIA")
                        print("[3] Chamar próxima senha para atendimento")
                        print("[4] Visualizar filas")
                        print("[5] Liberar posto de atendimento")
                        print("[6] Gerenciar postos de atendimento")
                        print("[7] Visualizar status completo")
                        print("[0] Sair")
                  
                        opcao = input("Escolha uma opção: ")
            
                        if opcao == "1":
                              senha = Funcoes.gerar_senha_normal()
                              self.pilha_senhas_normais.empilhar(senha)
                              self.fila_normal.append(senha) # Adiciona na fila normal
                              print(f"\n Sua senha NORMAL é: {senha}")

                        elif opcao == "2":
                              senha = Funcoes.gerar_senha_prioritaria()
                              self.pilha_senhas_prioritarias.empilhar(senha)
                              self.fila_prioritaria.append(senha) # Adiciona na fila prioritária
                              print (f"\n Sua senha PRIORITÁRIA é: {senha}")

                        elif opcao == "3":
                              # REGRA: Chamar prioritária se houver e (o contador de normais for >= 2 OU a fila normal estiver vazia)
                              chamar_prioritaria = self.fila_prioritaria and \
                                                 (self.contador_normais_chamadas >= 2 or not self.fila_normal)
                              self.chamar_senha_para_posto()

                              if chamar_prioritaria:
                                    proxima_senha = self.fila_prioritaria.popleft()
                                    self.contador_normais_chamadas = 0 # Zera o contador após chamar uma prioritária
                                    print(f"\nChamando senha PRIORITÁRIA: {proxima_senha}")
                              elif self.fila_normal:
                                    proxima_senha = self.fila_normal.popleft()
                                    self.contador_normais_chamadas += 1 # Incrementa o contador de normais
                                    print(f"\nChamando senha NORMAL: {proxima_senha}")
                              else:
                                    print("\nNão há senhas na fila de atendimento.")

                        elif opcao == "4":
                              print("\n--- Status Atual ---")
                              print(f"Fila de Atendimento Prioritário: {list(self.fila_prioritaria)}")
                              print(f"Fila de Atendimento Normal: {list(self.fila_normal)}")
                              print(f"Total de senhas normais geradas: {len(self.pilha_senhas_normais)}")
                              print(f"Total de senhas prioritárias geradas: {len(self.pilha_senhas_prioritarias)}")
                              print(f"(Contador de chamadas normais desde a última prioritária: {self.contador_normais_chamadas})")
                              print("--------------------")
                        
                        elif opcao == "5":
                              self.liberar_posto()


                        elif opcao == "6":
                              self.gerenciar_postos()

                        elif opcao == "7":
                              self.visualizar_status()

                        elif opcao == "0":
                              print ("\nEncerrando o sistema. Até logo!")
                              break
                        
                        else:
                              print("\nOpção inválida! Tente novamente.")

      def chamar_senha_para_posto(self):
            posto_livre = None
            for i, info in self.postos_atendimento.items():
                  if info['estado'] == 'livre':
                        posto_livre = i
                        break
            
            if posto_livre is None:
                  print("\nTodos os postos de atendimento estão ocupados.")
                  return

            # REGRA: Chamar prioritária se houver e (o contador de normais for >= 2 OU a fila normal estiver vazia)
            chamar_prioritaria = self.fila_prioritaria and \
                               (self.contador_normais_chamadas >= 2 or not self.fila_normal)

            proxima_senha = None
            if chamar_prioritaria:
                  proxima_senha = self.fila_prioritaria.popleft()
                  self.contador_normais_chamadas = 0
            elif self.fila_normal:
                  proxima_senha = self.fila_normal.popleft()
                  self.contador_normais_chamadas += 1
            
            if proxima_senha:
                  self.postos_atendimento[posto_livre]['estado'] = 'ocupado'
                  self.postos_atendimento[posto_livre]['senha_atual'] = proxima_senha
                  print(f"\nSenha {proxima_senha} chamada para o Posto de Atendimento {posto_livre}.")
            else:
                  print("\nNão há senhas na fila de atendimento.")

      def liberar_posto(self):
            try:
                  posto_num = int(input("Digite o número do posto a ser liberado: "))
                  if posto_num in self.postos_atendimento:
                        if self.postos_atendimento[posto_num]['estado'] == 'ocupado':
                              senha_antiga = self.postos_atendimento[posto_num]['senha_atual']
                              self.postos_atendimento[posto_num]['estado'] = 'livre'
                              self.postos_atendimento[posto_num]['senha_atual'] = None
                              print(f"\nPosto {posto_num} liberado (atendia a senha {senha_antiga}).")
                        else:
                              print(f"\nO Posto {posto_num} já está livre.")
                  else:
                        print("\nNúmero de posto inválido.")
            except ValueError:
                  print("\nEntrada inválida. Por favor, digite um número.")

      def gerenciar_postos(self):
            acao = input("Deseja [A]tivar ou [D]esativar um posto? ").upper()
            if acao == 'A':
                  if len(self.postos_atendimento) >= self.MAX_POSTOS:
                        print(f"\nNúmero máximo de {self.MAX_POSTOS} postos já atingido.")
                        return
                  novo_posto_num = len(self.postos_atendimento) + 1
                  self.postos_atendimento[novo_posto_num] = {'estado': 'livre', 'senha_atual': None}
                  print(f"\nPosto de Atendimento {novo_posto_num} ativado.")
            elif acao == 'D':
                  if len(self.postos_atendimento) <= 3:
                        print("\nNão é possível desativar. O mínimo de 3 postos deve ser mantido.")
                        return
                  posto_a_remover = len(self.postos_atendimento)
                  if self.postos_atendimento[posto_a_remover]['estado'] == 'ocupado':
                        print(f"\nNão é possível desativar o Posto {posto_a_remover}, pois ele está ocupado.")
                        return
                  del self.postos_atendimento[posto_a_remover]
                  print(f"\nPosto de Atendimento {posto_a_remover} desativado.")
            else:
                  print("\nOpção inválida.")

      def visualizar_status(self):
            print("\n--- Status Completo do Sistema ---")
            print("\n[Postos de Atendimento]")
            for i, info in sorted(self.postos_atendimento.items()):
                  status = f"Estado: {info['estado']}"
                  if info['senha_atual']:
                        status += f", Atendendo: {info['senha_atual']}"
                  print(f"Posto {i}: {status}")
            
            print("\n[Filas de Espera]")
            print(f"Fila Prioritária: {list(self.fila_prioritaria)}")
            print(f"Fila Normal: {list(self.fila_normal)}")
            print(f"(Contador de chamadas normais: {self.contador_normais_chamadas})")
            print("------------------------------------")

if __name__ == '__main__':
      sistema = Atividade_ED()
      sistema.menu()
