// ***********************************************
// Arquivo de suporte principal do Cypress
// ***********************************************

// Importa comandos customizados
import "./commands";

// Configurações globais para todos os testes
beforeEach(() => {
  // Configura timeout padrão para comandos
  Cypress.config("defaultCommandTimeout", 10000);
});

// Captura screenshots em caso de falha
Cypress.on("fail", (error, runnable) => {
  cy.screenshot(`failed-${runnable.title}`);
  throw error;
});

// Suprime erros de aplicação que não afetam os testes
Cypress.on("uncaught:exception", (err, runnable) => {
  // Ignora erros específicos que podem ocorrer em sites de demonstração
  if (err.message.includes("Script error")) {
    return false;
  }
  if (err.message.includes("ResizeObserver loop limit exceeded")) {
    return false;
  }
  return true;
});
