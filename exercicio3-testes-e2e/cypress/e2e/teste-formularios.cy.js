describe("Teste E2E - Formulários e Interações", () => {
  it("Deve testar preenchimento de formulário", () => {
    // Usa site de demonstração com formulários
    cy.visit("https://the-internet.herokuapp.com/inputs");

    cy.contains("Inputs").should("be.visible");

    // Testa input numérico
    cy.get('input[type="number"]')
      .should("be.visible")
      .type("12345")
      .should("have.value", "12345");

    // Testa incremento/decremento
    cy.get('input[type="number"]').clear().type("10");
    cy.get('input[type="number"]').type("{uparrow}").should("have.value", "11");
    cy.get('input[type="number"]')
      .type("{downarrow}")
      .should("have.value", "10");
  });

  it("Deve testar dropdown e seleções", () => {
    cy.visit("https://the-internet.herokuapp.com/dropdown");

    cy.contains("Dropdown List").should("be.visible");

    // Verifica estado inicial
    cy.get("#dropdown").should("contain", "Please select an option");

    // Seleciona opção 1
    cy.get("#dropdown").select("Option 1");
    cy.get("#dropdown").should("have.value", "1");

    // Seleciona opção 2
    cy.get("#dropdown").select("Option 2");
    cy.get("#dropdown").should("have.value", "2");
  });

  it("Deve testar checkboxes", () => {
    cy.visit("https://the-internet.herokuapp.com/checkboxes");

    cy.contains("Checkboxes").should("be.visible");

    // Verifica estado inicial dos checkboxes
    cy.get('input[type="checkbox"]').first().should("not.be.checked");
    cy.get('input[type="checkbox"]').last().should("be.checked");

    // Marca primeiro checkbox
    cy.get('input[type="checkbox"]').first().check().should("be.checked");

    // Desmarca segundo checkbox
    cy.get('input[type="checkbox"]').last().uncheck().should("not.be.checked");
  });

  it("Deve testar upload de arquivo", () => {
    cy.visit("https://the-internet.herokuapp.com/upload");

    cy.contains("File Uploader").should("be.visible");

    // Seleciona arquivo do diretório fixtures
    cy.get("#file-upload").selectFile("cypress/fixtures/arquivo-teste.txt");

    // Verifica se arquivo foi selecionado
    cy.get("#file-upload").should(($input) => {
      expect($input[0].files[0].name).to.equal(fileName);
    });

    // Clica em upload
    cy.get("#file-submit").click();

    // Verifica se upload foi bem-sucedido
    cy.contains("File Uploaded!").should("be.visible");
    cy.contains(fileName).should("be.visible");
  });

  it("Deve testar arrastar e soltar (drag and drop)", () => {
    cy.visit("https://the-internet.herokuapp.com/drag_and_drop");

    cy.contains("Drag and Drop").should("be.visible");

    // Verifica estado inicial
    cy.get("#column-a").should("contain", "A");
    cy.get("#column-b").should("contain", "B");

    // Realiza drag and drop (método alternativo para sites que não suportam dataTransfer)
    cy.get("#column-a").trigger("mousedown", { which: 1 });
    cy.get("#column-b").trigger("mousemove").trigger("mouseup");

    // Verifica se elementos trocaram de posição
    cy.get("#column-a").should("contain", "B");
    cy.get("#column-b").should("contain", "A");
  });

  it("Deve testar alertas JavaScript", () => {
    cy.visit("https://the-internet.herokuapp.com/javascript_alerts");

    cy.contains("JavaScript Alerts").should("be.visible");

    // Testa alert simples
    cy.window().then((win) => {
      cy.stub(win, "alert").as("windowAlert");
    });

    cy.get("button").contains("Click for JS Alert").click();
    cy.get("@windowAlert").should("have.been.calledWith", "I am a JS Alert");

    // Testa confirm
    cy.window().then((win) => {
      cy.stub(win, "confirm").returns(true).as("windowConfirm");
    });

    cy.get("button").contains("Click for JS Confirm").click();
    cy.get("@windowConfirm").should(
      "have.been.calledWith",
      "I am a JS Confirm"
    );

    // Verifica resultado
    cy.get("#result").should("contain", "You clicked: Ok");
  });

  it("Deve testar scroll e elementos fora da viewport", () => {
    cy.visit("https://the-internet.herokuapp.com/infinite_scroll");

    cy.contains("Infinite Scroll").should("be.visible");

    // Verifica elementos iniciais
    cy.get(".jscroll-added").should("have.length.greaterThan", 0);

    // Faz scroll para baixo para carregar mais conteúdo
    cy.scrollTo("bottom");

    // Aguarda carregamento de novo conteúdo
    cy.wait(2000);

    // Verifica se mais elementos foram carregados
    cy.get(".jscroll-added").should("have.length.greaterThan", 2);
  });
});
