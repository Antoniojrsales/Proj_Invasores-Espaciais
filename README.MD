# Invasores Espaciais 🚀

![Python](https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python)
![Pygame](https://img.shields.io/badge/Pygame-2.6.1-green?style=for-the-badge&logo=pygame)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

![Gameplay do Jogo](gameplay.gif)

## 📄 Sobre o Projeto

Este projeto é um jogo 2D de tiro espacial, no estilo "Space Invaders", desenvolvido como parte do trabalho da disciplina de Linguagem de Programação Aplicada. O jogo foi construído do zero em Python, utilizando a biblioteca Pygame para a renderização gráfica e a gestão de eventos.

O objetivo do jogador é sobreviver o máximo de tempo possível, destruindo hordas de inimigos e desviando de obstáculos espaciais para alcançar a maior pontuação.

---

## ✨ Principais Funcionalidades

* **Menu Principal:** Tela de início com música e instruções claras.
* **Sistema de Estados:** O jogo alterna de forma organizada entre Menu, Jogo e Tela de Game Over.
* **Modo Sobrevivência Infinito:** Após destruir uma horda de inimigos, uma nova onda mais rápida aparece, criando um desafio crescente.
* **Múltiplos Obstáculos:** Além dos inimigos, o jogador precisa desviar de **meteoros** e **satélites** com movimentos aleatórios.
* **Sistema de Vidas:** O jogador começa com 3 vidas e as perde ao ser atingido por lasers inimigos ou obstáculos.
* **Placar de Pontos:** O placar é atualizado em tempo real à medida que o jogador destrói inimigos e obstáculos.
* **Trilha Sonora Dinâmica:** Músicas diferentes para o Menu, Jogo e tela de Game Over, adaptando-se ao clima da partida.
* **Código Modularizado:** O projeto foi estruturado de forma organizada, separando cada entidade do jogo (Jogador, Inimigo, Laser, etc.) em sua própria classe e arquivo.

---

## 🛠️ Como Executar o Projeto

Para rodar este projeto em sua máquina, siga os passos abaixo:

1.  **Clone o repositório:**
    ```bash
    git clone [https://github.com/Antoniojrsales/Proj_Invasores-Espaciais)
    ```

2.  **Crie e ative um ambiente virtual:**
    ```bash
    # Para Windows
    python -m venv venv
    .\venv\Scripts\activate

    # Para macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Execute o jogo:**
    ```bash
    python main.py
    ```

---

## ⌨️ Controles

* **Seta para a Esquerda:** Mover a nave para a esquerda
* **Seta para a Direita:** Mover a nave para a direita
* **Barra de Espaço:** Atirar
* **ENTER:** Iniciar o jogo / Jogar novamente

---

## 🏛️ Estrutura do Projeto

O código-fonte está localizado na pasta `src/` e é dividido da seguinte forma para uma melhor organização:

* `main.py`: Ponto de entrada do aplicativo. Responsável por iniciar o jogo.
* `game.py`: A classe principal que gerencia o loop do jogo, os estados e a orquestração de todos os elementos.
* `settings.py`: Arquivo central de configurações e constantes (tamanho da tela, cores, velocidades, etc.).
* `menu.py`: Classe que gerencia a lógica e a exibição da tela de menu.
* `player.py`: Classe que define o comportamento da nave do jogador.
* `enemy.py`: Classe que define o comportamento dos inimigos (UFOs).
* `laser.py` / `enemy_laser.py`: Classes para os projéteis do jogador e dos inimigos.
* `meteor.py` / `satelite.py`: Classes para os obstáculos aleatórios.

---

## ⚖️ Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

---

## 👨‍💻 Autor

Feito com ❤️ por **[ANTONIOJRSALES]**

[![LinkedIn](https://www.linkedin.com/in/antonio-gomes-31bb18137/)]
[![GitHub](https://github.com/Antoniojrsales)]