//importando bibliotecas
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <dirent.h>

//OBS!!! algumas palavras estão sem acento para evitar que alguns caracteres não apareceçam no terminal de forma indesejada

//define um valor maximo para os arquivos/relatorio, caminho(local onde a pasta de relatorios está), e nome do arquivo.
#define MAX_ARQUIVOS 100
#define MAX_CAMINHO 512
#define MAX_NOME_ARQ 128

//constante que define o local da pasta de relatorios
const char* CAMINHO_RELATORIOS = "C:/relatorios";

// Funcao para ler e exibir o conteudo de um arquivo .txt
void ler_arquivo_txt(const char *caminho) {
    FILE *arquivo = fopen(caminho, "r");

    if (arquivo == NULL) {
        printf("Erro ao abrir o arquivo: %s\n", caminho);
        return;
    }

    printf("\nLendo conteudo do arquivo: %s\n\n", caminho);

    char linha[1024];
    int conteudo_lido = 0;

    while (fgets(linha, sizeof(linha), arquivo)) {
        printf("%s", linha);
        conteudo_lido = 1;
    }

    if (!conteudo_lido) {
        printf("(Arquivo vazio ou ilegive)\n");
    }

    fclose(arquivo);
    printf("\nLeitura concluida.\n\n");
}

// Funcao para listar arquivos .txt do diretorio
int listar_relatorios(char arquivos[][MAX_CAMINHO], char nomes[][MAX_NOME_ARQ]) {
    DIR *dir;
    struct dirent *entrada;
    int count = 0;

    dir = opendir(CAMINHO_RELATORIOS);
    if (dir == NULL) {
        printf("Nao foi possivel abrir o diretorio: %s\n", CAMINHO_RELATORIOS);
        return 0;
    }

    while ((entrada = readdir(dir)) != NULL && count < MAX_ARQUIVOS) {
        if (strcmp(entrada->d_name, ".") == 0 || strcmp(entrada->d_name, "..") == 0)
            continue;

        if (strstr(entrada->d_name, ".txt") != NULL) {
            snprintf(arquivos[count], MAX_CAMINHO, "%s/%s", CAMINHO_RELATORIOS, entrada->d_name);
            strncpy(nomes[count], entrada->d_name, MAX_NOME_ARQ - 1);
            nomes[count][MAX_NOME_ARQ - 1] = '\0';
            count++;
        }
    }

    closedir(dir);
    return count;
}

int main() {
    char arquivos[MAX_ARQUIVOS][MAX_CAMINHO];
    char nomesArquivos[MAX_ARQUIVOS][MAX_NOME_ARQ];
    int total = listar_relatorios(arquivos, nomesArquivos);

    if (total == 0) {
        printf("Nenhum relatorio encontrado na pasta '%s'.\n", CAMINHO_RELATORIOS);
        return 0;
    }

    int continuar = 1;
    char entrada[10];

    const char *art[] = {
        "                                                                                   ",
        "8888888b.          888          888                    d8b                        ",
        "888   Y88b         888          888                    Y8P                        ",
        "888    888         888          888                                                ",
        "888   d88P .d88b.  888  8888b.  888888 .d88b.  888d888 888  .d88b.  .d8888b       ",
        "8888888P\" d8P  Y8b 888     \"88b 888   d88\"\"88b 888P\"   888 d88\"\"88b 88K           ",
        "888 T88b  88888888 888 .d888888 888   888  888 888     888 888  888 \"Y8888b.      ",
        "888  T88b Y8b.     888 888  888 Y88b. Y88..88P 888     888 Y88..88P      X88      ",
        "888   T88b \"Y8888  888 \"Y888888  \"Y888 \"Y88P\"  888     888  \"Y88P\"   88888P'      ",
        "                                                                                   ",
        NULL
    };

    for (int i = 0; art[i] != NULL; ++i) {
        puts(art[i]);
    }

    while (continuar) {
        printf("\033[1;32m==========================================\033[0m");
        printf("\n\033[1;32m=====\033[0m MENU DE RELATORIOS DISPONIVEIS \033[1;32m=====\033[0m\n");
        printf("\033[1;32m==========================================\033[0m\n");
        for (int i = 0; i < total; i++) {
            printf("\n%d - %s\n", i + 1, nomesArquivos[i]);
        }
    
        printf("\nDigite o numero do relatorio que deseja visualizar:");
        printf("\n\033[1;32m==============================================\033[1;32m=====\033[0m\n");
        if (!fgets(entrada, sizeof(entrada), stdin)) {
            printf("Erro de entrada.\n");
            continue;
        }

        int escolha = strtol(entrada, NULL, 10);

        if (escolha < 1 || escolha > total) {
            printf("Opcao invalida.\n");
            continue;
        }

        ler_arquivo_txt(arquivos[escolha - 1]);

        // Loop ate o usuario digitar uma opcao valida
        while (1) {
            printf("\nDeseja visualizar outro relatorio? (s/n): ");
            if (!fgets(entrada, sizeof(entrada), stdin)) {
                printf("Erro na entrada. Tente novamente.\n");
                continue;
            }

            // Remove quebra de linha
            entrada[strcspn(entrada, "\n")] = '\0';

            if (entrada[0] == 's' || entrada[0] == 'S') {
                continuar = 1;
                break; // volta ao menu
            } else if (entrada[0] == 'n' || entrada[0] == 'N') {
                continuar = 0;
                break; // sai do loop principal
            } else {
                printf("Opcao invalida. Por favor, digite apenas 's' para sim ou 'n' para nao.\n");
            }
        }
    }

    // Fora do loop principal: o programa encerra corretamente aqui
    printf("\nEncerrando o programa. Ate logo!\n");
    return 0;
}