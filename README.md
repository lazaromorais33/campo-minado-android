# Campo Minado — Projeto Android

Projeto HTML empacotado para Android com Capacitor 6, ícone oficial realista e geração automática de APK pelo GitHub Actions.

## Estrutura

- `www/index.html` — jogo Campo Minado original
- `assets/icon.png` — arte do ícone oficial do APK
- `scripts/generate-icons.py` — gera ícones Android em várias densidades e ícone adaptativo
- `.github/workflows/android-release.yml` — compila o APK e publica uma Release quando uma tag `v*` é enviada

## Como usar no GitHub pelo celular

1. Baixe e extraia este ZIP.
2. Abra seu repositório no GitHub pelo navegador.
3. Entre em **Code** e escolha **Add file → Upload files**.
4. Envie os arquivos e pastas que estão dentro de `Campo-Minado-Android-Completo`, mantendo a estrutura de pastas.
5. Confirme em **Commit changes**.
6. Entre em **Actions**, abra **Gerar APK Android** e toque em **Run workflow**.
7. Quando terminar com marca verde, abra a execução e baixe o arquivo `Campo-Minado-APK` em **Artifacts**.

## Criar uma Release

Depois de enviar o projeto, crie uma tag no GitHub com nome como `v1.0.0`. O workflow compila o APK e anexa o arquivo à Release correspondente.

## Observações

- O APK gerado pelo workflow é um APK de depuração (`app-debug.apk`), adequado para instalação e testes.
- O ícone aparece como ícone do aplicativo Android, não dentro da tela do jogo.
- O `applicationId` é `br.com.campominado.app`. Para atualizar uma instalação existente, mantenha esse identificador e assine versões distribuídas com a mesma chave.
- A compilação é executada pelo GitHub Actions; este pacote ainda não é um APK compilado.
