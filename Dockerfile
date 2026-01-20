# Usamos uma versão explícita do Alpine (3.19) para alinhar com os pacotes que vamos instalar
FROM python:3.11-alpine3.19

USER root

# 1. Instala Node.js, Chromium e dependências do sistema
# Como a imagem base já é 3.19, não precisamos forçar repositórios, usamos os nativos
RUN apk update && apk add --no-cache \
    nodejs \
    npm \
    chromium \
    chromium-chromedriver \
    bash \
    tini \
    build-base \
    libffi-dev \
    linux-headers

# 2. Instala o N8N globalmente
# --omit=optional evita compilar módulos nativos pesados que podem falhar
RUN npm install -g n8n@1.77.0 --omit=optional
# 3. Instala suas bibliotecas Python
# A opção --break-system-packages é necessária em versões novas do Python
RUN pip install --no-cache-dir pandas selenium requests --break-system-packages

# 4. Variáveis de Ambiente
ENV CHROME_BIN=/usr/bin/chromium-browser \
    CHROME_PATH=/usr/lib/chromium/ \
    GENERIC_TIMEZONE=America/Sao_Paulo \
    TZ=America/Sao_Paulo \
    N8N_PORT=5678

# 5. Cria o usuário 'node'
RUN addgroup -g 1000 node && \
    adduser -u 1000 -G node -s /bin/sh -D node && \
    mkdir -p /home/node/.n8n && \
    chown -R node:node /home/node

USER node
WORKDIR /home/node

# 6. Inicialização segura
ENTRYPOINT ["/sbin/tini", "--"]
CMD ["n8n"]