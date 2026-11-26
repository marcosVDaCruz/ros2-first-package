# Meu Primeiro Pacote ROS 2

## Sobre

Este projeto foi desenvolvido durante meus estudos de ROS 2, com o objetivo de compreender os conceitos fundamentais de Nodes, Topics, Publishers e Subscribers.

O pacote contém dois Nodes desenvolvidos em Python:

- **Publicador:** envia mensagens de texto pelo Topic `/mensagem`.
- **Assinante:** recebe e exibe as mensagens publicadas.

## Tecnologias utilizadas

- ROS 2 Jazzy
- Python 3
- Docker
- Colcon
- Git

## Estrutura do projeto

```text
meu_primeiro_no/
├── meu_primeiro_no/
│   ├── publicador.py
│   ├── assinante.py
│   └── __init__.py
├── resource/
├── package.xml
├── setup.py
└── setup.cfg
```

## Comunicação

O Publisher envia mensagens do tipo `std_msgs/msg/String` pelo Topic `/mensagem`.

O Subscriber monitora esse Topic e exibe as mensagens recebidas no terminal.

## Compilação

Dentro do Workspace ROS 2:

```bash
colcon build --packages-select meu_primeiro_no
```

Carregar o Workspace:

```bash
source install/setup.bash
```

## Execução

Terminal 1:

```bash
ros2 run meu_primeiro_no publicador
```

Terminal 2:

```bash
ros2 run meu_primeiro_no assinante
```

## Objetivos de aprendizagem

- Criar um pacote ROS 2 em Python.
- Desenvolver Nodes.
- Utilizar Publishers e Subscribers.
- Compreender Topics e Messages.
- Compilar pacotes com Colcon.
- Utilizar Git e GitHub para versionamento.

## Autor

Estudante de Ciência da Computação, desenvolvendo conhecimentos em robótica, ROS 2, programação e sistemas autônomos.
Objetivo com este estudo é desenvolver um drone autônomo com a tecnologia do ROS2.
