# Leão de Chácara API (Anti-Rabbit Hole)

> "O segurança linha-dura que protege o teu foco e manda os pensamentos intrusivos irem pastar."

[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com/)
[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Gemini AI](https://img.shields.io/badge/Gemini_2.0_Flash-8E75B2?style=for-the-badge&logo=google&logoColor=white)](https://aistudio.google.com/)

## Qual é o B.O. que isso resolve?

Quem tem TDAH sabe que o maior inimigo da produtividade não é a falta de capacidade técnica, é a **Toca do Coelho (Rabbit Hole)**. Você está lá, focado na linha 42 de um *service* complexo, e do nada o cérebro manda: *"Piá, como será que os astronautas lavam o cabelo no espaço?"*. Se você abrir uma aba nova pra pesquisar, adeus tarde de trabalho.

A **Leão de Chácara API** atua como uma amiga extremamente sensata. Toda vez que um pensamento intrusivo bater, você manda ele pra API. A Inteligência Artificial (Gemini) vai julgar, em tempo real, se essa curiosidade tem a ver com a tua meta oficial de trabalho. 

Se não tiver, o leão de chácara:
1. **Nega o passe** com uma bela bronca em sotaque paranaense.
2. **Tranca o pensamento no `cofre.json`** para você ler no sábado de manhã, aliviando a ansiedade de esquecer a ideia genial.



## Como funciona? (Endpoints)

A API possui um endpoint principal de julgamento:

### `POST /julgar`

**O que você envia (Payload):**
```json
{
  "meta_oficial": "Criando a lógica de autenticação com JWT",
  "curiosidade_intrusiva": "Por que a fita isolante é preta?"
}
```

**O que o Segurança te responde:**

```json
{
  "liberado": false,
  "veredicto": "Capaz, guria! O mundo não vai acabar se você não souber da fita isolante agora. Sossega o facho e volta pro código!",
  "status_cofre": "Trancado no cofre.json. Abertura: Sábado às 10:00"
}
```

## Conscientização, Estigma e Apoio Profissional

> Promover a conscientização sobre a neurodivergência vai muito além de falar sobre inclusão superficial; trata-se de combater de frente o preconceito e a estigmatização diária que insistem em tratar o diferente como "quebrado". É sobre validar a forma única como cada mente processa o mundo.
> 
> Mas essa conscientização, sozinha, é apenas metade do caminho. É vital normalizar e incentivar o acesso ao apoio profissional especializado. Contar com profissionais que compreendam de verdade o funcionamento neuroatípico é o que transforma a exaustão em estratégia e autoconhecimento. 
> 
> Buscar essa rede de apoio não é um sinal de fraqueza, nem motivo para vergonha diante do estigma social, mas sim o ponto de virada essencial para desmistificar diagnósticos, conquistar qualidade de vida e, finalmente, parar de tentar se encaixar em moldes que nunca foram feitos para nós.