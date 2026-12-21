# Fundamentos de Cibersegurança

## Conceitos Essenciais

**Vulnerabilidade**: é uma brecha ou fraqueza em um sistema, código ou processo que pode ser explorada — por exemplo, uma consulta SQL montada por concatenação, sem validar o que o usuário digitou.

**Ameaça**: é quem ou o que pode explorar essa vulnerabilidade — um atacante, um script automatizado tentando senhas, ou até um erro humano.

**Risco**: é a combinação entre a chance de a ameaça explorar a vulnerabilidade com sucesso e o impacto causado caso isso aconteça. É o risco que define a prioridade de correção, não a vulnerabilidade isolada.

## Tríade CID (CIA Triad)

**Confidencialidade**: garante que só quem tem permissão acessa a informação — por exemplo, impedir que dados de outros usuários vazem numa falha de autenticação.

**Integridade**: garante que a informação não seja alterada de forma indevida — por exemplo, impedir que alguém edite registros no banco sem autorização.

**Disponibilidade**: garante que o sistema esteja no ar e acessível quando necessário — por exemplo, resistir a um ataque que tenta derrubar o serviço.

## Boas Práticas Defensivas

- **Menor privilégio**: cada usuário ou processo deve ter só o acesso mínimo necessário para sua função.
- **Validar e parametrizar entradas**: nunca confiar no que o usuário digita; usar consultas parametrizadas em vez de concatenar strings em SQL.
- **Manter sistemas atualizados**: aplicar patches de segurança assim que disponíveis, fechando vulnerabilidades conhecidas.
- **Não expor serviços sem necessidade**: painéis administrativos, bancos de dados e serviços internos não devem ficar acessíveis diretamente pela internet sem um motivo real.