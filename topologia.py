from mininet.topo import Topo
from mininet.net import Mininet
from mininet.node import RemoteController
from mininet.cli import CLI
from mininet.log import setLogLevel




class TopologiaDiamante(Topo):
    def build(self):
        # 1. Adicionando os Hosts (Origem e Destino)
        h1 = self.addHost('h1')
        h2 = self.addHost('h2')

        # 2. Adicionando os Switches
        s1 = self.addSwitch('s1') # Switch de Entrada
        s2 = self.addSwitch('s2') # Rota Superior
        s3 = self.addSwitch('s3') # Rota Inferior
        s4 = self.addSwitch('s4') # Switch de Saída

        # 3. Criando os Links (Múltiplos caminhos para o agente decidir)
        self.addLink(h1, s1)
        
        # Bifurcação
        self.addLink(s1, s2) # Caminho A
        self.addLink(s1, s3) # Caminho B
        
        # Convergência
        self.addLink(s2, s4) # Caminho A
        self.addLink(s3, s4) # Caminho B
        
        self.addLink(s4, h2)

if __name__ == '__main__':
    # Configura o log para exibir informações úteis no terminal
    setLogLevel('info')
    
    # Inicializa a topologia
    topo = TopologiaDiamante()
    
    # Cria a rede apontando para o controlador remoto (POX) na porta padrão 6633
    net = Mininet(topo=topo, controller=lambda name: RemoteController(name, ip='127.0.0.1', port=6633))
    
    # Inicia a simulação
    net.start()
    
    # Abre o terminal interativo do Mininet
    CLI(net)
    
    # Encerra a rede quando o usuário digitar 'exit'
    net.stop()