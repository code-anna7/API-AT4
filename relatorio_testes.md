# Relatório de Testes da API 

## Visão Geral
Este relatório descreve os testes realizados nos endpoints da API desenvolvida com:
- Python Flask
- MySQL
- DBeaver
- Postman/Insomnia

Os testes foram executados localmente em `http://localhost:5000`.

## Endpoints testados
| Método | Endpoint | Descrição | Resultado |
|--------|-----------|-----------|-----------|
| POST | /produtos | Cadastrar produto | Sucesso |
| GET | /produtos | Listar produtos | Sucesso |
| GET | /produtos/{id} | Buscar produto específico | Sucesso |
| PUT | /produtos/{id} | Atualizar produto | Sucesso |
| DELETE | /produtos/{id} | Excluir produto | Sucesso |

## Evidências
As evidências dos testes estão disponíveis na pasta:
**/evidencias/**

## Conclusão
Todos os endpoints funcionaram corretamente conforme solicitado. A API conecta-se ao MySQL, realiza operações CRUD e retorna respostas adequadas.
