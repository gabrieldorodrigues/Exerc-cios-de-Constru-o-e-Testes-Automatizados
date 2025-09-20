describe("Teste E2E - Simulação de Login", () => {
  beforeEach(() => {
    // Intercepeta requisições de API que poderiam ser feitas em um login real
    cy.intercept("POST", "**/api/login", {
      statusCode: 200,
      body: {
        success: true,
        token: "fake-jwt-token",
        user: {
          id: 1,
          username: "testuser",
          email: "test@example.com",
        },
      },
    }).as("loginRequest");

    cy.intercept("GET", "**/api/dashboard", {
      statusCode: 200,
      body: {
        message: "Welcome to dashboard",
        data: [],
      },
    }).as("dashboardRequest");
  });

  it("Deve simular fluxo de login em site de demonstração", () => {
    // Visita site de demonstração que tem formulário de login
    cy.visit("https://the-internet.herokuapp.com/login");

    // Verifica se chegou na página de login
    cy.contains("Login Page").should("be.visible");
    cy.get("#username").should("be.visible");
    cy.get("#password").should("be.visible");

    // Preenche credenciais (credenciais válidas do site de demo)
    cy.get("#username").type("tomsmith");
    cy.get("#password").type("SuperSecretPassword!");

    // Clica no botão de login
    cy.get('button[type="submit"]').click();

    // Verifica redirecionamento para área segura
    cy.url().should("include", "/secure");
    cy.contains("Secure Area").should("be.visible");
    cy.contains("Welcome to the Secure Area").should("be.visible");

    // Verifica presença do botão de logout
    cy.get('a[href="/logout"]').should("be.visible");
  });

  it("Deve testar login com credenciais inválidas", () => {
    cy.visit("https://the-internet.herokuapp.com/login");

    // Tenta login com credenciais inválidas
    cy.get("#username").type("usuarioinvalido");
    cy.get("#password").type("senhainvalida");
    cy.get('button[type="submit"]').click();

    // Verifica mensagem de erro
    cy.get("#flash")
      .should("be.visible")
      .and("contain", "Your username is invalid!");

    // Verifica que ainda está na página de login
    cy.url().should("include", "/login");
  });

  it("Deve testar logout após login", () => {
    cy.visit("https://the-internet.herokuapp.com/login");

    // Faz login
    cy.get("#username").type("tomsmith");
    cy.get("#password").type("SuperSecretPassword!");
    cy.get('button[type="submit"]').click();

    // Verifica que está na área segura
    cy.contains("Secure Area").should("be.visible");

    // Faz logout
    cy.get('a[href="/logout"]').click();

    // Verifica que voltou para a página de login
    cy.url().should("include", "/login");
    cy.contains("Login Page").should("be.visible");

    // Verifica mensagem de logout
    cy.get("#flash")
      .should("be.visible")
      .and("contain", "You logged out of the secure area!");
  });

  it("Deve validar campos obrigatórios", () => {
    cy.visit("https://the-internet.herokuapp.com/login");

    // Tenta submeter sem preencher nada
    cy.get('button[type="submit"]').click();

    // O comportamento pode variar, mas vamos verificar se ainda está na página de login
    cy.url().should("include", "/login");

    // Preenche apenas username
    cy.get("#username").type("tomsmith");
    cy.get('button[type="submit"]').click();

    // Verifica se mostra erro relacionado à senha
    cy.get("#flash").should("be.visible");
  });

  it("Deve testar acessibilidade do formulário de login", () => {
    cy.visit("https://the-internet.herokuapp.com/login");

    // Verifica labels dos campos
    cy.get('label[for="username"]').should("contain", "Username");
    cy.get('label[for="password"]').should("contain", "Password");

    // Testa navegação por teclado - verifica se os elementos podem receber foco
    cy.get("#username").focus();
    cy.focused().should("have.id", "username");

    cy.get("#password").focus();
    cy.focused().should("have.id", "password");

    cy.get('button[type="submit"]').focus();
    cy.focused().should("have.attr", "type", "submit");
  });

  it("Deve testar preenchimento automático e segurança", () => {
    cy.visit("https://the-internet.herokuapp.com/login");

    // Verifica se campo de senha tem tipo correto
    cy.get("#password").should("have.attr", "type", "password");

    // Verifica se não há valores padrão nos campos
    cy.get("#username").should("have.value", "");
    cy.get("#password").should("have.value", "");

    // Testa preenchimento e limpeza
    cy.get("#username").type("teste").clear().should("have.value", "");
    cy.get("#password").type("senha").clear().should("have.value", "");
  });
});
