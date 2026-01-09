# 📋 PROJETO DE IMPLEMENTAÇÃO
# PLATAFORMA BRINN BUSINESS PARTNER (BBP)

---

## 📌 Sumário Executivo

A **Plataforma BBP** é um sistema web de gestão de parceiros comerciais para a Brinn Consulting. O sistema permitirá o gerenciamento centralizado de parceiros (BBPs), controle de propostas/contratos, dashboards de performance, rankings e suporte técnico/comercial.

---

## 1. ESCOPO DO PROJETO

### 1.1 Módulos a Serem Desenvolvidos

| # | Módulo | Descrição |
|---|--------|-----------|
| 1 | **Autenticação** | Login, recuperação de senha, troca de senha |
| 2 | **Painel BBP** | Dashboard individual do parceiro |
| 3 | **Suporte Técnico** | Sistema de chamados para problemas técnicos |
| 4 | **Suporte Comercial** | Sistema de chamados para apoio comercial |
| 5 | **Solicitação de Propostas** | Formulário e gestão de propostas/contratos |
| 6 | **Dashboards** | Individual, Time e Geral |
| 7 | **Rankings** | Geral, por Time e entre Times |
| 8 | **Materiais/Treinamentos** | Downloads e vídeos |
| 9 | **Backoffice Admin** | Painel administrativo Brinn |

### 1.2 Funcionalidades Detalhadas

#### 🔐 Módulo de Autenticação
- Login com e-mail e senha
- Recuperação de senha via e-mail
- Troca de senha pelo usuário
- Sessões seguras com JWT
- Controle de permissões por perfil (BBP/Admin)

#### 📊 Dashboards
**Dashboard Individual:**
- Propostas/contratos solicitados
- Propostas/contratos fechados
- Propostas/contratos perdidos
- Expectativa de receita
- Receita efetiva gerada

**Dashboard do Time:**
- Consolidação dos indicadores do time

**Dashboard Geral:**
- Visão consolidada da operação BBP

#### 🏆 Rankings
- Ranking Geral de BBPs
- Ranking Interno do Time
- Ranking entre Times
- Filtros e ordenação

#### 🎫 Sistema de Suporte
**Suporte Técnico:**
- Abertura de chamados
- Categorização de problemas
- Histórico de chamados
- Status (aberto, em atendimento, resolvido)

**Suporte Comercial:**
- Solicitação de apoio comercial
- Tipos de apoio
- Histórico e acompanhamento

#### 📝 Solicitação de Propostas/Contratos
- Formulário completo de solicitação
- Campos automáticos (BBP, Time, Data)
- Envio automático de e-mail para responsáveis
- Histórico de solicitações
- Status de acompanhamento

#### 📚 Materiais e Treinamentos
- Área de downloads por categoria
- Biblioteca de vídeos
- Organização por temas
- Player de vídeo integrado

#### ⚙️ Backoffice Administrativo
- CRUD de usuários BBP
- Gestão de times
- Alimentação de dados de performance
- Gerenciamento de chamados
- Upload de materiais e vídeos
- Exportação de relatórios
- Configuração de rankings e dashboards

---

## 2. ARQUITETURA TÉCNICA PROPOSTA

### 2.1 Stack Tecnológico

| Camada | Tecnologia | Justificativa |
|--------|------------|---------------|
| **Frontend** | React.js + TypeScript | Modernidade, performance, componentização |
| **UI Framework** | Tailwind CSS + Shadcn/UI | Interface corporativa e responsiva |
| **Backend** | Node.js + Express | Escalabilidade e performance |
| **Banco de Dados** | PostgreSQL | Robustez, relacionamentos complexos |
| **Autenticação** | JWT + bcrypt | Segurança padrão de mercado |
| **E-mail** | Nodemailer + SMTP | Envio automático de notificações |
| **Hospedagem** | AWS / Vercel + Railway | Alta disponibilidade |
| **Armazenamento** | AWS S3 / Cloudinary | Arquivos e vídeos |

### 2.2 Diagrama de Arquitetura

```
┌─────────────────────────────────────────────────────────────┐
│                    PLATAFORMA BBP                           │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐     │
│  │   PORTAL    │    │   PORTAL    │    │   BACKOFFICE│     │
│  │    BBP      │    │   PÚBLICO   │    │    ADMIN    │     │
│  └──────┬──────┘    └──────┬──────┘    └──────┬──────┘     │
│         │                  │                  │             │
│         └──────────────────┼──────────────────┘             │
│                           │                                │
│                    ┌──────▼──────┐                         │
│                    │   API REST  │                         │
│                    │  (Node.js)  │                         │
│                    └──────┬──────┘                         │
│                           │                                │
│         ┌─────────────────┼─────────────────┐              │
│         │                 │                 │              │
│  ┌──────▼──────┐   ┌──────▼──────┐   ┌──────▼──────┐      │
│  │ PostgreSQL  │   │    S3/CDN   │   │   SMTP      │      │
│  │  Database   │   │   Storage   │   │   E-mail    │      │
│  └─────────────┘   └─────────────┘   └─────────────┘      │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### 2.3 Modelo de Dados Simplificado

```
┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│    USERS     │────▶│    TEAMS     │     │   TICKETS    │
├──────────────┤     ├──────────────┤     ├──────────────┤
│ id           │     │ id           │     │ id           │
│ email        │     │ name         │     │ user_id      │
│ password     │     │ description  │     │ type         │
│ name         │     │ created_at   │     │ category     │
│ role         │     └──────────────┘     │ status       │
│ team_id      │                          │ description  │
│ status       │     ┌──────────────┐     │ created_at   │
└──────────────┘     │  PROPOSALS   │     └──────────────┘
                     ├──────────────┤
                     │ id           │     ┌──────────────┐
                     │ user_id      │     │  MATERIALS   │
                     │ company_name │     ├──────────────┤
                     │ cnpj         │     │ id           │
                     │ service_type │     │ title        │
                     │ description  │     │ category     │
                     │ expected_rev │     │ type         │
                     │ actual_rev   │     │ file_url     │
                     │ status       │     │ created_at   │
                     │ created_at   │     └──────────────┘
                     └──────────────┘
```

---

## 3. CRONOGRAMA DE DESENVOLVIMENTO

### 3.1 Visão Geral das Fases

| Fase | Descrição | Duração | Semanas |
|------|-----------|---------|---------|
| **Fase 1** | Setup + Autenticação + Base | 2 semanas | S1-S2 |
| **Fase 2** | Solicitação de Propostas + Suporte | 2 semanas | S3-S4 |
| **Fase 3** | Dashboards + Rankings | 2 semanas | S5-S6 |
| **Fase 4** | Materiais + Backoffice | 2 semanas | S7-S8 |
| **Fase 5** | Testes + Deploy + Ajustes | 2 semanas | S9-S10 |
| **TOTAL** | | **10 semanas** | |

### 3.2 Cronograma Detalhado (Gráfico de Gantt)

```
SEMANA      │ 1 │ 2 │ 3 │ 4 │ 5 │ 6 │ 7 │ 8 │ 9 │10 │
────────────┼───┼───┼───┼───┼───┼───┼───┼───┼───┼───┤
FASE 1      │███│███│   │   │   │   │   │   │   │   │
────────────┼───┼───┼───┼───┼───┼───┼───┼───┼───┼───┤
FASE 2      │   │   │███│███│   │   │   │   │   │   │
────────────┼───┼───┼───┼───┼───┼───┼───┼───┼───┼───┤
FASE 3      │   │   │   │   │███│███│   │   │   │   │
────────────┼───┼───┼───┼───┼───┼───┼───┼───┼───┼───┤
FASE 4      │   │   │   │   │   │   │███│███│   │   │
────────────┼───┼───┼───┼───┼───┼───┼───┼───┼───┼───┤
FASE 5      │   │   │   │   │   │   │   │   │███│███│
────────────┴───┴───┴───┴───┴───┴───┴───┴───┴───┴───┘
```

### 3.3 Detalhamento por Fase

#### 📦 FASE 1 - Setup e Autenticação (Semanas 1-2)
| Entrega | Descrição |
|---------|-----------|
| 1.1 | Configuração do ambiente de desenvolvimento |
| 1.2 | Setup do banco de dados PostgreSQL |
| 1.3 | Estrutura base do projeto (frontend + backend) |
| 1.4 | Sistema de autenticação (login/logout) |
| 1.5 | Recuperação e troca de senha |
| 1.6 | Layout base e navegação |
| 1.7 | Controle de permissões (BBP/Admin) |

#### 📦 FASE 2 - Propostas e Suporte (Semanas 3-4)
| Entrega | Descrição |
|---------|-----------|
| 2.1 | Formulário de solicitação de propostas |
| 2.2 | Listagem e histórico de propostas |
| 2.3 | Envio automático de e-mails |
| 2.4 | Sistema de chamados - Suporte Técnico |
| 2.5 | Sistema de chamados - Suporte Comercial |
| 2.6 | Histórico e status de chamados |
| 2.7 | Notificações por e-mail |

#### 📦 FASE 3 - Dashboards e Rankings (Semanas 5-6)
| Entrega | Descrição |
|---------|-----------|
| 3.1 | Dashboard Individual do BBP |
| 3.2 | Dashboard do Time |
| 3.3 | Dashboard Geral |
| 3.4 | Gráficos e indicadores visuais |
| 3.5 | Ranking Geral de BBPs |
| 3.6 | Ranking Interno do Time |
| 3.7 | Ranking entre Times |

#### 📦 FASE 4 - Materiais e Backoffice (Semanas 7-8)
| Entrega | Descrição |
|---------|-----------|
| 4.1 | Área de downloads (materiais) |
| 4.2 | Área de vídeos/treinamentos |
| 4.3 | Upload e gestão de arquivos |
| 4.4 | CRUD de usuários BBP (Admin) |
| 4.5 | Gestão de times (Admin) |
| 4.6 | Gestão de performance (Admin) |
| 4.7 | Gestão de chamados (Admin) |
| 4.8 | Relatórios e exportações |

#### 📦 FASE 5 - Testes e Deploy (Semanas 9-10)
| Entrega | Descrição |
|---------|-----------|
| 5.1 | Testes de integração |
| 5.2 | Testes de usabilidade |
| 5.3 | Correção de bugs |
| 5.4 | Otimização de performance |
| 5.5 | Configuração de ambiente de produção |
| 5.6 | Deploy em produção |
| 5.7 | Documentação técnica |
| 5.8 | Treinamento da equipe Brinn |

---

## 4. ORÇAMENTO

### 4.1 Composição da Equipe

| Profissional | Função | Dedicação |
|--------------|--------|-----------|
| Desenvolvedor Full Stack Sênior | Desenvolvimento principal | 100% |
| Designer UI/UX | Interface e experiência | 30% |
| DevOps | Infraestrutura e deploy | 20% |

### 4.2 Investimento por Fase

| Fase | Descrição | Valor (R$) |
|------|-----------|------------|
| **Fase 1** | Setup + Autenticação + Base | R$ 8.000,00 |
| **Fase 2** | Solicitação de Propostas + Suporte | R$ 10.000,00 |
| **Fase 3** | Dashboards + Rankings | R$ 10.000,00 |
| **Fase 4** | Materiais + Backoffice Admin | R$ 10.000,00 |
| **Fase 5** | Testes + Deploy + Ajustes | R$ 7.000,00 |
| | **SUBTOTAL DESENVOLVIMENTO** | **R$ 45.000,00** |

### 4.3 Custos de Infraestrutura (Estimativa Mensal)

| Item | Descrição | Valor Mensal (R$) |
|------|-----------|-------------------|
| Hospedagem | Servidor cloud (AWS/Vercel) | R$ 200,00 - R$ 500,00 |
| Banco de Dados | PostgreSQL gerenciado | R$ 100,00 - R$ 300,00 |
| Armazenamento | S3/Cloudinary para arquivos | R$ 50,00 - R$ 200,00 |
| E-mail | Serviço SMTP (SendGrid/Mailgun) | R$ 50,00 - R$ 100,00 |
| Domínio + SSL | Certificado e domínio | R$ 30,00 |
| | **TOTAL MENSAL ESTIMADO** | **R$ 430,00 - R$ 1.130,00** |

### 4.4 Resumo do Investimento

```
┌─────────────────────────────────────────────────────────────┐
│                   RESUMO DO ORÇAMENTO                       │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  💻 DESENVOLVIMENTO                                         │
│     Valor Total: R$ 45.000,00                               │
│     Prazo: 10 semanas                                       │
│                                                             │
│  ☁️  INFRAESTRUTURA (mensal)                                │
│     Estimativa: R$ 430,00 a R$ 1.130,00/mês                 │
│                                                             │
│  📋 CONDIÇÕES DE PAGAMENTO                                  │
│     • 30% na assinatura do contrato                         │
│     • 30% na entrega da Fase 2                              │
│     • 40% na entrega final                                  │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## 5. CONDIÇÕES E OBSERVAÇÕES

### 5.1 O que está incluído
✅ Desenvolvimento completo de todos os módulos descritos  
✅ Design responsivo (desktop e mobile)  
✅ Integração com serviço de e-mail  
✅ Deploy em ambiente de produção  
✅ Documentação técnica básica  
✅ Treinamento de uso (2 horas)  
✅ Suporte técnico por 30 dias após entrega  

### 5.2 O que NÃO está incluído
❌ Custos de infraestrutura (pagos pelo cliente)  
❌ Registro de domínio (se necessário)  
❌ Integrações com sistemas de terceiros não especificados  
❌ Desenvolvimento de app mobile nativo  
❌ Manutenção contínua após período de garantia  

### 5.3 Premissas
- Cliente fornecerá feedback em até 3 dias úteis para validações
- Conteúdo inicial (textos, imagens, materiais) será fornecido pelo cliente
- Acesso às credenciais de e-mail SMTP será fornecido pelo cliente
- Reuniões semanais de alinhamento (30-60 min)

### 5.4 Garantias
- 30 dias de garantia para correção de bugs após entrega final
- Código-fonte entregue ao cliente
- Documentação de deploy e manutenção

---

## 6. PRÓXIMOS PASSOS

1. **Aprovação do orçamento** - Cliente confirma proposta
2. **Assinatura do contrato** - Formalização
3. **Kickoff do projeto** - Reunião inicial de alinhamento
4. **Início do desenvolvimento** - Fase 1

---

## 7. CONTATO

Para dúvidas ou esclarecimentos sobre esta proposta:

📧 **E-mail:** [seu-email@exemplo.com]  
📱 **Telefone:** [seu-telefone]  
📅 **Validade da proposta:** 30 dias

---

*Documento gerado em: Janeiro/2026*  
*Versão: 1.0*
