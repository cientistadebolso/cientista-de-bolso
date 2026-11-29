import base64
import streamlit as st
import streamlit.components.v1 as components
import json
import os
import re
import urllib.error
import urllib.request
import uuid
from datetime import date, datetime

# =========================================================
# CIENTISTA DE BOLSO — versão ampliada
# Banco compartilhado opcional: Supabase
# IA opcional para perguntas livres e apoio: Google Gemini API
# =========================================================

st.set_page_config(page_title="Cientista de Bolso", page_icon="🔬", layout="centered")

CONFIG_RECORD_ID = "__config_professor__"

st.markdown("""
<style>
.stApp {
    background-color: #FFFFFF;
}

h1 {
    color: #000000 !important;
    font-size: 38px !important;
    font-weight: 800 !important;
    line-height: 1.3 !important;
}
h2 {
    color: #000000 !important;
    font-size: 30px !important;
    font-weight: 700 !important;
    line-height: 1.3 !important;
}
h3 {
    color: #111111 !important;
    font-size: 25px !important;
    font-weight: 700 !important;
}

p, label, li, .stMarkdown {
    color: #000000 !important;
    font-size: 22px !important;
    line-height: 1.6 !important;
    font-weight: 500 !important;
}

.stButton>button {
    min-height: 58px !important;
    border-radius: 14px !important;
    font-size: 20px !important;
    font-weight: 700 !important;
    border: 2px solid #000000 !important;
    background-color: #F0F4F8 !important;
    color: #000000 !important;
    padding: 12px 18px !important;
    text-align: left !important;
}
.stButton>button:hover {
    background-color: #D9E2EC !important;
    border-color: #000000 !important;
}

.stTextInput input, .stTextArea textarea {
    font-size: 22px !important;
    color: #000000 !important;
    background-color: #FFFFFF !important;
    border: 2px solid #000000 !important;
    border-radius: 12px !important;
    padding: 12px !important;
}

.stRadio label {
    font-size: 22px !important;
    color: #000000 !important;
    padding: 8px 0 !important;
}
.stRadio div[role="radiogroup"] > label {
    background-color: #F8F9FA;
    border: 2px solid #111111;
    border-radius: 12px;
    padding: 14px 16px !important;
    margin-bottom: 10px !important;
}

div[data-testid="stFileUploader"] {
    border: 2px dashed #000000 !important;
    border-radius: 12px !important;
    padding: 10px !important;
}

.hero-card {
    background: linear-gradient(135deg, #F1F8F5 0%, #EBF4FF 100%);
    border: 2px solid #111111;
    border-radius: 18px;
    padding: 24px;
    margin-bottom: 20px;
}
.destaque-box {
    background-color: #F8FAFC;
    border: 2px solid #111111;
    border-left: 6px solid #1B4332;
    border-radius: 14px;
    padding: 16px 18px;
    margin-bottom: 14px;
}
.ficha-atividade {
    background-color: #FFFFFF;
    border: 2px solid #111111;
    border-radius: 16px;
    padding: 22px;
    margin-top: 12px;
    margin-bottom: 16px;
}
.emblema-cientista {
    background-color: #EEF7F2;
    border: 2px solid #285747;
    border-radius: 14px;
    padding: 14px 18px;
    margin-bottom: 16px;
}
.ficha-cabecalho {
    border-bottom: 2px solid #E0E0E0;
    padding-bottom: 14px;
    margin-bottom: 18px;
}
.ficha-bloco {
    margin-bottom: 16px;
    padding: 12px 14px;
    background-color: #F8FAFC;
    border-left: 5px solid #285747;
    border-radius: 8px;
    break-inside: avoid;
}
.ficha-rotulo {
    font-weight: 800;
    font-size: 19px;
    color: #111111;
    margin-bottom: 4px;
}
.ficha-valor {
    font-size: 20px;
    color: #000000;
}
</style>
""", unsafe_allow_html=True)

# ---------- Tutorial visual em etapas (lento e detalhado) ----------
def construir_player_tutorial(cenas, legenda_geral=""):
    cenas_json = json.dumps(cenas, ensure_ascii=False)
    legenda_safe = json.dumps(legenda_geral, ensure_ascii=False)
    return f"""
<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8" />
<style>
  * {{ box-sizing: border-box; font-family: Arial, sans-serif; }}
  body {{ margin: 0; padding: 6px; background: #FFFFFF; color: #111111; }}
  .player-box {{
    border: 2px solid #111111;
    border-radius: 16px;
    padding: 14px;
    background: #FFFFFF;
  }}
  .topo-cena {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
    margin-bottom: 8px;
    flex-wrap: wrap;
  }}
  .badge-cena {{
    background: #1B4332;
    color: #FFFFFF;
    font-weight: 700;
    font-size: 16px;
    padding: 6px 12px;
    border-radius: 999px;
  }}
  .legenda-topo {{
    font-size: 15px;
    color: #333333;
    font-weight: 600;
  }}
  .tela-animacao {{
    border: 2px solid #111111;
    border-radius: 12px;
    overflow: hidden;
    background: #F8FAFC;
  }}
  .barra-tempo-fundo {{
    height: 10px;
    background: #E2E8F0;
    border-radius: 999px;
    overflow: hidden;
    margin-top: 10px;
  }}
  .barra-tempo-progresso {{
    height: 100%;
    width: 0%;
    background: #2E7D32;
    transition: width 0.2s linear;
  }}
  .narracao-caixa {{
    margin-top: 12px;
    padding: 12px 14px;
    background: #F1F8F5;
    border-left: 5px solid #285747;
    border-radius: 8px;
    font-size: 18px;
    line-height: 1.45;
    color: #111111;
  }}
  .controles {{
    display: flex;
    gap: 8px;
    margin-top: 12px;
    flex-wrap: wrap;
  }}
  button.ctrl-btn {{
    flex: 1 1 120px;
    min-height: 44px;
    border: 2px solid #111111;
    border-radius: 10px;
    background: #F0F4F8;
    color: #000000;
    font-weight: 700;
    font-size: 15px;
    cursor: pointer;
    padding: 8px 10px;
  }}
  button.ctrl-btn:hover {{
    background: #D9E2EC;
  }}
  button.ctrl-btn.ativo {{
    background: #1B4332;
    color: #FFFFFF;
  }}
</style>
</head>
<body>
<div class="player-box">
  <div class="topo-cena">
    <span class="badge-cena" id="badgeCena">Cena 1</span>
    <span class="legenda-topo" id="legendaGeral"></span>
  </div>
  <div class="tela-animacao" id="telaAnimacao"></div>
  <div class="barra-tempo-fundo">
    <div class="barra-tempo-progresso" id="barraProgresso"></div>
  </div>
  <div class="narracao-caixa" id="narracaoCaixa"></div>
  <div class="controles">
    <button class="ctrl-btn" id="btnAnterior" onclick="cenaAnterior()">⏮ Passo anterior</button>
    <button class="ctrl-btn ativo" id="btnPlayPause" onclick="alternarPausa()">⏸ Pausar</button>
    <button class="ctrl-btn" id="btnProximo" onclick="proximaCena()">Próximo passo ⏭</button>
    <button class="ctrl-btn" id="btnReiniciar" onclick="reiniciarTutorial()">🔄 Recomeçar</button>
  </div>
</div>

<script>
const cenas = {cenas_json};
document.getElementById("legendaGeral").innerText = {legenda_safe};

let indiceAtual = 0;
let pausado = false;
const duracaoCenaMs = 14000;
let tempoDecorrido = 0;
let ultimoTick = Date.now();

function renderizarCena() {{
  const cena = cenas[indiceAtual];
  document.getElementById("badgeCena").innerText =
    `Passo ${{indiceAtual + 1}} de ${{cenas.length}}: ${{cena.titulo}}`;
  document.getElementById("telaAnimacao").innerHTML = cena.svg;
  document.getElementById("narracaoCaixa").innerHTML =
    `<strong>O que acontece agora:</strong> ${{cena.fala}}`;
}}

function atualizarBotaoPausa() {{
  const btn = document.getElementById("btnPlayPause");
  if (pausado) {{
    btn.innerText = "▶ Continuar";
    btn.classList.remove("ativo");
  }} else {{
    btn.innerText = "⏸ Pausar";
    btn.classList.add("ativo");
  }}
}}

function alternarPausa() {{
  pausado = !pausado;
  ultimoTick = Date.now();
  atualizarBotaoPausa();
}}

function proximaCena() {{
  indiceAtual = (indiceAtual + 1) % cenas.length;
  tempoDecorrido = 0;
  ultimoTick = Date.now();
  renderizarCena();
  document.getElementById("barraProgresso").style.width = "0%";
}}

function cenaAnterior() {{
  indiceAtual = (indiceAtual - 1 + cenas.length) % cenas.length;
  tempoDecorrido = 0;
  ultimoTick = Date.now();
  renderizarCena();
  document.getElementById("barraProgresso").style.width = "0%";
}}

function reiniciarTutorial() {{
  indiceAtual = 0;
  tempoDecorrido = 0;
  pausado = false;
  ultimoTick = Date.now();
  atualizarBotaoPausa();
  renderizarCena();
  document.getElementById("barraProgresso").style.width = "0%";
}}

setInterval(() => {{
  const agora = Date.now();
  if (!pausado) {{
    tempoDecorrido += (agora - ultimoTick);
    if (tempoDecorrido >= duracaoCenaMs) {{
      indiceAtual = (indiceAtual + 1) % cenas.length;
      tempoDecorrido = 0;
      renderizarCena();
    }}
  }}
  ultimoTick = agora;
  const pct = Math.min(100, (tempoDecorrido / duracaoCenaMs) * 100);
  document.getElementById("barraProgresso").style.width = pct + "%";
}}, 120);

renderizarCena();
</script>
</body>
</html>
"""

CENAS_PAO = [
    {
        "titulo": "Água morna e açúcar",
        "fala": "Primeiro, colocamos água morna no copo transparente e uma pitada de açúcar. A água morna ajuda o fermento a acordar sem queimar.",
        "svg": """
        <svg viewBox="0 0 600 240" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-height:240px;display:block;">
          <rect x="0" y="0" width="600" height="185" fill="#FFF8E1"/>
          <rect x="0" y="185" width="600" height="55" fill="#D7CCC8"/>
          <rect x="235" y="65" width="130" height="120" rx="14" fill="#E1F5FE" fill-opacity="0.7" stroke="#0277BD" stroke-width="4"/>
          <rect x="240" y="128" width="120" height="53" rx="8" fill="#B3E5FC"/>
          <g>
            <line x1="275" y1="35" x2="310" y2="150" stroke="#78909C" stroke-width="6" stroke-linecap="round"/>
            <ellipse cx="314" cy="156" rx="12" ry="7" fill="#B0BEC5" stroke="#455A64" stroke-width="2"/>
            <animateTransform attributeName="transform" type="rotate"
              values="-14 300 120; 14 300 120; -14 300 120" dur="6s" repeatCount="indefinite"/>
          </g>
        </svg>
        """
    },
    {
        "titulo": "Entra o fermento",
        "fala": "Agora entra o fermento biológico. Ele é feito de seres vivos minúsculos, chamados leveduras, que vão usar o açúcar como alimento.",
        "svg": """
        <svg viewBox="0 0 600 240" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-height:240px;display:block;">
          <rect x="0" y="0" width="600" height="185" fill="#FFF8E1"/>
          <rect x="0" y="185" width="600" height="55" fill="#D7CCC8"/>
          <rect x="235" y="65" width="130" height="120" rx="14" fill="#E1F5FE" fill-opacity="0.7" stroke="#0277BD" stroke-width="4"/>
          <rect x="240" y="128" width="120" height="53" rx="8" fill="#FFE0B2"/>
          <circle cx="285" cy="30" r="5" fill="#8D6E63">
            <animate attributeName="cy" values="25;145" dur="5s" repeatCount="indefinite"/>
          </circle>
          <circle cx="305" cy="20" r="5" fill="#8D6E63">
            <animate attributeName="cy" values="15;152" dur="6s" repeatCount="indefinite"/>
          </circle>
          <circle cx="322" cy="40" r="5" fill="#8D6E63">
            <animate attributeName="cy" values="35;148" dur="5.5s" repeatCount="indefinite"/>
          </circle>
        </svg>
        """
    },
    {
        "titulo": "Bolhas subindo devagar",
        "fala": "Ao comer o açúcar, as leveduras liberam um gás chamado gás carbônico. Veja as bolhas subindo aos poucos dentro do líquido.",
        "svg": """
        <svg viewBox="0 0 600 240" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-height:240px;display:block;">
          <rect x="0" y="0" width="600" height="185" fill="#FFF8E1"/>
          <rect x="0" y="185" width="600" height="55" fill="#D7CCC8"/>
          <rect x="235" y="65" width="130" height="120" rx="14" fill="#E1F5FE" fill-opacity="0.75" stroke="#0277BD" stroke-width="4"/>
          <rect x="240" y="116" width="120" height="65" rx="8" fill="#FFCC80"/>
          <circle cx="272" cy="165" r="6" fill="#FFFFFF">
            <animate attributeName="cy" values="172;118" dur="5s" repeatCount="indefinite"/>
            <animate attributeName="opacity" values="1;0.2" dur="5s" repeatCount="indefinite"/>
          </circle>
          <circle cx="302" cy="170" r="8" fill="#FFFFFF">
            <animate attributeName="cy" values="175;118" dur="6.5s" repeatCount="indefinite"/>
            <animate attributeName="opacity" values="1;0.2" dur="6.5s" repeatCount="indefinite"/>
          </circle>
          <circle cx="330" cy="160" r="5" fill="#FFFFFF">
            <animate attributeName="cy" values="168;118" dur="5.8s" repeatCount="indefinite"/>
            <animate attributeName="opacity" values="1;0.2" dur="5.8s" repeatCount="indefinite"/>
          </circle>
        </svg>
        """
    },
    {
        "titulo": "Espuma e volume maior",
        "fala": "Com o passar dos minutos, muitas bolhas se juntam e formam espuma em cima, fazendo o volume subir. Na massa do pão, esse gás faz a massa crescer.",
        "svg": """
        <svg viewBox="0 0 600 240" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-height:240px;display:block;">
          <rect x="0" y="0" width="600" height="185" fill="#FFF8E1"/>
          <rect x="0" y="185" width="600" height="55" fill="#D7CCC8"/>
          <rect x="235" y="65" width="130" height="120" rx="14" fill="#E1F5FE" fill-opacity="0.75" stroke="#0277BD" stroke-width="4"/>
          <rect x="240" y="96" width="120" height="85" rx="8" fill="#FFCC80"/>
          <ellipse cx="300" cy="94" rx="56" ry="13" fill="#FFFDE7" stroke="#FFB74D" stroke-width="2">
            <animate attributeName="ry" values="10;15;10" dur="6s" repeatCount="indefinite"/>
          </ellipse>
        </svg>
        """
    }
]

CENAS_POCA = [
    {
        "titulo": "Mesma água no sol e na sombra",
        "fala": "Colocamos a mesma quantidade de água em dois pratos: um fica no sol e o outro fica na sombra.",
        "svg": """
        <svg viewBox="0 0 600 240" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-height:240px;display:block;">
          <rect x="0" y="0" width="600" height="180" fill="#E0F7FA"/>
          <rect x="0" y="180" width="600" height="60" fill="#A5D6A7"/>
          <circle cx="495" cy="55" r="26" fill="#FFEE58" stroke="#FBC02D" stroke-width="3"/>
          <ellipse cx="195" cy="195" rx="90" ry="16" fill="#FFFFFF" stroke="#546E7A" stroke-width="3"/>
          <ellipse cx="195" cy="193" rx="64" ry="9" fill="#4FC3F7"/>
          <ellipse cx="415" cy="195" rx="90" ry="16" fill="#FFFFFF" stroke="#546E7A" stroke-width="3"/>
          <ellipse cx="415" cy="193" rx="64" ry="9" fill="#4FC3F7"/>
        </svg>
        """
    },
    {
        "titulo": "O calor aquece a água no sol",
        "fala": "No sol, a água recebe mais calor. Parte da água líquida começa a virar vapor invisível e sobe para o ar.",
        "svg": """
        <svg viewBox="0 0 600 240" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-height:240px;display:block;">
          <rect x="0" y="0" width="600" height="180" fill="#E0F7FA"/>
          <rect x="0" y="180" width="600" height="60" fill="#A5D6A7"/>
          <circle cx="495" cy="55" r="28" fill="#FFD54F" stroke="#F57F17" stroke-width="3"/>
          <ellipse cx="195" cy="195" rx="90" ry="16" fill="#FFFFFF" stroke="#546E7A" stroke-width="3"/>
          <ellipse cx="195" cy="193" rx="52" ry="8" fill="#4FC3F7"/>
          <path d="M175,178 Q165,152 178,128" fill="none" stroke="#0288D1" stroke-width="3" stroke-linecap="round">
            <animate attributeName="opacity" values="0.2;0.9;0.2" dur="5s" repeatCount="indefinite"/>
          </path>
          <path d="M210,178 Q220,152 207,128" fill="none" stroke="#0288D1" stroke-width="3" stroke-linecap="round">
            <animate attributeName="opacity" values="0.9;0.2;0.9" dur="5s" repeatCount="indefinite"/>
          </path>
          <ellipse cx="415" cy="195" rx="90" ry="16" fill="#FFFFFF" stroke="#546E7A" stroke-width="3"/>
          <ellipse cx="415" cy="193" rx="62" ry="9" fill="#4FC3F7"/>
        </svg>
        """
    },
    {
        "titulo": "Comparando depois de um tempo",
        "fala": "Depois de um tempo, o prato no sol tem bem menos água. A água não sumiu de verdade: virou vapor no ar (evaporação).",
        "svg": """
        <svg viewBox="0 0 600 240" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-height:240px;display:block;">
          <rect x="0" y="0" width="600" height="180" fill="#E0F7FA"/>
          <rect x="0" y="180" width="600" height="60" fill="#A5D6A7"/>
          <circle cx="495" cy="55" r="28" fill="#FFD54F" stroke="#F57F17" stroke-width="3"/>
          <ellipse cx="195" cy="195" rx="90" ry="16" fill="#FFFFFF" stroke="#546E7A" stroke-width="3"/>
          <ellipse cx="195" cy="193" rx="26" ry="5" fill="#4FC3F7"/>
          <ellipse cx="415" cy="195" rx="90" ry="16" fill="#FFFFFF" stroke="#546E7A" stroke-width="3"/>
          <ellipse cx="415" cy="193" rx="58" ry="8" fill="#4FC3F7"/>
        </svg>
        """
    }
]

CENAS_CORACAO = [
    {
        "titulo": "Em repouso (descansando)",
        "fala": "Quando estamos sentados e descansando, os músculos precisam de menos energia. O coração bate em um ritmo mais calmo.",
        "svg": """
        <svg viewBox="0 0 600 240" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-height:240px;display:block;">
          <rect x="0" y="0" width="600" height="180" fill="#FCE4EC"/>
          <rect x="0" y="180" width="600" height="60" fill="#C8E6C9"/>
          <g transform="translate(300, 118)">
            <path d="M0,42 C-58,4 -64,-46 -28,-55 C-10,-58 -2,-46 0,-37 C2,-46 10,-58 28,-55 C64,-46 58,4 0,42 Z"
                  fill="#EF5350" stroke="#8E0000" stroke-width="3">
              <animateTransform attributeName="transform" type="scale"
                values="1; 1.07; 1" dur="3.2s" repeatCount="indefinite"/>
            </path>
          </g>
        </svg>
        """
    },
    {
        "titulo": "Movimentando o corpo",
        "fala": "Quando marchamos ou corremos, os músculos trabalham mais e pedem mais oxigênio. O coração acelera para mandar sangue mais rápido.",
        "svg": """
        <svg viewBox="0 0 600 240" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-height:240px;display:block;">
          <rect x="0" y="0" width="600" height="180" fill="#FCE4EC"/>
          <rect x="0" y="180" width="600" height="60" fill="#C8E6C9"/>
          <g transform="translate(300, 118)">
            <path d="M0,42 C-58,4 -64,-46 -28,-55 C-10,-58 -2,-46 0,-37 C2,-46 10,-58 28,-55 C64,-46 58,4 0,42 Z"
                  fill="#E53935" stroke="#8E0000" stroke-width="3">
              <animateTransform attributeName="transform" type="scale"
                values="1; 1.16; 1; 1.14; 1" dur="1.8s" repeatCount="indefinite"/>
            </path>
          </g>
        </svg>
        """
    },
    {
        "titulo": "Voltando ao ritmo calmo",
        "fala": "Depois que paramos e descansamos, o corpo precisa de menos oxigênio extra e os batimentos vão ficando mais calmos de novo.",
        "svg": """
        <svg viewBox="0 0 600 240" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-height:240px;display:block;">
          <rect x="0" y="0" width="600" height="180" fill="#FCE4EC"/>
          <rect x="0" y="180" width="600" height="60" fill="#C8E6C9"/>
          <g transform="translate(300, 118)">
            <path d="M0,42 C-58,4 -64,-46 -28,-55 C-10,-58 -2,-46 0,-37 C2,-46 10,-58 28,-55 C64,-46 58,4 0,42 Z"
                  fill="#EF5350" stroke="#8E0000" stroke-width="3">
              <animateTransform attributeName="transform" type="scale"
                values="1; 1.08; 1" dur="2.8s" repeatCount="indefinite"/>
            </path>
          </g>
        </svg>
        """
    }
]

CENAS_SOL_SOMBRA = [
    {
        "titulo": "Luz baixa de lado",
        "fala": "Quando a luz fica mais baixa de lado, a sombra costuma ficar mais comprida.",
        "svg": """
        <svg viewBox="0 0 600 240" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-height:240px;display:block;">
          <rect x="0" y="0" width="600" height="180" fill="#DFF4FC"/>
          <rect x="0" y="180" width="600" height="60" fill="#8BC34A"/>
          <ellipse cx="355" cy="187" rx="115" ry="9" fill="#33691E" opacity="0.65"/>
          <rect x="278" y="128" width="44" height="54" rx="6" fill="#795548" stroke="#3E2723" stroke-width="3"/>
          <circle cx="300" cy="112" r="17" fill="#A1887F" stroke="#3E2723" stroke-width="3"/>
          <circle cx="115" cy="115" r="24" fill="#FFD54F" stroke="#F57F17" stroke-width="3"/>
        </svg>
        """
    },
    {
        "titulo": "Luz bem no alto",
        "fala": "Quando a luz sobe para o alto, a sombra fica mais curta e mais perto da base do objeto.",
        "svg": """
        <svg viewBox="0 0 600 240" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-height:240px;display:block;">
          <rect x="0" y="0" width="600" height="180" fill="#DFF4FC"/>
          <rect x="0" y="180" width="600" height="60" fill="#8BC34A"/>
          <ellipse cx="300" cy="187" rx="34" ry="8" fill="#33691E" opacity="0.65"/>
          <rect x="278" y="128" width="44" height="54" rx="6" fill="#795548" stroke="#3E2723" stroke-width="3"/>
          <circle cx="300" cy="112" r="17" fill="#A1887F" stroke="#3E2723" stroke-width="3"/>
          <circle cx="300" cy="42" r="24" fill="#FFD54F" stroke="#F57F17" stroke-width="3"/>
        </svg>
        """
    },
    {
        "titulo": "Mudando de lado",
        "fala": "Se a luz muda de lado, a sombra também muda de direção, porque o objeto bloqueia a luz.",
        "svg": """
        <svg viewBox="0 0 600 240" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-height:240px;display:block;">
          <rect x="0" y="0" width="600" height="180" fill="#DFF4FC"/>
          <rect x="0" y="180" width="600" height="60" fill="#8BC34A"/>
          <ellipse cx="245" cy="187" rx="110" ry="9" fill="#33691E" opacity="0.65"/>
          <rect x="278" y="128" width="44" height="54" rx="6" fill="#795548" stroke="#3E2723" stroke-width="3"/>
          <circle cx="300" cy="112" r="17" fill="#A1887F" stroke="#3E2723" stroke-width="3"/>
          <circle cx="485" cy="115" r="24" fill="#FFD54F" stroke="#F57F17" stroke-width="3"/>
        </svg>
        """
    }
]

def cenas_padrao_para_tema(passos=None):
    passos_lista = passos or []
    p1 = passos_lista[0] if len(passos_lista) > 0 else "Separamos os materiais com cuidado e atenção."
    p2 = passos_lista[1] if len(passos_lista) > 1 else "Fazemos o teste passo a passo observando o que muda."
    p3 = passos_lista[2] if len(passos_lista) > 2 else "Comparamos o antes e o depois para descobrir o porquê."
    return [
        {
            "titulo": "Preparar o teste",
            "fala": p1,
            "svg": """
            <svg viewBox="0 0 600 240" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-height:240px;display:block;">
              <rect x="0" y="0" width="600" height="180" fill="#E8F5E9"/>
              <rect x="0" y="180" width="600" height="60" fill="#C5E1A5"/>
              <rect x="180" y="110" width="65" height="70" rx="10" fill="#FFFFFF" stroke="#2E7D32" stroke-width="3"/>
              <rect x="268" y="110" width="65" height="70" rx="10" fill="#FFFFFF" stroke="#2E7D32" stroke-width="3"/>
              <rect x="356" y="110" width="65" height="70" rx="10" fill="#FFFFFF" stroke="#2E7D32" stroke-width="3"/>
            </svg>
            """
        },
        {
            "titulo": "Observar a mudança",
            "fala": p2,
            "svg": """
            <svg viewBox="0 0 600 240" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-height:240px;display:block;">
              <rect x="0" y="0" width="600" height="180" fill="#E8F5E9"/>
              <rect x="0" y="180" width="600" height="60" fill="#C5E1A5"/>
              <rect x="268" y="75" width="64" height="105" rx="14" fill="#FFFFFF" stroke="#2E7D32" stroke-width="3"/>
              <rect x="273" y="112" width="54" height="63" rx="8" fill="#4CAF50">
                <animate attributeName="y" values="145;105;145" dur="7s" repeatCount="indefinite"/>
                <animate attributeName="height" values="30;70;30" dur="7s" repeatCount="indefinite"/>
              </rect>
            </svg>
            """
        },
        {
            "titulo": "Guardar a descoberta",
            "fala": p3,
            "svg": """
            <svg viewBox="0 0 600 240" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-height:240px;display:block;">
              <rect x="0" y="0" width="600" height="180" fill="#E8F5E9"/>
              <rect x="0" y="180" width="600" height="60" fill="#C5E1A5"/>
              <circle cx="300" cy="115" r="42" fill="#FFF59D" stroke="#FBC02D" stroke-width="3">
                <animate attributeName="r" values="38;44;38" dur="5s" repeatCount="indefinite"/>
              </circle>
            </svg>
            """
        }
    ]

# ---------- Dados das investigações padrão ----------
investigacoes = {
    "pao": {
        "titulo": "Por que o pão cresce?", "emoji": "🍞",
        "imagem": "",
        "cenas_tutorial": CENAS_PAO,
        "legenda_imagem": "Tutorial visual em etapas: acompanhe devagar o que acontece na mistura",
        "hipoteses": ["O fermento produz um gás.", "A farinha aumenta de tamanho.", "O pão cresce sozinho."],
        "materiais": ["Um copo transparente.", "Água morna, nunca quente.", "Fermento biológico seco.", "Um pouco de açúcar.", "Uma colher."],
        "passos": ["Coloque um pouco de água morna no copo.", "Acrescente uma pequena quantidade de fermento.", "Coloque uma pitada de açúcar.", "Misture devagar.", "Observe o que acontece durante alguns minutos."],
        "sensoriais": ["BARULHO: pode haver um pequeno som de bolhas.", "ÁGUA: pode molhar a colher e as mãos.", "CHEIRO: o fermento pode ter um cheiro próprio.", "TEXTURA: a mistura pode ficar um pouco grudenta.", "VISUAL: podem aparecer bolhas e espuma."],
        "observacoes": [
            "Apareceram bolhas?",
            "A mistura mudou de tamanho?",
            "Apareceu espuma?",
            "O que você observou?"
        ],
        "opcoes_observacoes": [
            ["Sim, apareceram várias bolhas subindo no copo.", "Apareceram poucas bolhas bem pequenas.", "Não apareceram bolhas na mistura."],
            ["Sim, a mistura subiu e ficou maior no copo.", "A mistura mudou só um pouco de tamanho.", "Não, a mistura continuou do mesmo tamanho."],
            ["Sim, formou uma camada de espuma em cima.", "Formou só um pouquinho de espuma.", "Não apareceu espuma."],
            ["Observei que o fermento com água morna e açúcar formou bolhas e espuma.", "Observei que a mistura foi crescendo devagar no copo.", "Observei pouca mudança durante o tempo do teste."]
        ],
        "explicacao": "O fermento biológico tem seres vivos muito pequenos chamados leveduras. Eles usam o açúcar e produzem um gás chamado gás carbônico. Na massa do pão, esse gás fica preso em pequenos espaços e faz a massa aumentar de tamanho. No forno, o pão assa.",
        "curta": "O fermento tem seres vivos muito pequenos. Eles produzem um gás. Esse gás forma bolhas na massa e faz o pão crescer.",
        "cuidado": "Faça a experiência com um adulto. Não beba a mistura. Não use água quente. A experiência demonstra a ação do fermento, mas não substitui o preparo do pão.",
        "apoio": ["bolhas", "espuma", "fermento", "cresceu", "gás"]
    },
    "poca": {
        "titulo": "Para onde vai a água da poça?", "emoji": "💧",
        "imagem": "",
        "cenas_tutorial": CENAS_POCA,
        "legenda_imagem": "Tutorial visual em etapas: compare o prato no sol e o prato na sombra",
        "hipoteses": ["A água vira vapor e vai para o ar.", "A água entra no chão.", "A água desaparece completamente."],
        "materiais": ["Dois pratos iguais.", "Um pouco de água.", "Um local com sol.", "Um local com sombra."],
        "passos": ["Coloque a mesma quantidade de água nos dois pratos.", "Deixe um prato em um local com sol.", "Deixe o outro em um local com sombra.", "Observe os pratos depois de algum tempo.", "Compare a quantidade de água."],
        "sensoriais": ["BARULHO: não é esperada uma mudança de som.", "ÁGUA: pode molhar as mãos.", "CHEIRO: não é esperado cheiro diferente.", "TEXTURA: a água é líquida e pode molhar a pele.", "TEMPERATURA: o prato no sol pode ficar quente."],
        "observacoes": [
            "Qual prato perdeu mais água?",
            "A quantidade de água mudou?",
            "O sol fez diferença?",
            "O que você observou?"
        ],
        "opcoes_observacoes": [
            ["O prato que ficou no sol perdeu mais água.", "Os dois pratos perderam a mesma quantidade.", "Nenhum prato perdeu água."],
            ["Sim, diminuiu a quantidade de água no prato.", "Mudou bem pouco.", "Não mudou nada."],
            ["Sim, o calor do sol fez a água secar mais rápido.", "Fez pouca diferença.", "Não fez diferença."],
            ["Observei que a água do prato no sol evaporou mais rápido do que na sombra.", "Observei que a água foi diminuindo aos poucos com o calor.", "Observei que os dois pratos continuaram parecidos."]
        ],
        "explicacao": "O calor ajuda a água líquida a passar para o estado gasoso. Esse processo se chama evaporação. A água continua existindo, mas fica misturada ao ar como vapor de água. O sol pode acelerar a evaporação.",
        "curta": "O calor faz parte da água passar para o ar em forma de vapor. Esse processo se chama evaporação. A água não desapareceu.",
        "cuidado": "Faça a experiência com um adulto. Não deixe os pratos em locais de passagem. Não olhe diretamente para o sol. Não use água quente.",
        "apoio": ["água", "sol", "sombra", "evaporou", "vapor"]
    },
    "coracao": {
        "titulo": "Por que o coração acelera quando corremos?", "emoji": "❤️",
        "imagem": "",
        "cenas_tutorial": CENAS_CORACAO,
        "legenda_imagem": "Tutorial visual em etapas: veja como o ritmo muda do repouso para o movimento",
        "hipoteses": ["O coração bate mais rápido para levar sangue pelo corpo.", "O coração fica cansado e para de funcionar.", "O coração bate mais rápido porque fazemos barulho."],
        "materiais": ["Um relógio ou cronômetro.", "Um local seguro para ficar em pé.", "A ajuda de um adulto."],
        "passos": ["Sente-se e descanse por alguns minutos.", "Com ajuda de um adulto, perceba os batimentos no pulso.", "Conte os batimentos durante 30 segundos, se conseguir.", "Marche devagar no mesmo lugar por 30 segundos.", "Pare, descanse e perceba novamente os batimentos."],
        "sensoriais": ["BARULHO: não é esperado barulho especial.", "MOVIMENTO: você vai movimentar as pernas.", "SUOR: o corpo pode ficar um pouco suado.", "TEMPERATURA: o corpo pode ficar mais quente.", "TOQUE: pode ser necessário tocar o pulso."],
        "observacoes": [
            "O coração bateu mais rápido depois do movimento?",
            "Sua respiração mudou?",
            "O que aconteceu depois do descanso?",
            "O que você observou?"
        ],
        "opcoes_observacoes": [
            ["Sim, o coração bateu bem mais rápido depois de marchar.", "Bateu só um pouco mais rápido.", "Continuou no mesmo ritmo."],
            ["Sim, minha respiração ficou mais rápida e forte.", "Mudou só um pouquinho.", "Não percebi mudança na respiração."],
            ["Depois de descansar, o coração voltou a bater mais devagar.", "Demorou um pouco, mas foi acalmando.", "Continuou batendo rápido."],
            ["Observei que ao movimentar o corpo o coração e a respiração aceleraram.", "Observei que descansar ajuda o coração a voltar ao ritmo normal.", "Observei pouca mudança durante o exercício."]
        ],
        "explicacao": "Quando fazemos atividade física, os músculos precisam de mais oxigênio e nutrientes. O coração bombeia o sangue mais rapidamente para ajudar a levar essas substâncias pelo corpo. Depois do descanso, os batimentos costumam diminuir novamente.",
        "curta": "Quando corremos, os músculos precisam de mais oxigênio. O coração bate mais rápido para ajudar a levar sangue aos músculos.",
        "cuidado": "Esta atividade é opcional. Não é necessário correr. Faça apenas movimentos confortáveis, com supervisão de um adulto. Pare se sentir dor, tontura, falta de ar fora do habitual ou desconforto. Não force a contagem dos batimentos.",
        "apoio": ["coração", "rápido", "sangue", "respiração", "descanso"]
    }
}

def formatar_data_br(valor_data):
    if not valor_data:
        return ""
    if isinstance(valor_data, date):
        return valor_data.strftime("%d/%m/%Y")
    texto = str(valor_data).strip()
    match = re.match(r"^(\d{4})-(\d{2})-(\d{2})", texto)
    if match:
        ano, mes, dia = match.groups()
        return f"{dia}/{mes}/{ano}"
    return texto

def get_gemini_key():
    try:
        return st.secrets.get("GEMINI_API_KEY", os.getenv("GEMINI_API_KEY", "")).strip()
    except Exception:
        return os.getenv("GEMINI_API_KEY", "").strip()

def chamar_gemini_json(prompt, temperatura=0.4):
    api_key = get_gemini_key()
    if not api_key:
        return None, "Configure GEMINI_API_KEY nos Secrets do Streamlit para ativar a Inteligência Artificial."

    modelos_para_tentar = [
        "gemini-2.5-flash",
        "gemini-2.5-flash-lite",
        "gemini-3-flash-preview",
        "gemini-2.0-flash"
    ]

    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {
            "temperature": temperatura,
            "responseMimeType": "application/json"
        }
    }

    ultimo_erro = ""
    body = None

    for modelo in modelos_para_tentar:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{modelo}:generateContent?key={api_key}"
        try:
            req = urllib.request.Request(
                url,
                data=json.dumps(payload).encode("utf-8"),
                headers={"Content-Type": "application/json"},
                method="POST"
            )
            with urllib.request.urlopen(req, timeout=30) as resp:
                body = json.loads(resp.read().decode("utf-8"))
            break
        except urllib.error.HTTPError as err:
            detalhe = ""
            try:
                detalhe = err.read().decode("utf-8")
            except Exception:
                pass
            ultimo_erro = f"HTTP {err.code} ({modelo}): {detalhe}"
            if err.code == 404:
                continue
            return None, f"Erro ao consultar o Gemini: {ultimo_erro}"
        except Exception as exc:
            ultimo_erro = str(exc)
            break

    if not body:
        return None, f"Não foi possível conectar ao Gemini. Detalhe: {ultimo_erro}"

    try:
        texto_resposta = body["candidates"][0]["content"]["parts"][0]["text"].strip()
        if texto_resposta.startswith("```"):
            texto_resposta = texto_resposta.strip("`")
            if texto_resposta.startswith("json"):
                texto_resposta = texto_resposta[4:].strip()
        return json.loads(texto_resposta), None
    except Exception as exc:
        return None, f"Não foi possível interpretar a resposta da Inteligência Artificial: {exc}"

def limpar_svg_cena(svg_str):
    if not svg_str:
        return ""
    match = re.search(r"<svg\b.*?</svg>", svg_str, flags=re.DOTALL | re.IGNORECASE)
    if not match:
        return ""
    limpo = match.group(0)
    limpo = re.sub(r"<script\b.*?</script>", "", limpo, flags=re.DOTALL | re.IGNORECASE)
    limpo = re.sub(r"<text\b.*?</text>", "", limpo, flags=re.DOTALL | re.IGNORECASE)
    limpo = re.sub(r'\son[a-z]+\s*=\s*"[^"]*"', "", limpo, flags=re.IGNORECASE)
    limpo = re.sub(
        r"<svg\b",
        '<svg style="width:100%;max-height:240px;display:block;"',
        limpo,
        count=1,
        flags=re.IGNORECASE
    )
    return limpo

def obter_cenas_tutorial(dados_dict):
    titulo = (dados_dict.get("titulo") or "").strip()
    passos = dados_dict.get("passos") or []

    if dados_dict.get("cenas_tutorial"):
        return dados_dict["cenas_tutorial"]

    p_lower = titulo.lower()
    if any(palavra in p_lower for palavra in ["sombra", "sol", "luz", "lanterna", "dia", "tempo"]):
        return CENAS_SOL_SOMBRA

    cenas_ia = dados_dict.get("cenas_ia")
    if isinstance(cenas_ia, list) and len(cenas_ia) >= 2:
        validadas = []
        fallback_cenas = cenas_padrao_para_tema(passos)
        for idx, item in enumerate(cenas_ia[:4]):
            if not isinstance(item, dict):
                continue
            svg_ok = limpar_svg_cena(item.get("svg", ""))
            if not svg_ok:
                svg_ok = fallback_cenas[idx % len(fallback_cenas)]["svg"]
            validadas.append({
                "titulo": (item.get("titulo") or f"Etapa {idx + 1}").strip(),
                "fala": (item.get("fala") or fallback_cenas[idx % len(fallback_cenas)]["fala"]).strip(),
                "svg": svg_ok
            })
        if len(validadas) >= 2:
            return validadas

    return cenas_padrao_para_tema(passos)

def gerar_investigacao_ia(pergunta_usuario):
    prompt = f"""
Você é um professor de Ciências para crianças e educação inclusiva.
Crie uma investigação científica simples, segura e acessível para responder à seguinte pergunta de uma criança:
"{pergunta_usuario}"

Responda EXCLUSIVAMENTE em JSON válido, sem markdown e sem texto fora do JSON, seguindo exatamente esta estrutura:
{{
  "titulo": "Pergunta formatada de forma clara e curta",
  "emoji": "1 emoji adequado ao tema",
  "imagem": "",
  "legenda_imagem": "Tutorial visual em etapas: acompanhe devagar cada passo",
  "hipoteses": [
    "Hipótese 1 correta em linguagem simples para criança",
    "Hipótese 2 plausível mas incorreta em linguagem simples",
    "Hipótese 3 alternativa simples"
  ],
  "materiais": [
    "Material caseiro seguro 1",
    "Material caseiro seguro 2",
    "Material caseiro seguro 3"
  ],
  "passos": [
    "Passo 1 curto e claro",
    "Passo 2 curto e claro",
    "Passo 3 curto e claro",
    "Passo 4 curto e claro"
  ],
  "sensoriais": [
    "BARULHO: ...",
    "ÁGUA/TOQUE: ...",
    "CHEIRO: ...",
    "VISUAL: ..."
  ],
  "observacoes": [
    "Pergunta de observação 1?",
    "Pergunta de observação 2?",
    "Pergunta de observação 3?",
    "O que você observou?"
  ],
  "opcoes_observacoes": [
    ["Frase resposta concreta A para pergunta 1.", "Frase resposta concreta B para pergunta 1.", "Frase resposta concreta C para pergunta 1."],
    ["Frase resposta concreta A para pergunta 2.", "Frase resposta concreta B para pergunta 2.", "Frase resposta concreta C para pergunta 2."],
    ["Frase resposta concreta A para pergunta 3.", "Frase resposta concreta B para pergunta 3.", "Frase resposta concreta C para pergunta 3."],
    ["Frase resumo concreta A do que aconteceu.", "Frase resumo concreta B do que aconteceu.", "Frase resumo concreta C do que aconteceu."]
  ],
  "cenas_ia": [
    {{
      "titulo": "Passo 1: preparar",
      "fala": "Explicação simples do que acontece neste momento.",
      "svg": "<svg viewBox=\\"0 0 600 240\\" xmlns=\\"[http://www.w3.org/2000/svg](http://www.w3.org/2000/svg)\\">...</svg>"
    }},
    {{
      "titulo": "Passo 2: observar",
      "fala": "Explicação simples da transformação ou observação.",
      "svg": "<svg viewBox=\\"0 0 600 240\\" xmlns=\\"[http://www.w3.org/2000/svg](http://www.w3.org/2000/svg)\\">...</svg>"
    }},
    {{
      "titulo": "Passo 3: resultado",
      "fala": "Explicação simples do que dá para notar ao final.",
      "svg": "<svg viewBox=\\"0 0 600 240\\" xmlns=\\"[http://www.w3.org/2000/svg](http://www.w3.org/2000/svg)\\">...</svg>"
    }}
  ],
  "explicacao": "Explicação científica clara, correta e acessível em 3 a 4 frases curtas.",
  "curta": "Explicação bem curtinha em 2 a 3 frases muito simples para quem ainda não lê.",
  "cuidado": "Aviso de segurança claro recomendando supervisão de um adulto e sem uso de fogo, produtos tóxicos ou objetos cortantes.",
  "apoio": ["palavra1", "palavra2", "palavra3", "palavra4", "palavra5"]
}}

Regras importantes:
- Cada lista dentro de "opcoes_observacoes" deve ter exatamente 3 frases completas, curtas e concretas que ajudem uma criança com dificuldade de escrita a responder aquela pergunta correspondente.
- Em "cenas_ia", gere 3 cenas visuais distintas para o tema da pergunta, cada uma com formas geométricas coloridas (circle, rect, ellipse, polygon, path, line) e animações lentas (<animate> ou <animateTransform> com repeatCount="indefinite" e dur="4s" a "8s"). NÃO coloque <text> dentro do SVG.
"""
    dados_gerados, erro = chamar_gemini_json(prompt, temperatura=0.4)
    if erro:
        return None, erro

    campos_obrigatorios = [
        "titulo", "emoji", "hipoteses", "materiais", "passos",
        "sensoriais", "observacoes", "explicacao", "curta", "cuidado", "apoio"
    ]
    for campo in campos_obrigatorios:
        if campo not in dados_gerados or not dados_gerados[campo]:
            return None, "A Inteligência Artificial retornou um formato incompleto. Tente novamente."

    dados_gerados.setdefault("imagem", "")
    dados_gerados.setdefault("legenda_imagem", "Tutorial visual em etapas: acompanhe devagar cada passo")
    if "opcoes_observacoes" not in dados_gerados or len(dados_gerados["opcoes_observacoes"]) != len(dados_gerados["observacoes"]):
        dados_gerados["opcoes_observacoes"] = [
            ["Sim, aconteceu isso na experiência.", "Aconteceu só um pouco.", "Não aconteceu isso."]
            for _ in dados_gerados["observacoes"]
        ]
    return dados_gerados, None

def criar_investigacao_manual(titulo, emoji, hipoteses_lista, materiais_lista, passos_lista, observacoes_lista, explicacao, cuidado):
    titulo_limpo = titulo.strip()
    hips = [h.strip() for h in hipoteses_lista if h.strip()] or [
        "Acontece uma mudança por causa da interação entre os materiais.",
        "Nada muda durante a observação.",
        "O resultado depende apenas do tempo."
    ]
    mats = [m.strip() for m in materiais_lista if m.strip()] or ["Materiais simples de observação", "Apoio de um adulto"]
    p_list = [p.strip() for p in passos_lista if p.strip()] or [
        "Organize os materiais com cuidado.",
        "Faça a observação passo a passo.",
        "Anote o que você percebeu."
    ]
    obs_list = [o.strip() for o in observacoes_lista if o.strip()] or [
        "O que mudou durante a observação?",
        "O que você percebeu de mais interessante?"
    ]
    opcoes_obs = [
        ["Sim, percebi uma mudança clara durante o teste.", "Percebi uma mudança pequena.", "Não percebi mudança."]
        for _ in obs_list
    ]
    expl = explicacao.strip() or f"Nesta investigação sobre '{titulo_limpo}', observamos os fatos com atenção e comparamos nossas ideias iniciais com o que aconteceu na prática."
    curta = expl[:240]
    cuid = cuidado.strip() or "Faça a atividade com supervisão de um adulto e em local seguro."

    return {
        "titulo": titulo_limpo,
        "emoji": (emoji or "🔬").strip(),
        "imagem": "",
        "legenda_imagem": "Tutorial visual em etapas: acompanhe devagar cada passo",
        "hipoteses": hips,
        "materiais": mats,
        "passos": p_list,
        "sensoriais": [
            "VISUAL: observe bem as cores, formas ou movimentos.",
            "TOQUE/CUIDADO: manuseie tudo com atenção e segurança."
        ],
        "observacoes": obs_list,
        "opcoes_observacoes": opcoes_obs,
        "explicacao": expl,
        "curta": curta,
        "cuidado": cuid,
        "apoio": ["observar", "testar", "mudança", "resultado", "descoberta"]
    }

def melhorar_resposta_ia(pergunta, rascunho_aluno, titulo_investigacao):
    prompt = f"""
Você é um professor de Ciências apoiando uma criança na escrita do relatório de investigação "{titulo_investigacao}".
Pergunta: "{pergunta}"
O que o aluno escreveu: "{rascunho_aluno}"

Reescreva a ideia do aluno em 1 frase completa, simples, correta e fiel ao que ele observou, sem inventar fatos que contradigam o rascunho.
Responda EXCLUSIVAMENTE em JSON válido:
{{"frase_melhorada": "..."}}
"""
    res, erro = chamar_gemini_json(prompt, temperatura=0.3)
    if erro:
        return None, erro
    frase = (res or {}).get("frase_melhorada", "").strip()
    if not frase:
        return None, "Não foi possível gerar a sugestão agora."
    return frase, None

def exibir_desenho(dados_dict):
    legenda = (dados_dict.get("legenda_imagem") or "Tutorial visual em etapas: acompanhe devagar cada passo").strip()
    cenas = obter_cenas_tutorial(dados_dict)
    components.html(construir_player_tutorial(cenas, legenda), height=495)

def exibir_pagina_inicial():
    logo_svg = """
    <svg viewBox="0 0 120 120" width="96" height="96" xmlns="[http://www.w3.org/2000/svg](http://www.w3.org/2000/svg)" style="flex-shrink:0;">
      <rect x="6" y="6" width="108" height="108" rx="24" fill="#1B4332" stroke="#111111" stroke-width="4"/>
      <circle cx="60" cy="42" r="14" fill="#FFD54F"/>
      <path d="M46,86 L74,86 L65,58 L55,58 Z" fill="#80DEEA" stroke="#FFFFFF" stroke-width="3" stroke-linejoin="round"/>
      <circle cx="56" cy="76" r="3.5" fill="#FFFFFF"/>
      <circle cx="65" cy="72" r="2.5" fill="#FFFFFF"/>
    </svg>
    """
    st.markdown(
        f'<div class="hero-card">'
        f'<div style="display:flex;align-items:center;gap:18px;flex-wrap:wrap;">'
        f'{logo_svg}'
        f'<div>'
        f'<div style="font-size:15px;font-weight:800;text-transform:uppercase;letter-spacing:0.6px;color:#1B4332;">Plataforma livre e educativa de Ciências</div>'
        f'<h2 style="margin:4px 0 6px 0;">🔬 Cientista de Bolso</h2>'
        f'<p style="margin:0;font-size:20px;">Um espaço gratuito e aberto para crianças — como aluno ou quem quiser explorar — transformarem curiosidade em investigação científica.</p>'
        f'</div>'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True
    )

    st.markdown("### 🌟 O que você encontra aqui")
    st.markdown(
        '<div class="destaque-box">'
        '<strong>1. Investigação passo a passo:</strong> comece com uma ideia (hipótese), veja o tutorial visual em etapas, observe o que acontece e registre sua descoberta.<br>'
        '<strong>2. Apoio acessível:</strong> leitura em voz alta, opções de apoio para a escrita (quando liberadas pelo professor), registro por foto e gravação de áudio.<br>'
        '<strong>3. Espaço individual e painel do professor:</strong> cada aluno usa o seu PIN pessoal para abrir apenas suas atividades e retornos, enquanto o professor organiza turmas, perguntas e devolutivas.'
        '</div>',
        unsafe_allow_html=True
    )

    c_ini1, c_ini2 = st.columns(2)
    with c_ini1:
        if st.button("👧 Ir para a Área do aluno", key="btn_ir_aluno_home", use_container_width=True):
            st.session_state.destino_nav_pendente = "👧 Área do aluno"
            st.rerun()
    with c_ini2:
        if st.button("👩‍🏫 Ir para a Área do professor", key="btn_ir_prof_home", use_container_width=True):
            st.session_state.destino_nav_pendente = "👩‍🏫 Área do professor"
            st.rerun()

def registrar_ajuda(idx_pergunta, pergunta_texto, tipo_ajuda):
    """Guarda na sessão quais perguntas receberam apoio (frase pronta ou IA)."""
    uso = st.session_state.setdefault("ajudas_usadas", {})
    chave = str(idx_pergunta)
    item = uso.setdefault(chave, {"pergunta": pergunta_texto, "tipos": [], "vezes": 0})
    if tipo_ajuda not in item["tipos"]:
        item["tipos"].append(tipo_ajuda)
    item["vezes"] = int(item.get("vezes", 0)) + 1

def resumir_uso_ajuda(registro):
    """Retorna (pediu_ajuda: bool, resumo_texto: str) a partir do registro."""
    respostas = registro.get("respostas") or {}
    uso = respostas.get("ajudas_usadas") or {}
    if not isinstance(uso, dict) or not uso:
        return False, "Não utilizou ajuda (resposta autônoma)."
    partes = []
    for k in sorted(uso.keys(), key=lambda x: int(x) if str(x).isdigit() else 999):
        info = uso.get(k) or {}
        num = int(k) + 1 if str(k).isdigit() else k
        tipos = ", ".join(info.get("tipos") or ["apoio"])
        vezes = info.get("vezes", 1)
        partes.append(f"Pergunta {num}: {tipos} ({vezes}x)")
    return True, " • ".join(partes)

def obter_audio_bytes(registro):
    if registro.get("audio_base64"):
        try:
            return base64.b64decode(registro["audio_base64"]), registro.get("audio_mime") or "audio/wav"
        except Exception:
            pass
    if st.session_state.get("atividade_id") == registro.get("id") and st.session_state.get("audio_bytes"):
        return st.session_state.get("audio_bytes"), st.session_state.get("audio_mime") or "audio/wav"
    return None, None

def montar_html_resumo(registro):
    respostas = registro.get("respostas") or {}
    reacoes = registro.get("reacoes") or {}
    obs_dict = respostas.get("observacoes") or {}
    data_br = formatar_data_br(registro.get("data_atividade", ""))
    pediu_ajuda, texto_ajuda = resumir_uso_ajuda(registro)

    etapas_nomes = {
        "0": "Etapa 1 — Minha ideia",
        "1": "Etapa 2 — Vamos testar",
        "2": "Etapa 3 — O que aconteceu",
        "3": "Etapa 4 — O que descobrimos"
    }

    obs_html = ""
    if obs_dict:
        for perg, resp in obs_dict.items():
            texto_resp = resp.strip() if str(resp).strip() else "Não preenchido"
            obs_html += f"""
            <div style="margin-bottom:10px;">
                <div style="font-weight:700;color:#111111;">{perg}</div>
                <div style="color:#222222;margin-top:2px;">{texto_resp}</div>
            </div>
            """
    else:
        obs_html = f'<div style="color:#222222;">{respostas.get("observacao") or "Não preenchido"}</div>'

    reacoes_html = ""
    for k in ["0", "1", "2", "3"]:
        val = reacoes.get(k, reacoes.get(int(k), "—"))
        reacoes_html += f"<li><strong>{etapas_nomes[k]}:</strong> {val}</li>"

    audio_bytes, audio_mime = obter_audio_bytes(registro)
    audio_html = ""
    if audio_bytes:
        audio_b64 = base64.b64encode(audio_bytes).decode("ascii")
        audio_html = f"""
        <div style="margin-top:12px;">
            <div style="font-weight:700;color:#1B4332;margin-bottom:6px;">🎙️ Áudio de observação do aluno:</div>
            <audio controls src="data:{audio_mime};base64,{audio_b64}" style="width:100%;max-width:480px;"></audio>
        </div>
        """
    elif registro.get("audio_presente"):
        audio_html = '<div style="margin-top:10px;font-weight:700;color:#1B4332;">🎙️ Áudio de observação anexado pelo aluno.</div>'

    foto_html = ""
    foto_b64 = registro.get("foto_base64")
    foto_mime = registro.get("foto_mime") or "image/jpeg"
    foto_nome = registro.get("foto_nome") or "foto_experimento"
    if foto_b64:
        foto_html = f"""
        <div style="margin-top:16px;">
            <div style="font-weight:800;margin-bottom:8px;">📷 Foto anexada ({foto_nome}):</div>
            <img src="data:{foto_mime};base64,{foto_b64}" alt="{foto_nome}"
                 style="max-width:100%;max-height:420px;border-radius:10px;border:2px solid #111111;" />
        </div>
        """

    professor_html = ""
    feedback_prof = (registro.get("feedback_professor") or "").strip()
    missao_prof = (registro.get("missao_extra") or "").strip()
    if feedback_prof or missao_prof:
        itens_prof = ""
        if feedback_prof:
            itens_prof += f'<p><strong>💬 Retorno do professor:</strong> {feedback_prof}</p>'
        if missao_prof:
            itens_prof += f'<p><strong>🚀 Missão extra:</strong> {missao_prof}</p>'
        professor_html = f"""
        <div class="bloco" style="border-left-color:#1D4ED8;background:#EFF6FF;">
          <div class="rotulo">👩‍🏫 Orientações do professor</div>
          {itens_prof}
        </div>
        """

    status_ajuda_html = "Com apoio registrado" if pediu_ajuda else "Sem ajuda"

    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8" />
<title>Resumo — {registro.get("nome", "Pequeno Cientista")}</title>
<style>
  @page {{ margin: 18mm; }}
  @media print {{
    body {{ margin: 0; padding: 0; }}
  }}
  body {{ font-family: Arial, sans-serif; max-width: 780px; margin: 24px auto; padding: 20px; color: #111111; background: #FFFFFF; }}
  .caixa {{ border: 2px solid #111111; border-radius: 14px; padding: 22px; }}
  .emblema {{ background: #EEF7F2; border: 2px solid #285747; border-radius: 12px; padding: 12px 16px; margin-bottom: 16px; }}
  h1 {{ margin-top: 0; color: #1B4332; }}
  .bloco {{ background: #F8FAFC; border-left: 5px solid #285747; padding: 12px 16px; margin: 14px 0; border-radius: 6px; page-break-inside: avoid; }}
  .rotulo {{ font-weight: 700; margin-bottom: 4px; }}
</style>
</head>
<body>
  <div class="caixa">
    <div class="emblema">
      <strong>🏅 Certificado de Pequeno Cientista</strong> — Parabéns por investigar com curiosidade e atenção!
    </div>
    <h1>🔬 Cientista de Bolso — Registro de Investigação</h1>
    <p><strong>Cientista:</strong> {registro.get("nome", "")} &nbsp;|&nbsp;
       <strong>Turma:</strong> {registro.get("turma", "")} &nbsp;|&nbsp;
       <strong>Data:</strong> {data_br}</p>
    <p><strong>Investigação:</strong> {registro.get("titulo", "")}</p>

    <div class="bloco">
      <div class="rotulo">💭 Minha ideia (hipótese):</div>
      <div>{respostas.get("hipotese") or "Não informada"}</div>
    </div>

    <div class="bloco">
      <div class="rotulo">👀 O que aconteceu na observação:</div>
      {obs_html}
      {audio_html}
      {foto_html}
    </div>

    <div class="bloco">
      <div class="rotulo">💡 O que eu aprendi:</div>
      <div>{respostas.get("descoberta") or "Não preenchido"}</div>
    </div>

    <div class="bloco">
      <div class="rotulo">⭐ Autoavaliação:</div>
      <div>{respostas.get("autoavaliacao") or "Não informada"}</div>
    </div>

    <div class="bloco">
      <div class="rotulo">🧭 Apoio na escrita ({status_ajuda_html}):</div>
      <div>{texto_ajuda}</div>
    </div>

    <div class="bloco">
      <div class="rotulo">😊 Como me senti em cada etapa:</div>
      <ul>{reacoes_html}</ul>
    </div>

    {professor_html}
  </div>
</body>
</html>"""

def exibir_resumo_bonito(registro, mostrar_registro_ajuda=True):
    respostas = registro.get("respostas") or {}
    reacoes = registro.get("reacoes") or {}
    obs_dict = respostas.get("observacoes") or {}
    data_br = formatar_data_br(registro.get("data_atividade", ""))
    pediu_ajuda, texto_ajuda = resumir_uso_ajuda(registro)
    audio_bytes, audio_mime = obter_audio_bytes(registro)

    etapas_nomes = {
        "0": "1. Eu acho que...",
        "1": "2. Vamos testar!",
        "2": "3. O que aconteceu?",
        "3": "4. O que descobrimos!"
    }

    st.markdown('<div class="ficha-atividade">', unsafe_allow_html=True)
    st.markdown(
        f'<div class="emblema-cientista">'
        f'<strong>🏅 Emblema de Pequeno Cientista</strong><br>'
        f'<span><strong>{registro.get("nome", "")}</strong> • Turma <strong>{registro.get("turma", "")}</strong> • {data_br}</span>'
        f'</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        f'<div class="ficha-cabecalho">'
        f'<h3>🔎 {registro.get("titulo", "")}</h3>'
        f'</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        f'<div class="ficha-bloco">'
        f'<div class="ficha-rotulo">💭 Minha ideia inicial</div>'
        f'<div class="ficha-valor">{respostas.get("hipotese") or "Não escolhida"}</div>'
        f'</div>',
        unsafe_allow_html=True
    )

    st.markdown('<div class="ficha-bloco"><div class="ficha-rotulo">👀 O que observei no teste</div>', unsafe_allow_html=True)
    if obs_dict:
        for perg, resp in obs_dict.items():
            texto_resp = resp.strip() if str(resp).strip() else "Não respondido"
            st.markdown(f'<p style="margin-bottom:8px;"><strong>{perg}</strong><br>{texto_resp}</p>', unsafe_allow_html=True)
    else:
        st.write(respostas.get("observacao") or "Não respondido")
    if audio_bytes:
        st.audio(audio_bytes, format=audio_mime)
    elif registro.get("audio_presente"):
        st.markdown('<p style="margin-top:8px;"><strong>🎙️ Áudio de observação:</strong> Áudio anexado pelo aluno.</p>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    foto_b64 = registro.get("foto_base64")
    foto_nome = registro.get("foto_nome") or "Foto do experimento"
    if foto_b64:
        try:
            img_bytes = base64.b64decode(foto_b64)
            st.image(img_bytes, caption=f"📷 Foto anexada: {foto_nome}", use_container_width=True)
        except Exception:
            st.caption(f"📷 Foto anexada: {foto_nome}")

    st.markdown(
        f'<div class="ficha-bloco">'
        f'<div class="ficha-rotulo">💡 O que eu aprendi</div>'
        f'<div class="ficha-valor">{respostas.get("descoberta") or "Não preenchido"}</div>'
        f'</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        f'<div class="ficha-bloco">'
        f'<div class="ficha-rotulo">⭐ Você entendeu por que isso acontece?</div>'
        f'<div class="ficha-valor">{respostas.get("autoavaliacao") or "Não informado"}</div>'
        f'</div>',
        unsafe_allow_html=True
    )

    if mostrar_registro_ajuda:
        st.markdown(
            f'<div class="ficha-bloco">'
            f'<div class="ficha-rotulo">🧭 Apoio utilizado na escrita</div>'
            f'<div class="ficha-valor">{"⚠️ " if pediu_ajuda else "✅ "}{texto_ajuda}</div>'
            f'</div>',
            unsafe_allow_html=True
        )

    st.markdown('<div class="ficha-bloco"><div class="ficha-rotulo">😊 Como me senti em cada etapa</div>', unsafe_allow_html=True)
    for k in ["0", "1", "2", "3"]:
        val = reacoes.get(k, reacoes.get(int(k), "—"))
        st.write(f"• **{etapas_nomes[k]}** {val}")
    st.markdown('</div>', unsafe_allow_html=True)

    feedback_prof = (registro.get("feedback_professor") or "").strip()
    missao_prof = (registro.get("missao_extra") or "").strip()
    if feedback_prof or missao_prof:
        st.markdown('<div class="ficha-bloco"><div class="ficha-rotulo">👩‍🏫 Retorno do professor</div>', unsafe_allow_html=True)
        if feedback_prof:
            st.markdown(f'<p style="margin-bottom:8px;"><strong>Comentário:</strong> {feedback_prof}</p>', unsafe_allow_html=True)
        if missao_prof:
            st.markdown(f'<p style="margin-bottom:0;"><strong>🚀 Missão extra:</strong> {missao_prof}</p>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

def get_supabase():
    try:
        from supabase import create_client
        url = st.secrets.get("SUPABASE_URL", os.getenv("SUPABASE_URL"))
        key = st.secrets.get("SUPABASE_KEY", os.getenv("SUPABASE_KEY"))
        if url and key:
            return create_client(url, key)
    except Exception:
        return None
    return None

supabase = get_supabase()

def load_config_professor():
    padrao_modo = "Liberar respostas prontas e IA (estudo)"
    padrao_mostrar = True
    padrao_perguntas = {}
    if supabase:
        try:
            res = supabase.table("respostas_alunos").select("*").eq("id", CONFIG_RECORD_ID).limit(1).execute()
            if res.data:
                cfg = (res.data[0].get("respostas") or {}).get("config_professor") or {}
                modo_salvo = cfg.get("modo_ajuda_professor") or padrao_modo
                mostrar_salvo = bool(cfg.get("mostrar_ajuda_professor", padrao_mostrar))
                perguntas_salvas = cfg.get("perguntas_professor") or {}
                if not isinstance(perguntas_salvas, dict):
                    perguntas_salvas = {}
                st.session_state.modo_ajuda_professor = modo_salvo
                st.session_state.mostrar_ajuda_professor = mostrar_salvo
                st.session_state.perguntas_professor = perguntas_salvas
                return modo_salvo, mostrar_salvo, perguntas_salvas
        except Exception:
            pass
    perg_sessao = st.session_state.get("perguntas_professor", padrao_perguntas)
    if not isinstance(perg_sessao, dict):
        perg_sessao = {}
    return (
        st.session_state.get("modo_ajuda_professor", padrao_modo),
        st.session_state.get("mostrar_ajuda_professor", padrao_mostrar),
        perg_sessao,
    )

def save_config_professor(modo_ajuda, mostrar_ajuda, perguntas_prof=None):
    if perguntas_prof is None:
        perguntas_prof = st.session_state.get("perguntas_professor") or {}
    st.session_state.modo_ajuda_professor = modo_ajuda
    st.session_state.mostrar_ajuda_professor = mostrar_ajuda
    st.session_state.perguntas_professor = perguntas_prof
    if supabase:
        try:
            registro_cfg = {
                "id": CONFIG_RECORD_ID,
                "nome": "__CONFIG__",
                "turma": "__CONFIG__",
                "data_atividade": str(date.today()),
                "investigacao": "config",
                "titulo": "Configuração do Professor",
                "respostas": {
                    "config_professor": {
                        "modo_ajuda_professor": modo_ajuda,
                        "mostrar_ajuda_professor": bool(mostrar_ajuda),
                        "perguntas_professor": perguntas_prof
                    }
                },
                "status": "Configuração",
                "atualizado_em": datetime.now().isoformat(timespec="seconds")
            }
            supabase.table("respostas_alunos").upsert(registro_cfg, on_conflict="id").execute()
            return True
        except Exception:
            return False
    return True

def save_submission(record):
    if supabase:
        try:
            supabase.table("respostas_alunos").upsert(record, on_conflict="id").execute()
            return True
        except Exception as exc:
            st.error("Não foi possível salvar no banco compartilhado. Confira a configuração do Supabase.")
            st.caption(str(exc))
            return False
    st.session_state.setdefault("envios_locais", [])
    st.session_state.envios_locais.append(record)
    return True

def update_record(record_id, changes):
    if supabase:
        try:
            supabase.table("respostas_alunos").update(changes).eq("id", record_id).execute()
            return True
        except Exception:
            return False
    for item in st.session_state.get("envios_locais", []):
        if item.get("id") == record_id:
            item.update(changes)
            return True
    return False

def load_records():
    if supabase:
        try:
            result = supabase.table("respostas_alunos").select("*").neq("id", CONFIG_RECORD_ID).order("atualizado_em", desc=True).execute()
            return result.data or []
        except Exception:
            st.warning("Não foi possível consultar o banco compartilhado.")
    return [r for r in st.session_state.get("envios_locais", []) if r.get("id") != CONFIG_RECORD_ID]

def normalizar_chave_aluno(nome_str, turma_str):
    nome_limpo = re.sub(r"\s+", " ", (nome_str or "").strip().lower())
    turma_limpa = re.sub(r"\s+", "", (turma_str or "").strip().lower())
    return f"{nome_limpo}__{turma_limpa}"

def speak(text):
    safe = json.dumps(text, ensure_ascii=False)
    components.html(f"""
    <button onclick='window.speechSynthesis.cancel();let u=new SpeechSynthesisUtterance({safe});
    u.lang="pt-BR";u.rate=0.88;window.speechSynthesis.speak(u);'
    style="background:#E5F0E9;color:#285747;border:2px solid #000000;
    border-radius:12px;padding:12px 16px;font-size:18px;font-weight:700;width:100%;cursor:pointer;">
    🔊 Ouvir enunciado</button>""", height=58)

def limpar_investigacao_atual():
    for chave_limpar in [
        "atividade_id", "investigacao", "dados_ia", "etapa", "respostas",
        "reacoes", "ajudas_usadas", "texto_pendente", "foto_nome",
        "foto_base64", "foto_mime", "audio_bytes", "audio_mime",
        "audio_base64", "iniciada_em", "concluida", "registro_final"
    ]:
        st.session_state.pop(chave_limpar, None)

# Configurações pedagógicas e perguntas personalizadas controladas pelo professor
modo_ajuda_ativo, mostrar_ajuda_no_resumo, perguntas_professor = load_config_professor()

# Monta catálogo completo de investigações (padrão + criadas pelo professor)
catalogo_investigacoes = dict(investigacoes)
for p_id, p_dados in perguntas_professor.items():
    if isinstance(p_dados, dict) and p_dados.get("titulo"):
        catalogo_investigacoes[p_id] = p_dados

# ---------- Navegação na barra lateral ----------
opcoes_acesso = ["🏠 Início", "👧 Área do aluno", "👩‍🏫 Área do professor"]
if "modo_nav" not in st.session_state or st.session_state.modo_nav not in opcoes_acesso:
    st.session_state.modo_nav = "🏠 Início"

if st.session_state.get("destino_nav_pendente") in opcoes_acesso:
    st.session_state.modo_nav = st.session_state.pop("destino_nav_pendente")

modo = st.sidebar.radio("Acesso", opcoes_acesso, key="modo_nav")

nome = ""
turma = ""
pin_aluno = ""
data_atividade = date.today()

if modo == "👧 Área do aluno":
    st.sidebar.divider()
    st.sidebar.subheader("🧒 Identificação do aluno")
    nome = st.sidebar.text_input("Nome completo *", key="aluno_nome")
    turma = st.sidebar.text_input("Turma *", key="aluno_turma")
    pin_aluno = st.sidebar.text_input("Meu PIN / código pessoal *", type="password", key="aluno_pin",
                                      help="Crie ou digite o seu código pessoal para abrir apenas as suas atividades.")
    data_atividade = st.sidebar.date_input("Data", value=date.today(), key="data_atividade")

# ---------- Cabeçalho ----------
st.title("🔬 Cientista de Bolso")
st.markdown("Toda pergunta pode virar uma descoberta!")
st.divider()

if modo == "🏠 Início":
    exibir_pagina_inicial()

elif modo == "👧 Área do aluno":
    if modo_ajuda_ativo == "Bloquear ajuda e IA (avaliação)":
        st.caption("📝 Modo atual definido pelo professor: atividade sem ajuda extra (avaliação).")
    elif modo_ajuda_ativo == "Liberar só respostas prontas":
        st.caption("💡 Modo atual: respostas prontas liberadas (IA desativada).")
    else:
        st.caption("✨ Modo atual: estudo e recapitulação com respostas prontas e apoio de IA liberados.")

    aba_aluno = st.radio(
        "Escolha o que você quer acessar:",
        ["🔬 Fazer investigação / prova", "📂 Minhas atividades e retornos"],
        horizontal=True,
        key="aba_aluno_radio"
    )

    if aba_aluno == "🔬 Fazer investigação / prova":
        st.subheader("📖 Como está a leitura?")
        nivel = st.radio("O professor escolhe o nível da criança:",
                         ["Ainda não leio", "Estou começando a ler", "Já leio bem"],
                         key="nivel_leitura")

        if not nome.strip() or not turma.strip() or not pin_aluno.strip():
            st.info("👈 Preencha seu **Nome completo**, sua **Turma** e o seu **PIN / código pessoal** na barra lateral antes de começar.")

        st.subheader("🔎 O que você quer descobrir?")
        opcoes = {dados_item["titulo"]: chave_item for chave_item, dados_item in catalogo_investigacoes.items()}
        escolha = st.selectbox("Escolha uma pergunta:", ["Escolha uma pergunta..."] + list(opcoes))
        pergunta_personalizada = st.text_input("Ou escreva sua própria pergunta:")
        chave = opcoes.get(escolha)

        if pergunta_personalizada.strip():
            texto_pergunta = pergunta_personalizada.strip()
            p = texto_pergunta.lower()
            if "pão" in p or "pao" in p:
                chave = "pao"
            elif "poça" in p or "poca" in p or "água" in p or "agua" in p:
                chave = "poca"
            elif "coração" in p or "coracao" in p:
                chave = "coracao"
            else:
                chave = "ia"
        else:
            texto_pergunta = escolha if escolha != "Escolha uma pergunta..." else ""

        if st.button("🔬 COMEÇAR A INVESTIGAR", use_container_width=True):
            if not nome.strip() or not turma.strip() or not pin_aluno.strip():
                st.error("Preencha seu nome completo, sua turma e o seu PIN pessoal na barra lateral antes de começar.")
            elif not texto_pergunta:
                st.warning("Escolha ou escreva uma pergunta primeiro.")
            elif chave == "ia":
                with st.spinner("🤖 Criando sua investigação científica..."):
                    dados_ia, erro_ia = gerar_investigacao_ia(texto_pergunta)
                if erro_ia:
                    st.warning(erro_ia)
                else:
                    limpar_investigacao_atual()
                    st.session_state.atividade_id = str(uuid.uuid4())
                    st.session_state.investigacao = "ia"
                    st.session_state.dados_ia = dados_ia
                    st.session_state.etapa = 0
                    st.session_state.respostas = {}
                    st.session_state.reacoes = {}
                    st.session_state.ajudas_usadas = {}
                    st.session_state.iniciada_em = datetime.now().isoformat(timespec="seconds")
                    st.session_state.concluida = False
                    st.rerun()
            else:
                limpar_investigacao_atual()
                st.session_state.atividade_id = str(uuid.uuid4())
                st.session_state.investigacao = chave
                st.session_state.dados_ia = None
                st.session_state.etapa = 0
                st.session_state.respostas = {}
                st.session_state.reacoes = {}
                st.session_state.ajudas_usadas = {}
                st.session_state.iniciada_em = datetime.now().isoformat(timespec="seconds")
                st.session_state.concluida = False
                st.rerun()

        if st.session_state.get("investigacao"):
            if st.session_state.investigacao == "ia" and st.session_state.get("dados_ia"):
                dados = st.session_state.dados_ia
            else:
                dados = catalogo_investigacoes.get(st.session_state.investigacao, investigacoes["pao"])

            etapa = st.session_state.get("etapa", 0)
            st.divider()
            st.subheader(f'{dados["emoji"]} {dados["titulo"]}')
            st.progress((etapa + 1) / 4, text=f"Etapa {etapa + 1} de 4")

            respostas = st.session_state.setdefault("respostas", {})
            reacoes = st.session_state.setdefault("reacoes", {})
            labels_reacao = ["😍 Achei muito legal", "🤔 Fiquei curioso", "🆘 Preciso de ajuda"]

            if etapa == 0:
                st.markdown("## 1. 💭 Eu acho que...")
                enunciado = "O que você acha que vai acontecer?"
                st.write(enunciado); speak(enunciado)
                respostas["hipotese"] = st.radio("Escolha sua ideia:", dados["hipoteses"], key="resp_hipotese")
                if respostas.get("hipotese"):
                    if st.button("🔊 Ouvir a ideia escolhida", key="ouvir_hipotese_btn"):
                        speak(respostas["hipotese"])
            elif etapa == 1:
                st.markdown("## 2. 🧪 Vamos testar!")
                enunciado = "Antes de começar, vamos conhecer a experiência passo a passo."
                st.write(enunciado); speak(enunciado)
                exibir_desenho(dados)
                st.markdown("### Como será a experiência?")
                for aviso in dados["sensoriais"]:
                    st.info(aviso)
                st.warning(dados["cuidado"])
                st.markdown("### Materiais")
                for material in dados["materiais"]:
                    st.write("☐ " + material)
                st.markdown("### Passo a passo")
                for i, passo in enumerate(dados["passos"], 1):
                    st.write(f"**{i}.** {passo}")
            elif etapa == 2:
                st.markdown("## 3. 👀 O que aconteceu?")
                if modo_ajuda_ativo == "Bloquear ajuda e IA (avaliação)":
                    st.caption("Escreva com as suas palavras o que você observou na experiência.")
                else:
                    st.caption("Escreva sua resposta ou abra a ajuda embaixo da pergunta conforme liberado pelo professor.")

                pendente = st.session_state.get("texto_pendente")
                if pendente:
                    idx_dest, novo_texto = pendente
                    st.session_state[f"texto_observacao_{idx_dest}"] = novo_texto
                    st.session_state.texto_pendente = None

                observacoes_dict = {}
                opcoes_lista = dados.get("opcoes_observacoes", [])

                for idx, pergunta in enumerate(dados["observacoes"]):
                    st.markdown(f"**{idx + 1}. {pergunta}**")
                    speak(pergunta)
                    chave_caixa = f"texto_observacao_{idx}"
                    valor = st.text_area(
                        f"Resposta para a pergunta {idx + 1}:",
                        placeholder="Escreva aqui o que você observou...",
                        height=100,
                        key=chave_caixa,
                        label_visibility="collapsed"
                    )
                    observacoes_dict[pergunta] = valor

                    if modo_ajuda_ativo != "Bloquear ajuda e IA (avaliação)":
                        frases_pergunta = opcoes_lista[idx] if idx < len(opcoes_lista) else []
                        with st.expander(f"💡 Precisa de ajuda na pergunta {idx + 1}?"):
                            for opt_i, frase_pronta in enumerate(frases_pergunta):
                                if st.button(f"✅ {frase_pronta}", key=f"frase_{idx}_{opt_i}", use_container_width=True):
                                    registrar_ajuda(idx, pergunta, "resposta pronta")
                                    st.session_state.texto_pendente = (idx, frase_pronta)
                                    st.rerun()

                            if modo_ajuda_ativo == "Liberar respostas prontas e IA (estudo)" and valor.strip():
                                if st.button(f"✨ Organizar minha frase com IA (Pergunta {idx + 1})", key=f"melhorar_{idx}", use_container_width=True):
                                    with st.spinner("Organizando sua resposta..."):
                                        frase_ok, err_melhoria = melhorar_resposta_ia(pergunta, valor.strip(), dados["titulo"])
                                    if err_melhoria:
                                        st.warning(err_melhoria)
                                    else:
                                        registrar_ajuda(idx, pergunta, "IA")
                                        st.session_state.texto_pendente = (idx, frase_ok)
                                        st.rerun()

                respostas["observacoes"] = observacoes_dict
                respostas["observacao"] = "\n".join(
                    f"{perg}: {resp}" for perg, resp in observacoes_dict.items() if resp.strip()
                )
                respostas["ajudas_usadas"] = dict(st.session_state.get("ajudas_usadas") or {})

                st.divider()
                foto = st.file_uploader("📷 Envie uma foto ou desenho do experimento",
                                        type=["png", "jpg", "jpeg"], key="foto_experimento")
                if foto:
                    st.image(foto, caption="Registro visual do experimento", use_container_width=True)
                    raw_img = foto.getvalue()
                    st.session_state.foto_nome = foto.name
                    st.session_state.foto_mime = foto.type or "image/jpeg"
                    st.session_state.foto_base64 = base64.b64encode(raw_img).decode("ascii")
                audio = st.audio_input("🎙️ Grave um áudio contando o que observou", key="audio_observacao")
                if audio:
                    raw_audio = audio.getvalue()
                    st.audio(raw_audio)
                    st.session_state.audio_bytes = raw_audio
                    st.session_state.audio_mime = getattr(audio, "type", None) or "audio/wav"
                    st.session_state.audio_base64 = base64.b64encode(raw_audio).decode("ascii")
            else:
                st.markdown("## 4. 💡 O que descobrimos!")
                explicacao = dados["curta"] if nivel == "Ainda não leio" else dados["explicacao"]
                st.success(explicacao)
                speak("O que descobrimos? " + explicacao)
                respostas["descoberta"] = st.text_area("O que você aprendeu?",
                    placeholder="Eu descobri que...", height=110, key="texto_descoberta")
                st.markdown("### Como foi sua aprendizagem?")
                enunciado = "Você entendeu por que isso acontece?"
                st.write(enunciado); speak(enunciado)
                respostas["autoavaliacao"] = st.radio("Escolha uma opção:",
                    ["Sim", "Mais ou menos", "Ainda tenho dúvidas"], key="autoavaliacao")

            st.divider()
            st.caption("Como você se sentiu nesta etapa?")
            reacoes[etapa] = st.radio("Escolha uma reação:", labels_reacao,
                                      horizontal=False, key=f"reacao_{etapa}",
                                      label_visibility="collapsed")
            if reacoes[etapa] == "🆘 Preciso de ajuda":
                st.warning("Seu professor poderá ver que você precisa de ajuda.")

            c1, c2 = st.columns(2)
            with c1:
                if etapa > 0 and st.button("← VOLTAR", use_container_width=True):
                    st.session_state.etapa -= 1
                    st.rerun()
            with c2:
                if etapa < 3 and st.button("PRÓXIMO →", use_container_width=True):
                    st.session_state.etapa += 1
                    st.rerun()

            if etapa == 3:
                st.divider()
                if st.button("🏁 CONCLUIR E ENVIAR RESPOSTAS", use_container_width=True, type="primary"):
                    nome_ok = st.session_state.get("aluno_nome", "").strip()
                    turma_ok = st.session_state.get("aluno_turma", "").strip()
                    pin_ok = (st.session_state.get("aluno_pin") or "").strip()
                    if not nome_ok or not turma_ok or not pin_ok:
                        st.error("Precisamos do nome completo, da turma e do seu PIN pessoal na barra lateral para enviar.")
                    else:
                        chave_envio = normalizar_chave_aluno(nome_ok, turma_ok)
                        regs_anteriores = [
                            r for r in load_records()
                            if normalizar_chave_aluno(r.get("nome"), r.get("turma")) == chave_envio
                        ]
                        pines_anteriores = {
                            str(((r.get("respostas") or {}).get("pin_aluno") or "")).strip()
                            for r in regs_anteriores
                            if str(((r.get("respostas") or {}).get("pin_aluno") or "")).strip()
                        }
                        if pines_anteriores and pin_ok not in pines_anteriores:
                            st.error("Este PIN não confere com o PIN já usado anteriormente para este nome e turma.")
                        else:
                            respostas["ajudas_usadas"] = dict(st.session_state.get("ajudas_usadas") or {})
                            respostas["pin_aluno"] = pin_ok
                            audio_b64_final = st.session_state.get("audio_base64")
                            if not audio_b64_final and st.session_state.get("audio_bytes"):
                                audio_b64_final = base64.b64encode(st.session_state.get("audio_bytes")).decode("ascii")
                            registro = {
                                "id": st.session_state.atividade_id,
                                "nome": nome_ok,
                                "turma": turma_ok,
                                "data_atividade": str(st.session_state.data_atividade),
                                "investigacao": st.session_state.investigacao,
                                "titulo": dados["titulo"],
                                "nivel_leitura": nivel,
                                "respostas": respostas,
                                "reacoes": reacoes,
                                "foto_nome": st.session_state.get("foto_nome"),
                                "foto_mime": st.session_state.get("foto_mime"),
                                "foto_base64": st.session_state.get("foto_base64"),
                                "audio_presente": bool(audio_b64_final or st.session_state.get("audio_bytes")),
                                "audio_mime": st.session_state.get("audio_mime") or "audio/wav",
                                "audio_base64": audio_b64_final,
                                "status": "Concluída",
                                "etapa_atual": 4,
                                "iniciada_em": st.session_state.get("iniciada_em"),
                                "atualizado_em": datetime.now().isoformat(timespec="seconds"),
                                "feedback_professor": "",
                                "missao_extra": ""
                            }
                            if save_submission(registro):
                                st.session_state.registro_final = registro
                                st.session_state.concluida = True
                                st.success("Atividade enviada com suas respostas, foto e áudio! Parabéns, Pequeno Cientista!")
                                st.balloons()

            if st.session_state.get("concluida") and st.session_state.get("registro_final"):
                registro = dict(st.session_state.registro_final)
                if st.session_state.get("atividade_id") and supabase:
                    try:
                        atual = supabase.table("respostas_alunos").select("*").eq("id", st.session_state.atividade_id).limit(1).execute()
                        if atual.data:
                            registro.update(atual.data[0])
                    except Exception:
                        pass
                st.divider()
                st.title("🏅 Pequeno Cientista!")
                st.success("Sua investigação foi concluída e enviada junto com o que você escreveu e anexou.")
                exibir_resumo_bonito(registro, mostrar_registro_ajuda=mostrar_ajuda_no_resumo)
                html_resumo = montar_html_resumo(registro)
                st.download_button(
                    "⬇️ Baixar atividade completa (com foto)",
                    data=html_resumo.encode("utf-8"),
                    file_name="resumo_pequeno_cientista.html",
                    mime="text/html",
                    use_container_width=True
                )
                if st.button("🔄 Fazer outra investigação", use_container_width=True):
                    limpar_investigacao_atual()
                    st.rerun()

            if st.session_state.get("atividade_id") and supabase:
                try:
                    atual = supabase.table("respostas_alunos").select("*").eq("id", st.session_state.atividade_id).limit(1).execute()
                    if atual.data:
                        item = atual.data[0]
                        if item.get("feedback_professor"):
                            st.info("💬 Retorno do professor: " + item["feedback_professor"])
                        if item.get("missao_extra"):
                            st.success("🚀 Sua missão extra: " + item["missao_extra"])
                except Exception:
                    pass

    elif aba_aluno == "📂 Minhas atividades e retornos":
        st.subheader("📂 Minhas atividades, provas e retornos")
        st.write("Digite seu nome, turma e seu PIN pessoal na barra lateral e clique no botão abaixo para abrir apenas as suas atividades.")

        if not nome.strip() or not turma.strip() or not pin_aluno.strip():
            st.info("👈 Preencha seu **Nome completo**, sua **Turma** e seu **PIN / código pessoal** na barra lateral para abrir.")
        else:
            if st.button("🔓 Abrir minhas atividades", key="btn_abrir_minhas_atividades", use_container_width=True):
                st.session_state["historico_aluno_desbloqueado_chave"] = (
                    f"{normalizar_chave_aluno(nome, turma)}:::{pin_aluno.strip()}"
                )

            chave_esperada = f"{normalizar_chave_aluno(nome, turma)}:::{pin_aluno.strip()}"
            if st.session_state.get("historico_aluno_desbloqueado_chave") != chave_esperada:
                st.warning("🔒 Clique em **Abrir minhas atividades** com o seu PIN pessoal para consultar suas provas, atividades e retornos.")
            else:
                chave_atual = normalizar_chave_aluno(nome, turma)
                todos_regs = load_records()
                regs_aluno = [
                    r for r in todos_regs
                    if normalizar_chave_aluno(r.get("nome"), r.get("turma")) == chave_atual
                ]
                meus_regs = []
                for r in regs_aluno:
                    pin_salvo = str(((r.get("respostas") or {}).get("pin_aluno") or "")).strip()
                    if not pin_salvo or pin_salvo == pin_aluno.strip():
                        meus_regs.append(r)

                if not meus_regs:
                    st.error("Não encontramos atividades suas com esse nome, turma e PIN.")
                else:
                    com_retorno = sum(
                        1 for r in meus_regs
                        if (r.get("feedback_professor") or "").strip() or (r.get("missao_extra") or "").strip()
                    )
                    st.success(
                        f"Acesso liberado para **{nome.strip()}** (Turma **{turma.strip()}**): "
                        f"**{len(meus_regs)}** atividade(s)/prova(s) • **{com_retorno}** com retorno do professor."
                    )

                    rotulos_meus = []
                    mapa_meus = {}
                    for idx_m, reg_m in enumerate(meus_regs):
                        data_m = formatar_data_br(reg_m.get("data_atividade", ""))
                        titulo_m = reg_m.get("titulo") or "Investigação"
                        tem_retorno = bool((reg_m.get("feedback_professor") or "").strip() or (reg_m.get("missao_extra") or "").strip())
                        sinal_ret = "💬 Com retorno" if tem_retorno else "⏳ Aguardando retorno"
                        rot_m = f"{data_m} • {titulo_m} ({sinal_ret}) [{idx_m + 1}]"
                        rotulos_meus.append(rot_m)
                        mapa_meus[rot_m] = reg_m

                    escolha_meu = st.selectbox("Escolha uma atividade ou prova para abrir:", rotulos_meus, key="meu_historico_select")
                    reg_aberto = mapa_meus.get(escolha_meu)

                    if reg_aberto:
                        respostas_m = reg_aberto.get("respostas") or {}
                        st.markdown(f"**⭐ Sua autoavaliação:** {respostas_m.get('autoavaliacao') or 'Não informada'}")
                        if (reg_aberto.get("feedback_professor") or "").strip():
                            st.info("💬 **Retorno do professor:** " + reg_aberto["feedback_professor"])
                        else:
                            st.caption("💬 Ainda não há comentário do professor neste envio.")
                        if (reg_aberto.get("missao_extra") or "").strip():
                            st.success("🚀 **Missão extra do professor:** " + reg_aberto["missao_extra"])

                        exibir_resumo_bonito(reg_aberto, mostrar_registro_ajuda=mostrar_ajuda_no_resumo)

                        html_meu = montar_html_resumo(reg_aberto)
                        st.download_button(
                            "⬇️ Baixar esta atividade / prova (HTML)",
                            data=html_meu.encode("utf-8"),
                            file_name=f"minha_atividade_{reg_aberto.get('id', 'registro')}.html",
                            mime="text/html",
                            key=f"baixar_meu_{reg_aberto.get('id')}",
                            use_container_width=True
                        )

elif modo == "👩‍🏫 Área do professor":
    st.title("👩‍🏫 Painel do professor")
    st.write("Configure a turma, adicione perguntas e consulte um aluno por vez na barra lateral.")
    senha_configurada = st.secrets.get("SENHA_PROFESSOR", os.getenv("SENHA_PROFESSOR", ""))
    if not senha_configurada:
        st.warning("Configure SENHA_PROFESSOR nos Secrets do Streamlit antes de usar este painel com alunos.")
        senha = st.text_input("Senha do professor", type="password")
        autenticado = False
    else:
        senha = st.text_input("Senha do professor", type="password")
        autenticado = senha == senha_configurada

    if autenticado:
        if not supabase:
            st.warning("Modo de demonstração: sem Supabase, só aparecem registros desta sessão. Para acompanhar vários alunos em tempo real, configure o banco compartilhado.")

        registros = load_records()

        # ---------- Turmas, Alunos e Filtros na barra lateral ----------
        st.sidebar.divider()
        st.sidebar.subheader("📚 Turmas e Alunos")

        opcoes_filtro_rapido = [
            "Todos",
            "Precisam de ajuda",
            "Sem retorno enviado",
            "Usaram ajuda na escrita",
            "Sem ajuda na escrita"
        ]
        filtro_rapido = st.sidebar.selectbox(
            "Visão rápida:",
            opcoes_filtro_rapido,
            key="filtro_professor_sidebar"
        )

        registros_filtro = []
        for r in registros:
            reacoes_r = r.get("reacoes") or {}
            precisa_r = any("Preciso de ajuda" in str(v) for v in reacoes_r.values())
            sem_retorno_r = not (r.get("feedback_professor") or "").strip() and not (r.get("missao_extra") or "").strip()
            pediu_ajuda_r, _ = resumir_uso_ajuda(r)

            if filtro_rapido == "Precisam de ajuda" and not precisa_r:
                continue
            if filtro_rapido == "Sem retorno enviado" and not sem_retorno_r:
                continue
            if filtro_rapido == "Usaram ajuda na escrita" and not pediu_ajuda_r:
                continue
            if filtro_rapido == "Sem ajuda na escrita" and pediu_ajuda_r:
                continue
            registros_filtro.append(r)

        turmas_disponiveis = sorted({
            (r.get("turma") or "Sem turma").strip() for r in registros_filtro
        })
        if turmas_disponiveis:
            turma_selecionada = st.sidebar.selectbox(
                "Turma:",
                ["Todas as turmas"] + turmas_disponiveis,
                key="prof_turma_sidebar"
            )
        else:
            turma_selecionada = "Todas as turmas"

        if turma_selecionada == "Todas as turmas":
            regs_na_turma = registros_filtro
        else:
            regs_na_turma = [
                r for r in registros_filtro
                if (r.get("turma") or "Sem turma").strip() == turma_selecionada
            ]

        nomes_disponiveis = sorted({
            (r.get("nome") or "Aluno").strip() for r in regs_na_turma
        })
        if nomes_disponiveis:
            aluno_selecionado = st.sidebar.selectbox(
                "Aluno:",
                ["Todos os alunos"] + nomes_disponiveis,
                key="prof_aluno_sidebar"
            )
        else:
            aluno_selecionado = "Todos os alunos"

        if aluno_selecionado == "Todos os alunos":
            registros_exibidos = regs_na_turma
        else:
            registros_exibidos = [
                r for r in regs_na_turma
                if (r.get("nome") or "Aluno").strip() == aluno_selecionado
            ]

        st.sidebar.caption(f"Atividades encontradas: {len(registros_exibidos)}")

        # Lista compacta na barra lateral para escolher qual atividade ver no centro
        reg_escolhido = None
        if registros_exibidos:
            rotulos_envios = []
            mapa_envios = {}
            for idx_r, reg_item in enumerate(registros_exibidos):
                reacoes_i = reg_item.get("reacoes") or {}
                precisa_i = any("Preciso de ajuda" in str(v) for v in reacoes_i.values())
                pediu_ajuda_i, _ = resumir_uso_ajuda(reg_item)
                data_i = formatar_data_br(reg_item.get("data_atividade", ""))
                nome_i = reg_item.get("nome") or "Aluno"
                turma_i = reg_item.get("turma") or ""
                titulo_i = reg_item.get("titulo") or "Investigação"
                sinal_i = "💡" if pediu_ajuda_i else "✍️"
                sos_i = "🆘 " if precisa_i else ""
                rotulo = f"{sos_i}{nome_i} ({turma_i}) • {data_i} {sinal_i} — {titulo_i} [{idx_r + 1}]"
                rotulos_envios.append(rotulo)
                mapa_envios[rotulo] = reg_item

            rotulo_ativo = st.sidebar.radio(
                "Envio para abrir no centro:",
                rotulos_envios,
                key="prof_envio_ativo_sidebar"
            )
            reg_escolhido = mapa_envios.get(rotulo_ativo)

        # ---------- Configurações gerais e cadastro de perguntas no centro ----------
        with st.expander("⚙️ Controle de ajuda e avaliação para os alunos", expanded=False):
            opcoes_modo_ajuda = [
                "Liberar respostas prontas e IA (estudo)",
                "Liberar só respostas prontas",
                "Bloquear ajuda e IA (avaliação)"
            ]
            idx_atual = opcoes_modo_ajuda.index(modo_ajuda_ativo) if modo_ajuda_ativo in opcoes_modo_ajuda else 0
            novo_modo_ajuda = st.radio(
                "Como deve funcionar a ajuda na Etapa 3?",
                opcoes_modo_ajuda,
                index=idx_atual,
                key="controle_modo_ajuda_radio"
            )
            novo_mostrar_ajuda = st.checkbox(
                "Registrar e exibir na ficha quando o aluno usou ajuda",
                value=mostrar_ajuda_no_resumo,
                key="controle_mostrar_ajuda_check"
            )
            if st.button("💾 Salvar configuração para a turma", key="btn_salvar_cfg_prof", use_container_width=True):
                if save_config_professor(novo_modo_ajuda, novo_mostrar_ajuda, perguntas_professor):
                    st.success("Configuração salva e aplicada para os alunos!")
                    st.rerun()
                else:
                    st.warning("Não foi possível gravar no banco compartilhado; mantido na sessão atual.")

        with st.expander("➕ Adicionar perguntas para os alunos (com ou sem IA)", expanded=False):
            tipo_criacao = st.radio(
                "Como você quer criar a pergunta?",
                ["Sem IA (escrever tudo manualmente)", "Com IA (gerar investigação completa a partir da pergunta)"],
                key="tipo_criacao_pergunta_prof"
            )
            titulo_nova = st.text_input(
                "Pergunta de investigação *",
                placeholder="Ex.: Por que o gelo derrete mais rápido no prato?",
                key="prof_nova_pergunta_titulo"
            )
            emoji_nova = st.text_input("Emoji", value="🔬", max_chars=4, key="prof_nova_pergunta_emoji")

            if tipo_criacao == "Sem IA (escrever tudo manualmente)":
                hip_txt = st.text_area(
                    "Hipóteses (uma por linha)",
                    value="O calor faz o gelo virar água líquida.\nO gelo some sem deixar nada.\nO gelo fica mais frio ainda.",
                    height=100,
                    key="prof_nova_hipoteses"
                )
                mat_txt = st.text_area(
                    "Materiais (um por linha)",
                    value="Cubos de gelo\nDois pratinhos\nUm local iluminado ou morno",
                    height=90,
                    key="prof_nova_materiais"
                )
                passos_txt = st.text_area(
                    "Passo a passo (um por linha)",
                    value="Coloque um cubo de gelo em cada prato.\nDeixe um prato em observação por alguns minutos.\nObserve o que muda no gelo.",
                    height=100,
                    key="prof_nova_passos"
                )
                obs_txt = st.text_area(
                    "Perguntas de observação para a Etapa 3 (uma por linha)",
                    value="O gelo mudou de forma ou de tamanho?\nApareceu água líquida no prato?",
                    height=90,
                    key="prof_nova_observacoes"
                )
                expl_txt = st.text_area(
                    "Explicação científica para a Etapa 4",
                    placeholder="Escreva uma explicação simples para a criança...",
                    height=90,
                    key="prof_nova_explicacao"
                )
                cuid_txt = st.text_input(
                    "Aviso de cuidado",
                    value="Faça a observação com supervisão de um adulto.",
                    key="prof_nova_cuidado"
                )

                if st.button("➕ Salvar pergunta na lista da turma", key="btn_add_pergunta_manual", use_container_width=True):
                    if not titulo_nova.strip():
                        st.error("Digite a pergunta antes de salvar.")
                    else:
                        nova_chave = f"prof_{uuid.uuid4().hex[:8]}"
                        nova_inv = criar_investigacao_manual(
                            titulo_nova,
                            emoji_nova,
                            hip_txt.splitlines(),
                            mat_txt.splitlines(),
                            passos_txt.splitlines(),
                            obs_txt.splitlines(),
                            expl_txt,
                            cuid_txt
                        )
                        atualizadas = dict(perguntas_professor)
                        atualizadas[nova_chave] = nova_inv
                        if save_config_professor(modo_ajuda_ativo, mostrar_ajuda_no_resumo, atualizadas):
                            st.success("Pergunta adicionada para os alunos!")
                            st.rerun()
                        else:
                            st.warning("Salvo na sessão atual; verifique a conexão com o Supabase para compartilhar.")
            else:
                if st.button("✨ Gerar com IA e adicionar para a turma", key="btn_add_pergunta_ia", use_container_width=True):
                    if not titulo_nova.strip():
                        st.error("Digite a pergunta antes de pedir para a IA.")
                    else:
                        with st.spinner("🤖 Montando a investigação com a IA..."):
                            dados_gerados, erro_geracao = gerar_investigacao_ia(titulo_nova.strip())
                        if erro_geracao:
                            st.warning(erro_geracao)
                        else:
                            if emoji_nova.strip():
                                dados_gerados["emoji"] = emoji_nova.strip()
                            nova_chave = f"prof_ia_{uuid.uuid4().hex[:8]}"
                            atualizadas = dict(perguntas_professor)
                            atualizadas[nova_chave] = dados_gerados
                            if save_config_professor(modo_ajuda_ativo, mostrar_ajuda_no_resumo, atualizadas):
                                st.success("Investigação gerada pela IA e adicionada para os alunos!")
                                st.rerun()
                            else:
                                st.warning("Gerada na sessão atual; verifique a conexão com o Supabase para compartilhar.")

            if perguntas_professor:
                st.divider()
                st.markdown("**Perguntas adicionadas pelo professor:**")
                for p_id, p_obj in list(perguntas_professor.items()):
                    c_p1, c_p2 = st.columns([4, 1])
                    with c_p1:
                        st.write(f'{p_obj.get("emoji", "🔬")} {p_obj.get("titulo", "")}')
                    with c_p2:
                        if st.button("🗑️", key=f"del_perg_{p_id}", help="Remover pergunta"):
                            atualizadas = dict(perguntas_professor)
                            atualizadas.pop(p_id, None)
                            save_config_professor(modo_ajuda_ativo, mostrar_ajuda_no_resumo, atualizadas)
                            st.rerun()

        # ---------- Apenas o envio selecionado aparece no centro ----------
        st.divider()
        if not registros:
            st.info("Ainda não há atividades enviadas.")
        elif not reg_escolhido:
            st.info("👈 Selecione uma turma e um aluno na barra lateral para ver a atividade.")
        else:
            reacoes = reg_escolhido.get("reacoes") or {}
            precisa = any("Preciso de ajuda" in str(v) for v in reacoes.values())
            pediu_ajuda_reg, texto_ajuda_reg = resumir_uso_ajuda(reg_escolhido)
            data_br = formatar_data_br(reg_escolhido.get("data_atividade", ""))

            st.subheader(f'{reg_escolhido.get("nome", "Aluno")} • Turma {reg_escolhido.get("turma", "")} • {data_br}')
            if precisa:
                st.error("Este aluno marcou 'Preciso de ajuda' em pelo menos uma etapa.")
            if pediu_ajuda_reg:
                st.info(f"🧭 Uso de ajuda: {texto_ajuda_reg}")
            else:
                st.success("✍️ Respostas enviadas sem uso de frase pronta ou IA.")

            exibir_resumo_bonito(reg_escolhido, mostrar_registro_ajuda=True)

            html_prof = montar_html_resumo(reg_escolhido)
            nome_arq = re.sub(r"[^a-zA-Z0-9_-]+", "_", (reg_escolhido.get("nome") or "aluno").strip().lower())
            st.download_button(
                "🖨️ Baixar ficha para imprimir (HTML)",
                data=html_prof.encode("utf-8"),
                file_name=f"ficha_{nome_arq}.html",
                mime="text/html",
                key=f"baixar_prof_{reg_escolhido.get('id')}",
                use_container_width=True
            )

            feedback = st.text_area(
                "Enviar retorno em texto",
                value=reg_escolhido.get("feedback_professor") or "",
                key=f"feedback_{reg_escolhido.get('id')}"
            )
            missao = st.text_area(
                "Liberar missão extra",
                value=reg_escolhido.get("missao_extra") or "",
                key=f"missao_{reg_escolhido.get('id')}",
                placeholder="Ex.: O que aconteceria se colocássemos menos açúcar?"
            )
            if st.button("Enviar retorno e missão", key=f"enviar_{reg_escolhido.get('id')}", use_container_width=True):
                if update_record(reg_escolhido.get("id"), {
                    "feedback_professor": feedback,
                    "missao_extra": missao,
                    "atualizado_em": datetime.now().isoformat(timespec="seconds")
                }):
                    st.success("Retorno atualizado.")
                    st.rerun()

            st.caption("Use a barra lateral para trocar de turma, aluno ou envio. Atualize a página para buscar novos envios.")
    elif senha:
        st.error("Senha incorreta.")

st.divider()
st.caption("Cientista de Bolso | Aprender Ciências investigando.")
