describe("Teste E2E - Navegação Básica", () => {
  beforeEach(() => {
    // Visita a página inicial antes de cada teste
    cy.visit("/");
  });

  it("Deve carregar a página inicial e verificar título", () => {
    // Verifica se o título da página contém "The Internet"
    cy.title().should("include", "The Internet");

    // Verifica se a página contém o cabeçalho esperado
    cy.get("h1").should("contain", "Welcome to the-internet");

    // Verifica se existe texto explicativo
    cy.contains("Available Examples").should("be.visible");
  });

  it("Deve verificar a estrutura da página", () => {
    // Verifica elementos essenciais da página
    cy.get("body").should("be.visible");
    cy.get("h1").should("have.length", 1);

    // Verifica se existem links de exemplos
    cy.get("ul li a").should("exist");
    cy.get("ul li a").first().should("have.attr", "href");
  });

  it("Deve testar responsividade da página", () => {
    // Testa em diferentes tamanhos de tela

    // Desktop
    cy.viewport(1280, 720);
    cy.get("h1").should("be.visible");

    // Tablet
    cy.viewport(768, 1024);
    cy.get("h1").should("be.visible");

    // Mobile
    cy.viewport(375, 667);
    cy.get("h1").should("be.visible");
  });

  it("Deve verificar performance da página", () => {
    // Verifica se a página carrega rapidamente
    cy.visit("/", { timeout: 5000 });

    // Verifica se elementos essenciais estão presentes
    cy.get("h1", { timeout: 3000 }).should("be.visible");
  });
});

describe("Teste E2E - Interações de Usuário", () => {
  it("Deve clicar no link e verificar redirecionamento", () => {
    cy.visit("/");

    // Clica no primeiro link da lista de exemplos
    cy.get("ul li a").first().click();

    // Verifica se redirecionou para uma página válida
    cy.url().should("not.eq", Cypress.config().baseUrl + "/");
  });

  it("Deve verificar acessibilidade básica", () => {
    cy.visit("/");

    // Verifica se elementos têm estrutura semântica adequada
    cy.get("h1").should("exist"); // Título principal
    cy.get("ul").should("exist"); // Lista de links
    cy.get("a").should("have.attr", "href"); // Link funcional

    // Verifica navegação por teclado
    cy.get("ul li a").first().focus();
    cy.focused().should("have.attr", "href");
  });
});
