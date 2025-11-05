# Dockerfile

# 1. Imagem Base
# Usamos a imagem oficial do Playwright para Python.
# Ela já inclui todas as dependências de sistema e os binários dos navegadores.
FROM mcr.microsoft.com/playwright/python:v1.44.0

# 2. Define o diretório de trabalho dentro do container
WORKDIR /app

# 3. Copia os arquivos de dependência
COPY requirements.txt .

# 4. Instala as dependências Python
# (O Playwright já vem, mas isso é útil se você adicionar outras libs)
RUN pip install -r requirements.txt

# 5. Instala os navegadores (embora a imagem base já deva tê-los,
# esta é uma garantia de que estão instalados corretamente)
RUN playwright install --with-deps

# 6. Copia o script principal para o container
COPY main.py .

# 7. Comando padrão para executar quando o container iniciar
CMD ["python", "main.py"]