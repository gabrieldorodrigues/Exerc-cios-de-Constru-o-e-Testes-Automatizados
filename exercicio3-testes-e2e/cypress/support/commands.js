// ***********************************************
// Comandos customizados do Cypress
// ***********************************************

// Comando para login reutilizável
Cypress.Commands.add(
  "login",
  (username = "tomsmith", password = "SuperSecretPassword!") => {
    cy.visit("https://the-internet.herokuapp.com/login");
    cy.get("#username").type(username);
    cy.get("#password").type(password);
    cy.get('button[type="submit"]').click();
  }
);

// Comando para logout
Cypress.Commands.add("logout", () => {
  cy.get('a[href="/logout"]').click();
});

// Comando para verificar se elemento está visível na viewport
Cypress.Commands.add("isInViewport", { prevSubject: true }, (subject) => {
  cy.wrap(subject).should("be.visible");
  cy.window().then((window) => {
    const rect = subject[0].getBoundingClientRect();
    expect(rect.top).to.be.at.least(0);
    expect(rect.left).to.be.at.least(0);
    expect(rect.bottom).to.be.at.most(window.innerHeight);
    expect(rect.right).to.be.at.most(window.innerWidth);
  });
});

// Comando para aguardar elemento aparecer com timeout customizado
Cypress.Commands.add("waitForElement", (selector, timeout = 10000) => {
  cy.get(selector, { timeout }).should("exist").and("be.visible");
});

// Comando para simular digitação humana (mais lenta)
Cypress.Commands.add(
  "typeHuman",
  { prevSubject: "element" },
  (subject, text, options = {}) => {
    const delay = options.delay || 100;
    cy.wrap(subject).click();

    for (let i = 0; i < text.length; i++) {
      cy.wrap(subject).type(text[i], { delay });
    }
  }
);

// Comando para verificar acessibilidade básica
Cypress.Commands.add("checkA11y", (element = null) => {
  const target = element || "body";

  cy.get(target).within(() => {
    // Verifica se existem textos alternativos em imagens
    cy.get("img").each(($img) => {
      cy.wrap($img).should("have.attr", "alt");
    });

    // Verifica se links têm texto ou aria-label
    cy.get("a").each(($link) => {
      const hasText = $link.text().trim().length > 0;
      const hasAriaLabel = $link.attr("aria-label");
      const hasTitle = $link.attr("title");

      expect(hasText || hasAriaLabel || hasTitle).to.be.true;
    });

    // Verifica se inputs têm labels
    cy.get("input").each(($input) => {
      const id = $input.attr("id");
      const hasLabel = id && Cypress.$(`label[for="${id}"]`).length > 0;
      const hasAriaLabel = $input.attr("aria-label");
      const hasPlaceholder = $input.attr("placeholder");

      expect(hasLabel || hasAriaLabel || hasPlaceholder).to.be.true;
    });
  });
});

// Comando para teste de responsividade
Cypress.Commands.add(
  "testResponsive",
  (element, breakpoints = [375, 768, 1024, 1280]) => {
    breakpoints.forEach((width) => {
      cy.viewport(width, 800);
      cy.get(element).should("be.visible");
    });
  }
);

// Comando para intercepatar e mockar APIs
Cypress.Commands.add("mockApi", (method, url, response, alias) => {
  cy.intercept(method, url, response).as(alias);
});

// Comando para aguardar requisição específica
Cypress.Commands.add("waitForApi", (alias, timeout = 10000) => {
  cy.wait(`@${alias}`, { timeout });
});

// Comando para limpar dados de teste
Cypress.Commands.add("clearTestData", () => {
  cy.clearCookies();
  cy.clearLocalStorage();
  cy.clearSessionStorage();
});

// Comando para capturar screenshot com nome personalizado
Cypress.Commands.add("screenshotWithName", (name) => {
  const timestamp = new Date().toISOString().replace(/[:.]/g, "-");
  cy.screenshot(`${name}-${timestamp}`);
});

// Comando para navegação por teclado (Tab)
Cypress.Commands.add("tab", { prevSubject: "optional" }, (subject) => {
  return cy.wrap(subject).trigger("keydown", { keyCode: 9 });
});
