# Controlador SDN Autônomo com Inteligência Artificial

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Mininet](https://img.shields.io/badge/Mininet-Network_Emulator-blue?style=for-the-badge)
![Scikit-Learn](https://img.shields.io/badge/scikit--learn-%23F7931E.svg?style=for-the-badge&logo=scikit-learn&logoColor=white)
![Pandas](https://img.shields.io/badge/pandas-%23150458.svg?style=for-the-badge&logo=pandas&logoColor=white)

Este repositório contém a implementação de um Controlador de Redes Definidas por Software (SDN) equipado com Inteligência Artificial. O projeto visa resolver o problema da "cegueira" e ineficiência do roteamento tradicional em topologias com caminhos redundantes.

O objetivo do sistema é mitigar o congestionamento de rotas de forma **100% autônoma**. Utilizando o controlador POX e o protocolo OpenFlow, um agente inteligente analisa o tráfego da rede passivamente. Ao detectar anomalias utilizando o modelo de *Machine Learning* **Isolation Forest**, o controlador aplica regras físicas de roteamento dinâmico e *Traffic Shaping* (QoS) diretamente no hardware virtual para neutralizar agressões à rede e, após um período, promove a auto-cura do sistema.

## 🧠 Arquitetura da Solução

O projeto é estruturado em três camadas principais:
1. **Plano de Dados (Mininet):** Topologia virtual em formato de diamante composta por quatro *switches* Open vSwitch (OVS) e dois *hosts* finais (`h1` e `h2`).
2. **Plano de Controle (POX):** Gerenciamento base da rede utilizando os módulos nativos `openflow.discovery`, `openflow.spanning_tree` (STP) e `forwarding.l2_learning`.
3. **Plano de Aplicação (Agente Inteligente):** Módulo customizado desenvolvido em Python (`agente_inteligente.py`) que consome dados de telemetria, estrutura-os utilizando **Pandas** e toma decisões autônomas de bloqueio/QoS baseadas nas previsões do **Scikit-Learn**.

---

## ⚙️ Pré-requisitos

Para executar este projeto, você precisará de um ambiente Linux (recomenda-se Ubuntu) com as seguintes ferramentas instaladas:

* [Mininet](http://mininet.org/)
* [Controlador POX](https://github.com/noxrepo/pox)
* Python 3
* Ferramenta de testes de rede `iperf`

**Bibliotecas Python:**
```bash
sudo pip3 install pandas scikit-learn
```

---

## 🚀 Como Executar o Projeto (Passo a Passo)

Siga rigorosamente as instruções abaixo para simular o ambiente, gerar o congestionamento e observar a Inteligência Artificial resolvendo o problema em tempo real.

### Passo 1: Limpeza do Ambiente
Antes de iniciar, certifique-se de que não há simulações presas na memória do Mininet. No terminal, execute:
```bash
sudo mn -c
```

### Passo 2: Inicialização do Controlador SDN (POX)
Abra um terminal, navegue até a pasta do controlador POX e inicie o sistema acoplando os módulos nativos de rede ao nosso Agente Inteligente:
```bash
python3 pox.py openflow.discovery openflow.spanning_tree forwarding.l2_learning agente_inteligente
```
*(Deixe este terminal aberto para visualizar os logs de decisão da IA).*

### Passo 3: Inicialização da Topologia
Abra um **segundo terminal**, navegue até a pasta deste projeto e inicie a topologia virtual em diamante:
```bash
sudo python3 topologia.py
```
Aguarde cerca de 15 segundos para que o protocolo STP bloqueie as portas redundantes e faça a rede convergir. 

Para que os *switches* aprendam o caminho para todos os computadores, execute no prompt do Mininet:
```bash
mininet> pingall
```

### Passo 4: Demonstração da Ação da IA (O Ataque)
Agora, vamos estressar a rede para acionar o sistema cognitivo. No prompt do Mininet, abra os terminais dos *hosts* 1 e 2:
```bash
mininet> xterm h1 h2
```

No terminal do **h2 (Servidor)**, inicie o `iperf` em modo de escuta:
```bash
iperf -s
```

No terminal do **h1 (Atacante/Cliente)**, inicie o disparo massivo de tráfego TCP na direção do h2:
```bash
iperf -c 10.0.0.2 -t 30 -i 1
```

### Passo 5: Observação dos Resultados
1. **Detecção:** Acompanhe o terminal do POX (Passo 2). Em poucos segundos, o *Isolation Forest* alertará sobre uma **Anomalia Multidimensional** e indicará a aplicação de QoS.
2. **Mitigação:** Observe o terminal do `h1`. A velocidade de transferência, que inicialmente estava na casa dos Gigabits/s, cairá instantaneamente e será estrangulada para **10 Mbps**.
3. **Auto-Cura:** A IA aplica a punição de forma temporária. Após o temporizador de 15 segundos expirar, o limitador no *Kernel* é removido e a largura de banda retorna à sua capacidade máxima nativa.

---

## 👨‍💻 Autor

Desenvolvido por **Hipólito Barbosa Gomes** como parte da demonstração de controle autônomo de tráfego utilizando Machine Learning em redes OpenFlow.