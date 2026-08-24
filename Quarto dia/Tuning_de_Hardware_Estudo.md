# Dia 4 — Tuning de Hardware em Banco de Dados

## 1. O que é Tuning de Hardware?

**Tuning de Hardware** é o processo de otimizar e ajustar os recursos físicos de um servidor — **CPU, Memória RAM, Disco e Rede** — para eliminar gargalos (*bottlenecks*) e permitir que o sistema de banco de dados processe informações com o máximo desempenho possível.

No contexto do MySQL, esse processo é, informalmente, chamado de "envenenar" o MySQL: significa configurar o ambiente para que o banco extraia o melhor desempenho possível do hardware disponível, reduzindo o tempo de resposta das consultas.

> 💡 **Por que isso importa?** Um banco de dados mal configurado pode ter todo seu potencial de hardware desperdiçado — mesmo em um servidor caro e potente, consultas lentas e gargalos podem ocorrer se a configuração não acompanhar os recursos físicos.

---

## 2. Tipos de Tuning

O tuning de banco de dados geralmente é dividido em três frentes complementares:

| Tipo | Foco | Exemplo |
|---|---|---|
| **Tuning de Banco de Dados / Índices** | Estrutura das tabelas e índices | Criar índices adequados, normalizar/desnormalizar tabelas |
| **Tuning de Variáveis Internas** | Configurações do próprio MySQL | Ajustar `innodb_buffer_pool_size`, `max_connections`, etc. |
| **Tuning de Hardware / SO** | Recursos físicos e sistema operacional | CPU, RAM, disco, rede, escolha de SO |

Este material foca no **terceiro tipo: Hardware e Sistema Operacional**.

---

## 3. Tuning de Hardware — Pontos-Chave

### 3.1 Sistema Operacional
- Priorizar sistemas operacionais **de 64 bits**.
- Sistemas de **32 bits** são considerados legados, geralmente encontrados apenas em servidores antigos, e possuem limitações de endereçamento de memória (máximo ~4 GB de RAM endereçável), o que é um gargalo grave para bancos de dados modernos.

### 3.2 Configuração de Memória RAM
- Uma regra prática comum é destinar cerca de **50% da RAM disponível** ao banco de dados (ex: para o buffer pool do InnoDB).
- Esse percentual não é fixo — a quantidade ideal depende de:
  - Experiência e testes no ambiente específico;
  - Tamanho da base de dados;
  - Quantidade de conexões simultâneas;
  - Outros processos/serviços rodando no mesmo servidor.

### 3.3 Variáveis de Conexão
- É preciso considerar quantos processos/aplicações acessarão o banco simultaneamente (`max_connections`).
- Múltiplas conexões concorrentes consomem memória e CPU — dimensionar mal esse parâmetro pode gerar lentidão ou recusa de conexões.

### 3.4 Leitura e Escrita em Disco
| Tipo de Disco | Característica |
|---|---|
| **HD (Hard Disk)** | Mais barato, porém mais lento (mecânico) |
| **SSD** | Leitura/escrita muito mais rápida — **melhor opção** para bancos de dados |

> Como bancos de dados fazem leitura e escrita intensivas, o tipo de disco impacta diretamente na performance geral do sistema.

---

## 4. Tuning na Nuvem

Ao usar bancos de dados em ambientes de nuvem (ex: AWS RDS, Google Cloud SQL, Azure Database), algumas preocupações de hardware são reduzidas ou terceirizadas ao provedor:

- **Preocupação menor com hardware físico** — o provedor gerencia a infraestrutura.
- **Escalabilidade**: é possível aumentar CPU, RAM ou disco sob demanda (vertical) ou distribuir carga entre instâncias (horizontal), muitas vezes com poucos cliques.
- **Disponibilidade**: provedores de nuvem oferecem recursos como replicação automática, failover e alta disponibilidade (SLA), o que exigiria muito mais esforço manual em ambiente on-premise.

---

## 5. Resumo Visual (Mapa Mental)

```
Tuning de Hardware
│
├── Sistema Operacional → 64 bits
│
├── Memória RAM → ~50% para o BD (ajustar conforme carga)
│
├── Conexões → dimensionar max_connections
│
├── Disco → preferir SSD sobre HD
│
└── Nuvem → escalabilidade + disponibilidade + menos gestão física
```

---

## 6. Perguntas para Revisão

1. Por que sistemas de 32 bits são um problema para bancos de dados modernos?
2. Qual a regra prática (não fixa) de alocação de RAM para o banco de dados?
3. Cite dois fatores que influenciam quanto de RAM realmente destinar ao banco.
4. Por que SSDs são preferíveis a HDs tradicionais em servidores de banco de dados?
5. Quais são as três frentes principais em que se pode aplicar tuning em um banco de dados?
6. Quais vantagens o tuning na nuvem oferece em comparação ao ambiente físico tradicional?

---

## 7. Consultas de Verificação de Dados (do slide anterior)

Para referência, seguem os comandos utilizados para checar a quantidade de registros nas tabelas do sistema (Sucolândia):

```sql
SELECT COUNT(*) FROM tabela_de_produtos;
SELECT COUNT(*) FROM tabela_de_clientes;
SELECT COUNT(*) FROM tabela_de_vendedores;

SELECT COUNT(*) FROM notas_fiscais;
SELECT COUNT(*) FROM itens_notas_fiscais;
```

---

## 8. Organização de Estudos (Notion)

Como sugerido no material original:
- Criar uma conta em [notion.com](https://www.notion.com/)
- Registrar anotações diariamente
- Explorar a ferramenta no plano gratuito

**Checklist sugerido de progresso:**
- [ ] Dia 1 — Entender o Papel do Administrador
- [ ] Dia 2 — Instalar e Configurar as Ferramentas
- [ ] Dia 3 — Import Data and Structured
- [ ] Dia 4 — Tuning de Hardware
