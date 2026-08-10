# Plataforma-microsservi-os-com-DockerCompose-e-Kubernetes-
# Pedidos Veloz

Projeto acadêmico de Cloud DevOps para uma plataforma de pedidos baseada em microsserviços.

## Arquitetura

A aplicação é composta pelos seguintes serviços:

- API Gateway
- Serviço de Pedidos
- Serviço de Estoque
- Serviço de Pagamento
- PostgreSQL

A aplicação utiliza Docker para conteinerização, Docker Compose para o ambiente local e Kubernetes para a orquestração.

## Tecnologias

- Python
- Flask
- Docker
- Docker Compose
- PostgreSQL
- Kubernetes
- GitHub Actions
- Terraform

## Estrutura

```text
pedidos-veloz/
├── gateway/
├── pedidos/
├── estoque/
├── pagamento/
├── kubernetes/
├── terraform/
├── .github/
├── docker-compose.yml
└── README.md
