const helenaInput = document.querySelector("#input-helena");
const marcusInput = document.querySelector("#input-marcus");
const previewOutput = document.querySelector("#preview-output");
const statusEl = document.querySelector("#server-status");
const erroHelena   = document.querySelector("#erro-helena");
const erroMarcus   = document.querySelector("#erro-marcus");

function sanitizeInput(input, avisoEl) {
  input.addEventListener("input", () => {
    const antes = input.value;
    input.value = input.value.toLowerCase().replace(/[^a-z]/g, "");

    if (input.value !== antes) {
      // caractere invalido digitado: mostra aviso temporario
      avisoEl.textContent = "Apenas letras de 'a' a 'z' são permitidas.";
      setTimeout(() => { avisoEl.textContent = ""; }, 3500);
    } else if (input.value !== "") {
      // usuario esta digitando normalmente: limpa erro de campo vazio
      mostrarErro(avisoEl, input, "");
    }
  });
}

sanitizeInput(helenaInput, erroHelena);
sanitizeInput(marcusInput, erroMarcus);

/*helenaInput.addEventListener("input", () => mostrarErro(erroHelena, helenaInput, ""));
marcusInput.addEventListener("input", () => mostrarErro(erroMarcus, marcusInput, ""));*/


function mostrarErro(elementoErro, input, mensagem) {
  elementoErro.textContent = mensagem;
  if (mensagem) {
    input.classList.add("campo-invalido");
  } else {
    input.classList.remove("campo-invalido");
  }
}
 
function limparErros() {
  mostrarErro(erroHelena, helenaInput, "");
  mostrarErro(erroMarcus, marcusInput, "");
}

function validarCampos() {
  let valido = true;
 
  if (helenaInput.value.trim() === "") {
    mostrarErro(erroHelena, helenaInput, "A sequência de Helena não pode estar vazia.");
    valido = false;
  }
 
  if (marcusInput.value.trim() === "") {
    mostrarErro(erroMarcus, marcusInput, "A sequência de Marcus não pode estar vazia.");
    valido = false;
  }
 
  return valido;
}


// API
document.querySelector("#btn-sync").addEventListener("click", async () => {
  limparErros();
 
  if (!validarCampos()) {
    return; // para aqui se tiver campo vazio
  }
 
  const helena = helenaInput.value.trim();
  const marcus  = marcusInput.value.trim();
  const metodo  = document.querySelector('input[name="metodo"]:checked')?.value || "dp";
 
  previewOutput.textContent = "Enviando...";
 
  try {
    const resposta = await fetch("/api/processar", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ helena, marcus, metodo }),
    });
 
    const dados = await resposta.json();
 
    if (!resposta.ok) {
      // Erro de validacao vindo do Python (400)
      previewOutput.textContent = `Erro: ${dados.erro}`;
      return;
    }
 
    // Sucesso — exibe o resultado quando o backend estiver completo
    previewOutput.textContent = dados.resultado ?? JSON.stringify(dados, null, 2);
 
  } catch (erro) {
    previewOutput.textContent = "Nao foi possivel conectar ao servidor.";
  }
});


// health

fetch("/api/health")
  .then((response) => response.json())
  .then(() => {
    statusEl.textContent = "Servidor Flask ativo";
  })
  .catch(() => {
    statusEl.textContent = "Servidor offline";
  });