# -*- coding: utf-8 -*-
"""Launcher texts in Spanish, Chinese (Simplified), Korean and Russian, looked up by the
Portuguese text (sotc_launcher_win._); a missing entry falls back to English. Regenerate the
key list with tools/launcher_i18n_extract.py after changing texts."""

TRANSLATIONS = {
    'es': {
        "Espaço / Space": "✕",
        "1 / 3": "L1 / R1",
        "R / F": "L2 / R2",
        "Z / C": "L3 / R3",
        "Andar para frente": "Avanzar",
        "Andar para trás": "Retroceder",
        "Andar para a esquerda": "Moverse a la izquierda",
        "Andar para a direita": "Moverse a la derecha",
        "Câmera para cima": "Cámara arriba",
        "Câmera para baixo": "Cámara abajo",
        "Câmera para a esquerda": "Cámara a la izquierda",
        "Câmera para a direita": "Cámara a la derecha",
        "Touchpad (esquerda)": "Panel táctil (izquierda)",
        "Touchpad (direita)": "Panel táctil (derecha)",
        "Direcional ↑": "Cruceta ↑",
        "Direcional ↓": "Cruceta ↓",
        "Direcional ←": "Cruceta ←",
        "Direcional →": "Cruceta →",
        "Automático (ligado em NVIDIA)": "Automático (activado con NVIDIA)",
        "Ligado em qualquer placa (AMD/Intel: experimental)": "Activado con cualquier tarjeta (AMD/Intel: experimental)",
        "Vinheta (cantos escurecidos)": "Viñeta (esquinas oscurecidas)",
        "Névoa atmosférica": "Niebla atmosférica",
        "Oclusão ambiente (SSAO)": "Oclusión ambiental (SSAO)",
        "FSR 1 (AMD, qualquer placa)": "FSR 1 (AMD, cualquier GPU)",
        "Bilinear (simples)": "Bilineal (simple)",
        "Automática (DLSS-G ou FSR 3, experimental)": "Automática (DLSS-G o FSR 3, experimental)",
        "AMD FSR 3 (qualquer placa)": "AMD FSR 3 (cualquier GPU)",
        "Média (padrão)": "Media (predeterminada)",
        "0,5 (lenta)": "0,5 (lenta)",
        "1,0 (padrão)": "1,0 (predeterminada)",
        "2,0 (rápida)": "2,0 (rápida)",
        "Mailbox (baixa latência, sem cortes)": "Mailbox (baja latencia, sin tearing)",
        "Immediate (pode cortar a imagem)": "Immediate (con tearing)",
        "Automático (o do jogo)": "Automático (el del juego)",
        "Português (Portugal)": "Portugués (Portugal)",
        "Português (Brasil)": "Portugués (Brasil)",
        "Alemão": "Alemán",
        "Precisas (padrão; o jogo precisa)": "Precisas (predeterminado; el juego las necesita)",
        "Relaxadas (pode travar)": "Relajadas (puede colgarse)",
        "Automático": "Automático",
        "analógico esquerdo": "stick izquierdo",
        "analógico direito (câmera)": "stick derecho (cámara)",
        "touchpad (esquerda / direita)": "panel táctil (izquierda / derecha)",
        "• Verificando a placa de vídeo…": "• Comprobando la tarjeta gráfica…",
        "• Placa de vídeo: não verificada": "• Tarjeta gráfica: sin comprobar",
        "Saída": "Salida",
        "Upscaler": "Escalado",
        "Geração de quadros": "Generación de fotogramas",
        "FPS desbloqueados (F7 no jogo)": "FPS sin límite (F7 en el juego)",
        "Texturas nítidas (filtro 16x)": "Texturas nítidas (filtrado 16x)",
        "Tela cheia": "Pantalla completa",
        "Pasta do jogo não escolhida": "Carpeta del juego sin definir",
        "Jogo e saves": "Juego y partidas",
        "O seu dump do jogo, os módulos de som do seu console e a pasta dos saves.": "Tu copia del juego, los módulos de sonido de tu consola y la carpeta de partidas.",
        "Biblioteca de jogos": "Biblioteca de juegos",
        "Como no shadPS4: adicione as pastas onde ficam os seus jogos e escolha o Shadow of the Colossus na lista (duplo clique).": "Como en shadPS4: añade las carpetas que contienen tus juegos y elige Shadow of the Colossus en la lista (doble clic).",
        "Jogo": "Juego",
        "Pasta do jogo": "Carpeta del juego",
        "Pasta com eboot.bin": "Carpeta con eboot.bin",
        "O dump CUSA08809 (versão europeia 1.01) ou CUSA08034 (versão americana 1.00), com eboot.bin, sce_module e sce_sys.": "La copia de CUSA08809 (versión EU 1.01) o de CUSA08034 (versión US 1.00) con eboot.bin, sce_module y sce_sys.",
        "Som": "Sonido",
        "Módulos de som": "Módulos de sonido",
        "Pasta com libSceNgs2.sprx e libSceUlt.sprx": "Carpeta con libSceNgs2.sprx y libSceUlt.sprx",
        "libSceNgs2.sprx e libSceUlt.sprx do SEU console, decriptados. O lançador procura sozinho num shadPS4 instalado no PC (user/sys_modules) e copia para a pasta de dados do port. São firmware da Sony e nunca vêm com o port. Sem eles o jogo roda sem som.": "libSceNgs2.sprx y libSceUlt.sprx de TU consola, descifrados. El lanzador los busca en un shadPS4 instalado en este PC (user/sys_modules) y los copia a la carpeta de datos del port. Son firmware de Sony y nunca vienen con el port. Sin ellos el juego no tiene sonido.",
        "DLC": "DLC",
        "Pasta de DLC": "Carpeta de DLC",
        "Pasta com as DLCs do jogo": "Carpeta con los DLC del juego",
        "Como no shadPS4: uma pasta com uma subpasta por DLC (cada uma com sce_sys/param.sfo), ou a pasta addcont do shadPS4 (que tem a subpasta CUSA08809 ou CUSA08034). Só valem as DLCs da região do jogo. Vazio = sem DLC.": "Como en shadPS4: una carpeta con una subcarpeta por DLC (cada una con sce_sys/param.sfo), o la carpeta addcont de shadPS4 (que contiene la subcarpeta CUSA08809 o CUSA08034). Solo valen los DLC de la región del juego. Vacío = sin DLC.",
        "Saves": "Partidas",
        "Pasta de dados": "Carpeta de datos",
        "Pasta dos saves": "Carpeta de partidas",
        "Saves, cache de shaders e capturas. Vazio = a pasta user ao lado do port.": "Partidas, caché de shaders y capturas. Vacío = la carpeta user junto al port.",
        "Sistema": "Sistema",
        "Idioma do sistema": "Idioma del sistema",
        "O idioma que o jogo vê no \"console\".": "El idioma que el juego ve en la \"consola\".",
        "Nome do jogador": "Nombre del jugador",
        "Imagem e FPS": "Pantalla y FPS",
        "Os modos vêm do fork shadPS4 SotC e valem para as versões EU 1.01 e US 1.00.": "Los modos vienen del fork de shadPS4 para SotC y se aplican a las versiones EU 1.01 y US 1.00.",
        "Modos": "Modos",
        "Texturas nítidas (filtro anisotrópico 16x)": "Texturas nítidas (filtrado anisotrópico 16x)",
        "Chão, grama e rochas ficam nítidos à distância, quase sem custo.": "El suelo, la hierba y las rocas se ven nítidos a distancia, casi sin coste.",
        "Começa sem o limite de 30 FPS do jogo (40 a 60 FPS conforme a região, num processador rápido). No jogo, F7 liga e desliga o limite a qualquer momento.": "Empieza sin el límite de 30 FPS del juego (40 a 60 FPS según la zona, con un procesador rápido). En el juego, F7 activa y desactiva el límite en cualquier momento.",
        "Uma imagem gerada entre duas do jogo: com 30 FPS (limite ligado) a tela mostra 60. DLSS-G: NVIDIA RTX 40/50. FSR 3: qualquer placa (RTX 20/30, AMD, Intel). Automática: DLSS-G se a placa tiver, senão FSR 3. Experimental: só faz diferença com o modo 60 FPS desligado, e a barra de vida e de stamina pode tremer (a imagem gerada inclui a interface). No jogo, F8 troca o modo (desligada, DLSS-G, FSR 3). Melhor com a tela a 60 ou 120 Hz, ou G-SYNC/FreeSync.": "Un fotograma generado entre dos del juego: a 30 FPS (con límite) la pantalla muestra 60. DLSS-G: NVIDIA RTX 40/50. FSR 3: cualquier GPU (RTX 20/30, AMD, Intel). Automática: DLSS-G si la tarjeta lo tiene, si no FSR 3. Experimental: solo se nota con el modo 60 FPS desactivado, y las barras de vida y resistencia pueden temblar (el fotograma generado incluye la interfaz). En el juego, F8 cambia el modo (desactivada, DLSS-G, FSR 3). Mejor con la pantalla a 60 o 120 Hz, o G-SYNC/FreeSync.",
        "Resolução": "Resolución",
        "O jogo renderiza em 1080p, como no PS4; a imagem é ampliada ou reduzida para a saída. Num monitor menor que a saída, a janela cabe na tela e a tela cheia usa o monitor todo.": "El juego renderiza a 1080p, como en PS4; la imagen se escala a la salida. En un monitor más pequeño que la salida, la ventana cabe en la pantalla y la pantalla completa usa todo el monitor.",
        "FSR 1 amplia com bordas nítidas (acima de 1080p).": "FSR 1 escala con bordes nítidos (por encima de 1080p).",
        "Nitidez (RCAS)": "Nitidez (RCAS)",
        "Modo PS4 Pro": "Modo PS4 Pro",
        "Apresentar-se como PS4 Pro": "Presentarse como PS4 Pro",
        "O jogo passa a oferecer, no menu Opções > Apresentação, o Modo Grafismo do PS4 Pro: Cinematográfico (1440p, mais detalhe) ou Desempenho. Mais pesado: no campo aberto mediu ~25 FPS contra ~38 no modo normal.": "El juego ofrece entonces, en Opciones > Presentación, el modo gráfico de PS4 Pro: Cinemático (1440p, más detalle) o Rendimiento. Más pesado: ~25 FPS en el mundo abierto frente a ~38 normalmente.",
        "Desempenho": "Rendimiento",
        "Culling sem a GPU (recomendado)": "Culling sin la GPU (recomendado)",
        "Desliga o culling de índices feito na GPU (técnica do Pink-shadPS4): mesma imagem e bem menos esperas pela GPU. No santuário: ~22 → ~28 FPS.": "Desactiva el culling por index buffer en la GPU (Pink-shadPS4): misma imagen, muchas menos esperas de la GPU. Santuario: ~22 → ~28 FPS.",
        "Comandos Vulkan em thread própria (recomendado)": "Comandos Vulkan en su propio hilo (recomendado)",
        "Grava e envia os comandos da GPU em outra thread (cp_record_thread do Pink-shadPS4). Ponte do cânion no demo: ~24 → ~28 FPS. Desligue se notar travamentos.": "Graba y envía los comandos de la GPU en otro hilo (cp_record_thread de Pink-shadPS4). Puente del cañón en la demo: ~24 → ~28 FPS. Desactívalo si el juego se cuelga.",
        "Reflexos completos da água (acesso direto à memória)": "Reflejos completos del agua (acceso directo a memoria)",
        "Deixa os shaders lerem tabelas da memória do jogo direto (como o Pink-shadPS4): o lago ondula e reflete até longe. Desligado ganha ~10% de FPS, mas a água longe fica mais lisa. Ao trocar, os shaders são compilados de novo na primeira vez.": "Permite que los shaders lean tablas directamente de la memoria del juego (como Pink-shadPS4): el lago ondula y refleja a lo lejos. Desactivado gana ~10 % de FPS, pero el agua lejana queda más plana. Tras un cambio, los shaders se compilan de nuevo la primera vez.",
        "Envio de trabalho à GPU": "Envío de trabajo a la GPU",
        "Manda trabalho à GPU a cada 0,5 ms e lê resultados por um atalho (técnicas do Pink-shadPS4). Medido em NVIDIA (+10–15%); em AMD/Intel use \"Ligado\" para testar e volte para \"Automático\" se a tela ficar preta.": "Envía trabajo a la GPU cada 0,5 ms y lee resultados por un atajo (técnicas de Pink-shadPS4). Medido en NVIDIA (+10–15 %); en AMD/Intel elige \"Activado\" para probarlo y vuelve a \"Automático\" si la pantalla se pone negra.",
        "Efeitos": "Efectos",
        "O motion blur, o brilho e os filtros ficam no menu do próprio jogo (Opções > Apresentação).": "El desenfoque de movimiento, el brillo y los filtros están en el menú del propio juego (Opciones > Presentación).",
        "Tela": "Pantalla",
        "Apresentação": "Presentación",
        "Controles": "Controles",
        "Um controle (DualShock 4, DualSense, Xbox…) é usado automaticamente.": "Se usa un mando (DualShock 4, DualSense, Xbox…) automáticamente.",
        "Controle": "Mando",
        "Controle preferido": "Mando preferido",
        "Nome (ou parte) do controle a usar quando houver vários; vazio = o primeiro.": "Nombre (o parte) del mando a usar cuando hay varios conectados; vacío = el primero.",
        "Mouse": "Ratón",
        "Câmera no mouse": "Cámara con ratón",
        "Clique na janela do jogo para capturar o mouse; Esc solta. Botão esquerdo = R1 (agarrar), direito = □ (atacar), meio = L1. Remapeie com mouse.<entrada>= no sotc.ini.": "Haz clic en la ventana del juego para capturar el ratón; Esc lo suelta. Botón izquierdo = R1 (agarrar), derecho = □ (atacar), central = L1. Reasigna con mouse.<input>= en sotc.ini.",
        "Sensibilidade": "Sensibilidad",
        "Inverter o eixo vertical": "Invertir el eje vertical",
        "Teclado (funciona junto com o controle)": "Teclado (funciona junto con un mando)",
        "Clique na tecla de uma ação e aperte a nova tecla (Esc cancela). Vale na próxima vez que o jogo abrir.": "Haz clic en la tecla de una acción y pulsa la nueva tecla (Esc cancela). Se aplica la próxima vez que se inicie el juego.",
        "O controle também pode ser remapeado no sotc.ini, por exemplo pad.circle=b (nomes de botão do SDL).": "El mando también se puede reasignar en sotc.ini, p. ej. pad.circle=b (nombres de botones de SDL).",
        "Nova tecla": "Nueva tecla",
        "Avançado": "Avanzado",
        "Opções do lançador e diagnóstico.": "Opciones del lanzador y diagnóstico.",
        "Lançador": "Lanzador",
        "Idioma do lançador": "Idioma del lanzador",
        "Vale na próxima vez que o lançador abrir.": "Se aplica cuando el lanzador se vuelve a abrir.",
        "Fechar o lançador quando o jogo abrir": "Cerrar el lanzador al iniciar el juego",
        "Diagnóstico": "Diagnóstico",
        "FPS no registro (a cada 5 s)": "FPS en el registro (cada 5 s)",
        "Leituras da GPU": "Lecturas de la GPU",
        "Cvars do motor": "Cvars del motor",
        "Avançado: NOME=valor separados por espaço, acrescentados à linha de comando do jogo.": "Avanzado: NOMBRE=valor separados por espacios, añadidos a la línea de comandos del juego.",
        "Variáveis extras": "Variables extra",
        "Pares NOME=valor separados por espaço (veja o README).": "Pares NOMBRE=valor separados por espacios (ver el README).",
        "✗ Não há eboot.bin na pasta do jogo (Jogo e saves)": "✗ No hay eboot.bin en la carpeta del juego (Juego y partidas)",
        "✓ Módulos de som encontrados": "✓ Módulos de sonido encontrados",
        "⚠ Sem os módulos de som do seu console: o jogo fica mudo (Jogo e saves)": "⚠ Sin módulos de sonido de tu consola: el juego no tiene sonido (Juego y partidas)",
        "• Sem DLC": "• Sin DLC",
        "Cache de shaders limpo. A próxima partida engasga alguns minutos enquanto ele é refeito.": "Caché de shaders borrada. El próximo inicio irá a tirones unos minutos mientras se reconstruye.",
        "Jogar": "Jugar",
        "Registro do jogo": "Registro del juego",
        "Configurar de novo": "Configurar de nuevo",
        "JOGAR": "JUGAR",
        "Parar": "Detener",
        "Versão": "Versión",
        "Pasta": "Carpeta",
        "Esc cancela": "Esc cancela",
        "FPS desbloqueados": "FPS sin límite",
        "30 FPS (como no PS4)": "30 FPS (como en PS4)",
        "AF 16x": "AF 16x",
        "tela cheia": "pantalla completa",
        "janela": "ventana",
        "Pasta savedata/{} do shadPS4": "la carpeta savedata/{} de shadPS4",
        "Escolher a pasta do jogo…": "Elige la carpeta del juego…",
        "Pasta do jogo Shadow of the Colossus": "Carpeta del juego Shadow of the Colossus",
        "Configurando…": "Configurando…",
        "Trocar a pasta do jogo…": "Cambiar la carpeta del juego…",
        "Som pronto.": "Sonido listo.",
        "Pasta com os seus jogos de PS4": "Carpeta con tus juegos de PS4",
        "Procurando o jogo, os módulos de som e os saves neste PC…": "Buscando el juego, los módulos de sonido y las partidas en este PC…",
        "Nada novo encontrado.": "No se encontró nada nuevo.",
        "Escolha a pasta do jogo com eboot.bin (CUSA08809 ou CUSA08034).": "Elige la carpeta del juego con eboot.bin (CUSA08809 o CUSA08034).",
        "Preparando o jogo; ele abre na própria janela…": "Preparando el juego; se abre en su propia ventana…",
        "Atalho criado na área de trabalho.": "Acceso directo creado en el escritorio.",
        "Escolha a pasta do jogo (Jogo e saves)": "Elige la carpeta de tu juego (Juego y partidas)",
        "{} · versão do jogo {}": "{} · versión del juego {}",
        "✓ Saves em {}": "✓ Partidas en {}",
        "• Ainda sem saves: o jogo cria em {}": "• Aún no hay partidas: el juego las crea en {}",
        "✓ DLC: {} instalada(s)": "✓ DLC: {} instalados",
        "✗ Nenhuma placa com Vulkan 1.3 (atualize o driver)": "✗ No se encontró una tarjeta gráfica con Vulkan 1.3 (actualiza el controlador)",
        "Save importado para {}.": "Partida importada a {}.",
        "Procurando o jogo neste PC…": "Buscando el juego en este PC…",
        "Atualização: nenhuma pasta -UPDATE ou -patch": "Actualización: no hay carpeta -UPDATE ni -patch",
        "DLC: nenhuma encontrada na pasta do jogo": "DLC: no se encontró ninguno en la carpeta del juego",
        "Som: pronto": "Sonido: listo",
        "Som: módulos não encontrados — o jogo roda mudo": "Sonido: módulos no encontrados — el juego funciona sin sonido",
        "Essa pasta não tem libSceNgs2.sprx e libSceUlt.sprx.": "Esa carpeta no tiene libSceNgs2.sprx y libSceUlt.sprx.",
        "save importado": "partida importada",
        "Configurado automaticamente: {}": "Configurado automáticamente: {}",
        "Procurar…": "Examinar…",
        "Abrir": "Abrir",
        "Verificação": "Comprobación",
        "Ajustes rápidos": "Ajustes rápidos",
        "Usar este jogo": "Usar este juego",
        "Adicionar pasta de jogos…": "Añadir una carpeta de juegos…",
        "Remover pasta": "Quitar carpeta",
        "Procurar no PC": "Buscar en este PC",
        "Importar save do shadPS4…": "Importar una partida de shadPS4…",
        "Copia a pasta savedata/CUSA08809 (ou CUSA08034) do shadPS4 para cá.": "Copia aquí la carpeta savedata/CUSA08809 (o CUSA08034) de shadPS4.",
        "Restaurar as teclas padrão": "Restaurar las teclas predeterminadas",
        "Atalho na área de trabalho": "Acceso directo en el escritorio",
        "Pasta do port": "Carpeta del port",
        "Limpar cache de shaders": "Borrar la caché de shaders",
        "Registro": "Registro",
        "Copiar": "Copiar",
        "Limpar": "Limpiar",
        "✓ {} versão {}: todos os modos disponíveis": "✓ {} versión {}: todos los modos disponibles",
        "⚠ {} versão {}: o port foi feito para {}; os modos não se aplicam": "⚠ {} versión {}: el port está hecho para {}; los modos no se aplican",
        "Escolha primeiro a pasta do jogo.": "Elige primero la carpeta del juego.",
        "✓ Placa de vídeo: {}": "✓ Tarjeta gráfica: {}",
        "Bem-vindo. Só falta dizer onde está o jogo.": "Bienvenido. Solo dinos dónde está el juego.",
        "A pasta principal do jogo, como no shadPS4: as subpastas do jogo (CUSA08809 ou CUSA08034), da atualização (-UPDATE/-patch) e das DLCs são encontradas sozinhas.": "La carpeta principal del juego, como en shadPS4: las subcarpetas del juego (CUSA08809 o CUSA08034), la actualización (-UPDATE/-patch) y los DLC se encuentran solas.",
        "Encontrado: {}   —   clique aqui para usar": "Encontrado: {}   —   haz clic aquí para usarlo",
        "Não achei o jogo (eboot.bin do CUSA08809 ou CUSA08034) em\n{}\n\nEscolha a pasta do seu dump.": "El juego (eboot.bin de CUSA08809 o CUSA08034) no está en\n{}\n\nElige la carpeta de tu copia.",
        "  (copiado do shadPS4)": "  (copiado de shadPS4)",
        "Começar": "Inicio",
        "Pastas da biblioteca: {}": "Carpetas de la biblioteca: {}",
        "nenhuma ainda": "ninguna todavía",
        "Tirar {} da biblioteca? (nada é apagado do disco)": "¿Quitar {} de la biblioteca? (no se borra nada del disco)",
        "jogo em {}": "juego en {}",
        "DLC em {}": "DLC en {}",
        "port nativo · Windows": "port nativo · Windows",
        "geração de quadros": "generación de fotogramas",
        "Não foi possível importar o save: {}": "No se pudo importar la partida: {}",
        "Jogo: {} (versão {})": "Juego: {} (versión {})",
        "Atualização: {} (ao lado do jogo)": "Actualización: {} (junto al juego)",
        "DLC: {} encontrada(s)": "DLC: {} encontrados",
        "Saves: {}": "Partidas: {}",
        "Escolher a pasta do som…": "Elige la carpeta del sonido…",
        "som (de {})": "sonido (de {})",
        "Encontrei um save do jogo em\n{}\nImportar para o port?": "Se encontró una partida del juego en\n{}\n¿Importarla al port?",
        "Aperte a tecla para: {}": "Pulsa la tecla para: {}",
        "Tecla não suportada: {}": "Tecla no compatible: {}",
        "Já há saves em {}. Substituir? (uma cópia fica em {}.bak)": "Ya hay partidas en {}. ¿Reemplazarlas? (queda una copia en {}.bak)",
        "Não foi possível gravar as teclas no sotc.ini: {}": "No se pudieron escribir las teclas en sotc.ini: {}",
        "Não foi possível iniciar: {}": "No se pudo iniciar: {}",
        "\n— o jogo terminou (código {}) —\n": "\n— el juego se cerró (código {}) —\n",
        "O jogo está rodando.": "El juego está en ejecución.",
    },
    'zh': {
        "Espaço / Space": "✕",
        "1 / 3": "L1 / R1",
        "R / F": "L2 / R2",
        "Z / C": "L3 / R3",
        "Andar para frente": "向前移动",
        "Andar para trás": "向后移动",
        "Andar para a esquerda": "向左移动",
        "Andar para a direita": "向右移动",
        "Câmera para cima": "镜头向上",
        "Câmera para baixo": "镜头向下",
        "Câmera para a esquerda": "镜头向左",
        "Câmera para a direita": "镜头向右",
        "Touchpad (esquerda)": "触摸板（左）",
        "Touchpad (direita)": "触摸板（右）",
        "Direcional ↑": "方向键 ↑",
        "Direcional ↓": "方向键 ↓",
        "Direcional ←": "方向键 ←",
        "Direcional →": "方向键 →",
        "Automático (ligado em NVIDIA)": "自动（NVIDIA 显卡开启）",
        "Ligado em qualquer placa (AMD/Intel: experimental)": "所有显卡开启（AMD/Intel：实验性）",
        "Vinheta (cantos escurecidos)": "暗角（四角变暗）",
        "Névoa atmosférica": "大气雾效",
        "Oclusão ambiente (SSAO)": "环境光遮蔽（SSAO）",
        "FSR 1 (AMD, qualquer placa)": "FSR 1（AMD，任意显卡）",
        "Bilinear (simples)": "双线性（普通）",
        "Automática (DLSS-G ou FSR 3, experimental)": "自动（DLSS-G 或 FSR 3，实验性）",
        "AMD FSR 3 (qualquer placa)": "AMD FSR 3（任意显卡）",
        "Média (padrão)": "中（默认）",
        "0,5 (lenta)": "0.5（慢）",
        "1,0 (padrão)": "1.0（默认）",
        "2,0 (rápida)": "2.0（快）",
        "Mailbox (baixa latência, sem cortes)": "Mailbox（低延迟，无撕裂）",
        "Immediate (pode cortar a imagem)": "Immediate（有撕裂）",
        "Automático (o do jogo)": "自动（游戏的设置）",
        "Português (Portugal)": "葡萄牙语（葡萄牙）",
        "Português (Brasil)": "葡萄牙语（巴西）",
        "Alemão": "德语",
        "Precisas (padrão; o jogo precisa)": "精确（默认；游戏需要）",
        "Relaxadas (pode travar)": "宽松（可能卡死）",
        "Automático": "自动",
        "analógico esquerdo": "左摇杆",
        "analógico direito (câmera)": "右摇杆（镜头）",
        "touchpad (esquerda / direita)": "触摸板（左 / 右）",
        "• Verificando a placa de vídeo…": "• 正在检测显卡…",
        "• Placa de vídeo: não verificada": "• 显卡：未检测",
        "Saída": "输出",
        "Upscaler": "缩放",
        "Geração de quadros": "帧生成",
        "FPS desbloqueados (F7 no jogo)": "不限帧率（游戏中按 F7）",
        "Texturas nítidas (filtro 16x)": "清晰纹理（16x 过滤）",
        "Tela cheia": "全屏",
        "Pasta do jogo não escolhida": "未设置游戏文件夹",
        "Jogo e saves": "游戏与存档",
        "O seu dump do jogo, os módulos de som do seu console e a pasta dos saves.": "你的游戏转储、你主机的声音模块以及存档文件夹。",
        "Biblioteca de jogos": "游戏库",
        "Como no shadPS4: adicione as pastas onde ficam os seus jogos e escolha o Shadow of the Colossus na lista (duplo clique).": "与 shadPS4 相同：添加存放游戏的文件夹，然后在列表中选择 Shadow of the Colossus（双击）。",
        "Jogo": "游戏",
        "Pasta do jogo": "游戏文件夹",
        "Pasta com eboot.bin": "包含 eboot.bin 的文件夹",
        "O dump CUSA08809 (versão europeia 1.01) ou CUSA08034 (versão americana 1.00), com eboot.bin, sce_module e sce_sys.": "CUSA08809 转储（欧版 1.01）或 CUSA08034 转储（美版 1.00），包含 eboot.bin、sce_module 和 sce_sys。",
        "Som": "声音",
        "Módulos de som": "声音模块",
        "Pasta com libSceNgs2.sprx e libSceUlt.sprx": "包含 libSceNgs2.sprx 和 libSceUlt.sprx 的文件夹",
        "libSceNgs2.sprx e libSceUlt.sprx do SEU console, decriptados. O lançador procura sozinho num shadPS4 instalado no PC (user/sys_modules) e copia para a pasta de dados do port. São firmware da Sony e nunca vêm com o port. Sem eles o jogo roda sem som.": "来自你自己主机并已解密的 libSceNgs2.sprx 和 libSceUlt.sprx。启动器会在本机安装的 shadPS4 中查找（user/sys_modules）并复制到本移植的数据文件夹。它们是索尼固件，移植版绝不附带。没有它们游戏将没有声音。",
        "DLC": "DLC",
        "Pasta de DLC": "DLC 文件夹",
        "Pasta com as DLCs do jogo": "包含游戏 DLC 的文件夹",
        "Como no shadPS4: uma pasta com uma subpasta por DLC (cada uma com sce_sys/param.sfo), ou a pasta addcont do shadPS4 (que tem a subpasta CUSA08809 ou CUSA08034). Só valem as DLCs da região do jogo. Vazio = sem DLC.": "与 shadPS4 相同：每个 DLC 一个子文件夹的文件夹（每个包含 sce_sys/param.sfo），或 shadPS4 的 addcont 文件夹（其中有 CUSA08809 或 CUSA08034 子文件夹）。只有与游戏同一地区的 DLC 有效。留空 = 无 DLC。",
        "Saves": "存档",
        "Pasta de dados": "数据文件夹",
        "Pasta dos saves": "存档文件夹",
        "Saves, cache de shaders e capturas. Vazio = a pasta user ao lado do port.": "存档、着色器缓存和截图。留空 = 移植版旁边的 user 文件夹。",
        "Sistema": "系统",
        "Idioma do sistema": "系统语言",
        "O idioma que o jogo vê no \"console\".": "游戏在“主机”上看到的语言。",
        "Nome do jogador": "玩家名称",
        "Imagem e FPS": "显示与帧率",
        "Os modos vêm do fork shadPS4 SotC e valem para as versões EU 1.01 e US 1.00.": "这些模式来自 shadPS4 的 SotC 分支，适用于欧版 1.01 和美版 1.00。",
        "Modos": "模式",
        "Texturas nítidas (filtro anisotrópico 16x)": "清晰纹理（16x 各向异性过滤）",
        "Chão, grama e rochas ficam nítidos à distância, quase sem custo.": "地面、草地和岩石在远处依然清晰，几乎没有性能损失。",
        "Começa sem o limite de 30 FPS do jogo (40 a 60 FPS conforme a região, num processador rápido). No jogo, F7 liga e desliga o limite a qualquer momento.": "启动时不限制游戏的 30 FPS（取决于区域，在快速处理器上为 40 到 60 FPS）。游戏中可随时按 F7 开关帧率限制。",
        "Uma imagem gerada entre duas do jogo: com 30 FPS (limite ligado) a tela mostra 60. DLSS-G: NVIDIA RTX 40/50. FSR 3: qualquer placa (RTX 20/30, AMD, Intel). Automática: DLSS-G se a placa tiver, senão FSR 3. Experimental: só faz diferença com o modo 60 FPS desligado, e a barra de vida e de stamina pode tremer (a imagem gerada inclui a interface). No jogo, F8 troca o modo (desligada, DLSS-G, FSR 3). Melhor com a tela a 60 ou 120 Hz, ou G-SYNC/FreeSync.": "在两帧游戏画面之间生成一帧：30 FPS（限制开启）时屏幕显示 60。DLSS-G：NVIDIA RTX 40/50。FSR 3：任意显卡（RTX 20/30、AMD、Intel）。自动：显卡支持则用 DLSS-G，否则用 FSR 3。实验性：只在关闭 60 FPS 模式时有效，生命和体力条可能抖动（生成的帧包含界面）。游戏中按 F8 切换模式（关闭、DLSS-G、FSR 3）。屏幕为 60 或 120 Hz，或使用 G-SYNC/FreeSync 时效果最佳。",
        "Resolução": "分辨率",
        "O jogo renderiza em 1080p, como no PS4; a imagem é ampliada ou reduzida para a saída. Num monitor menor que a saída, a janela cabe na tela e a tela cheia usa o monitor todo.": "游戏以 1080p 渲染，与 PS4 相同；图像缩放到输出分辨率。如果显示器小于输出分辨率，窗口会适应屏幕，全屏会使用整个显示器。",
        "FSR 1 amplia com bordas nítidas (acima de 1080p).": "FSR 1 以锐利边缘放大（高于 1080p 时）。",
        "Nitidez (RCAS)": "锐化（RCAS）",
        "Modo PS4 Pro": "PS4 Pro 模式",
        "Apresentar-se como PS4 Pro": "以 PS4 Pro 身份运行",
        "O jogo passa a oferecer, no menu Opções > Apresentação, o Modo Grafismo do PS4 Pro: Cinematográfico (1440p, mais detalhe) ou Desempenho. Mais pesado: no campo aberto mediu ~25 FPS contra ~38 no modo normal.": "游戏会在 选项 > 显示 中提供 PS4 Pro 图形模式：电影（1440p，更多细节）或性能。更吃配置：开放世界约 25 FPS，普通约 38。",
        "Desempenho": "性能",
        "Culling sem a GPU (recomendado)": "不使用 GPU 的剔除（推荐）",
        "Desliga o culling de índices feito na GPU (técnica do Pink-shadPS4): mesma imagem e bem menos esperas pela GPU. No santuário: ~22 → ~28 FPS.": "关闭 GPU 索引缓冲剔除（Pink-shadPS4）：画面相同，GPU 等待大幅减少。圣殿：约 22 → 约 28 FPS。",
        "Comandos Vulkan em thread própria (recomendado)": "Vulkan 命令使用独立线程（推荐）",
        "Grava e envia os comandos da GPU em outra thread (cp_record_thread do Pink-shadPS4). Ponte do cânion no demo: ~24 → ~28 FPS. Desligue se notar travamentos.": "在另一个线程中录制并提交 GPU 命令（Pink-shadPS4 的 cp_record_thread）。演示中的峡谷桥：约 24 → 约 28 FPS。如果游戏卡死请关闭。",
        "Reflexos completos da água (acesso direto à memória)": "完整水面反射（直接内存访问）",
        "Deixa os shaders lerem tabelas da memória do jogo direto (como o Pink-shadPS4): o lago ondula e reflete até longe. Desligado ganha ~10% de FPS, mas a água longe fica mais lisa. Ao trocar, os shaders são compilados de novo na primeira vez.": "允许着色器直接从游戏内存读取数据表（与 Pink-shadPS4 相同）：湖面会起波纹并反射远处。关闭可提升约 10% 帧率，但远处水面更平。更改后首次运行会重新编译着色器。",
        "Envio de trabalho à GPU": "GPU 工作提交",
        "Manda trabalho à GPU a cada 0,5 ms e lê resultados por um atalho (técnicas do Pink-shadPS4). Medido em NVIDIA (+10–15%); em AMD/Intel use \"Ligado\" para testar e volte para \"Automático\" se a tela ficar preta.": "每 0.5 毫秒向 GPU 提交工作，并通过捷径读取结果（Pink-shadPS4 技术）。已在 NVIDIA 上测得（+10–15%）；AMD/Intel 可选“开启”试用，若黑屏请改回“自动”。",
        "Efeitos": "效果",
        "O motion blur, o brilho e os filtros ficam no menu do próprio jogo (Opções > Apresentação).": "动态模糊、亮度和滤镜在游戏自身的菜单中（选项 > 显示）。",
        "Tela": "显示",
        "Apresentação": "呈现",
        "Controles": "控制",
        "Um controle (DualShock 4, DualSense, Xbox…) é usado automaticamente.": "会自动使用手柄（DualShock 4、DualSense、Xbox…）。",
        "Controle": "手柄",
        "Controle preferido": "首选手柄",
        "Nome (ou parte) do controle a usar quando houver vários; vazio = o primeiro.": "连接多个手柄时要使用的手柄名称（或其中一部分）；留空 = 第一个。",
        "Mouse": "鼠标",
        "Câmera no mouse": "鼠标控制镜头",
        "Clique na janela do jogo para capturar o mouse; Esc solta. Botão esquerdo = R1 (agarrar), direito = □ (atacar), meio = L1. Remapeie com mouse.<entrada>= no sotc.ini.": "点击游戏窗口以捕获鼠标；按 Esc 释放。左键 = R1（抓住），右键 = □（攻击），中键 = L1。可在 sotc.ini 中用 mouse.<input>= 重新映射。",
        "Sensibilidade": "灵敏度",
        "Inverter o eixo vertical": "反转垂直轴",
        "Teclado (funciona junto com o controle)": "键盘（可与手柄同时使用）",
        "Clique na tecla de uma ação e aperte a nova tecla (Esc cancela). Vale na próxima vez que o jogo abrir.": "点击某个动作的按键，然后按下新按键（Esc 取消）。下次启动游戏时生效。",
        "O controle também pode ser remapeado no sotc.ini, por exemplo pad.circle=b (nomes de botão do SDL).": "手柄也可以在 sotc.ini 中重新映射，例如 pad.circle=b（SDL 按键名称）。",
        "Nova tecla": "新按键",
        "Avançado": "高级",
        "Opções do lançador e diagnóstico.": "启动器选项和诊断。",
        "Lançador": "启动器",
        "Idioma do lançador": "启动器语言",
        "Vale na próxima vez que o lançador abrir.": "重新打开启动器后生效。",
        "Fechar o lançador quando o jogo abrir": "游戏启动时关闭启动器",
        "Diagnóstico": "诊断",
        "FPS no registro (a cada 5 s)": "在日志中记录帧率（每 5 秒）",
        "Leituras da GPU": "GPU 回读",
        "Cvars do motor": "引擎 cvar",
        "Avançado: NOME=valor separados por espaço, acrescentados à linha de comando do jogo.": "高级：以空格分隔的 名称=值，添加到游戏命令行。",
        "Variáveis extras": "额外变量",
        "Pares NOME=valor separados por espaço (veja o README).": "以空格分隔的 名称=值（见 README）。",
        "✗ Não há eboot.bin na pasta do jogo (Jogo e saves)": "✗ 游戏文件夹中没有 eboot.bin（游戏与存档）",
        "✓ Módulos de som encontrados": "✓ 已找到声音模块",
        "⚠ Sem os módulos de som do seu console: o jogo fica mudo (Jogo e saves)": "⚠ 没有你主机的声音模块：游戏将没有声音（游戏与存档）",
        "• Sem DLC": "• 无 DLC",
        "Cache de shaders limpo. A próxima partida engasga alguns minutos enquanto ele é refeito.": "着色器缓存已清除。下次启动时重建缓存，会卡顿几分钟。",
        "Jogar": "开始游戏",
        "Registro do jogo": "游戏日志",
        "Configurar de novo": "重新设置",
        "JOGAR": "开始游戏",
        "Parar": "停止",
        "Versão": "版本",
        "Pasta": "文件夹",
        "Esc cancela": "Esc 取消",
        "FPS desbloqueados": "不限帧率",
        "30 FPS (como no PS4)": "30 FPS（与 PS4 相同）",
        "AF 16x": "16x AF",
        "tela cheia": "全屏",
        "janela": "窗口",
        "Pasta savedata/{} do shadPS4": "shadPS4 的 savedata/{} 文件夹",
        "Escolher a pasta do jogo…": "选择游戏文件夹…",
        "Pasta do jogo Shadow of the Colossus": "Shadow of the Colossus 游戏文件夹",
        "Configurando…": "正在设置…",
        "Trocar a pasta do jogo…": "更改游戏文件夹…",
        "Som pronto.": "声音已就绪。",
        "Pasta com os seus jogos de PS4": "存放 PS4 游戏的文件夹",
        "Procurando o jogo, os módulos de som e os saves neste PC…": "正在本机查找游戏、声音模块和存档…",
        "Nada novo encontrado.": "没有找到新内容。",
        "Escolha a pasta do jogo com eboot.bin (CUSA08809 ou CUSA08034).": "选择包含 eboot.bin 的游戏文件夹（CUSA08809 或 CUSA08034）。",
        "Preparando o jogo; ele abre na própria janela…": "正在准备游戏；它会在自己的窗口中打开…",
        "Atalho criado na área de trabalho.": "已在桌面创建快捷方式。",
        "Escolha a pasta do jogo (Jogo e saves)": "选择你的游戏文件夹（游戏与存档）",
        "{} · versão do jogo {}": "{} · 游戏版本 {}",
        "✓ Saves em {}": "✓ 存档位于 {}",
        "• Ainda sem saves: o jogo cria em {}": "• 还没有存档：游戏会在 {} 中创建",
        "✓ DLC: {} instalada(s)": "✓ DLC：已安装 {} 个",
        "✗ Nenhuma placa com Vulkan 1.3 (atualize o driver)": "✗ 未找到支持 Vulkan 1.3 的显卡（请更新驱动）",
        "Save importado para {}.": "存档已导入到 {}。",
        "Procurando o jogo neste PC…": "正在本机查找游戏…",
        "Atualização: nenhuma pasta -UPDATE ou -patch": "更新：没有 -UPDATE 或 -patch 文件夹",
        "DLC: nenhuma encontrada na pasta do jogo": "DLC：游戏文件夹中未找到",
        "Som: pronto": "声音：就绪",
        "Som: módulos não encontrados — o jogo roda mudo": "声音：未找到模块 — 游戏将无声运行",
        "Essa pasta não tem libSceNgs2.sprx e libSceUlt.sprx.": "该文件夹中没有 libSceNgs2.sprx 和 libSceUlt.sprx。",
        "save importado": "存档已导入",
        "Configurado automaticamente: {}": "已自动设置：{}",
        "Procurar…": "浏览…",
        "Abrir": "打开",
        "Verificação": "就绪检查",
        "Ajustes rápidos": "快速设置",
        "Usar este jogo": "使用此游戏",
        "Adicionar pasta de jogos…": "添加游戏文件夹…",
        "Remover pasta": "移除文件夹",
        "Procurar no PC": "搜索本机",
        "Importar save do shadPS4…": "导入 shadPS4 存档…",
        "Copia a pasta savedata/CUSA08809 (ou CUSA08034) do shadPS4 para cá.": "将 shadPS4 的 savedata/CUSA08809（或 CUSA08034）文件夹复制到这里。",
        "Restaurar as teclas padrão": "恢复默认按键",
        "Atalho na área de trabalho": "桌面快捷方式",
        "Pasta do port": "移植版文件夹",
        "Limpar cache de shaders": "清除着色器缓存",
        "Registro": "日志",
        "Copiar": "复制",
        "Limpar": "清空",
        "✓ {} versão {}: todos os modos disponíveis": "✓ {} 版本 {}：所有模式可用",
        "⚠ {} versão {}: o port foi feito para {}; os modos não se aplicam": "⚠ {} 版本 {}：本移植针对 {}；模式不适用",
        "Escolha primeiro a pasta do jogo.": "请先选择游戏文件夹。",
        "✓ Placa de vídeo: {}": "✓ 显卡：{}",
        "Bem-vindo. Só falta dizer onde está o jogo.": "欢迎。只需告诉我们游戏在哪里。",
        "A pasta principal do jogo, como no shadPS4: as subpastas do jogo (CUSA08809 ou CUSA08034), da atualização (-UPDATE/-patch) e das DLCs são encontradas sozinhas.": "游戏主文件夹，与 shadPS4 相同：游戏（CUSA08809 或 CUSA08034）、更新（-UPDATE/-patch）和 DLC 子文件夹会被自动找到。",
        "Encontrado: {}   —   clique aqui para usar": "已找到：{}   —   点击此处使用",
        "Não achei o jogo (eboot.bin do CUSA08809 ou CUSA08034) em\n{}\n\nEscolha a pasta do seu dump.": "游戏（CUSA08809 或 CUSA08034 的 eboot.bin）不在\n{}\n\n请选择你的转储文件夹。",
        "  (copiado do shadPS4)": "  （从 shadPS4 复制）",
        "Começar": "开始",
        "Pastas da biblioteca: {}": "游戏库文件夹：{}",
        "nenhuma ainda": "暂无",
        "Tirar {} da biblioteca? (nada é apagado do disco)": "从游戏库中移除 {}？（不会删除磁盘上的任何文件）",
        "jogo em {}": "游戏位于 {}",
        "DLC em {}": "DLC 位于 {}",
        "port nativo · Windows": "原生移植 · Windows",
        "geração de quadros": "帧生成",
        "Não foi possível importar o save: {}": "无法导入存档：{}",
        "Jogo: {} (versão {})": "游戏：{}（版本 {}）",
        "Atualização: {} (ao lado do jogo)": "更新：{}（在游戏旁边）",
        "DLC: {} encontrada(s)": "DLC：找到 {} 个",
        "Saves: {}": "存档：{}",
        "Escolher a pasta do som…": "选择声音文件夹…",
        "som (de {})": "声音（来自 {}）",
        "Encontrei um save do jogo em\n{}\nImportar para o port?": "在以下位置找到游戏存档\n{}\n要导入到移植版吗？",
        "Aperte a tecla para: {}": "请按下用于以下动作的按键：{}",
        "Tecla não suportada: {}": "不支持的按键：{}",
        "Já há saves em {}. Substituir? (uma cópia fica em {}.bak)": "{} 中已有存档。要替换吗？（副本保存在 {}.bak）",
        "Não foi possível gravar as teclas no sotc.ini: {}": "无法将按键写入 sotc.ini：{}",
        "Não foi possível iniciar: {}": "无法启动：{}",
        "\n— o jogo terminou (código {}) —\n": "\n— 游戏已退出（代码 {}）—\n",
        "O jogo está rodando.": "游戏正在运行。",
    },
    'ko': {
        "Espaço / Space": "✕",
        "1 / 3": "L1 / R1",
        "R / F": "L2 / R2",
        "Z / C": "L3 / R3",
        "Andar para frente": "앞으로 이동",
        "Andar para trás": "뒤로 이동",
        "Andar para a esquerda": "왼쪽으로 이동",
        "Andar para a direita": "오른쪽으로 이동",
        "Câmera para cima": "카메라 위로",
        "Câmera para baixo": "카메라 아래로",
        "Câmera para a esquerda": "카메라 왼쪽",
        "Câmera para a direita": "카메라 오른쪽",
        "Touchpad (esquerda)": "터치패드 (왼쪽)",
        "Touchpad (direita)": "터치패드 (오른쪽)",
        "Direcional ↑": "방향키 ↑",
        "Direcional ↓": "방향키 ↓",
        "Direcional ←": "방향키 ←",
        "Direcional →": "방향키 →",
        "Automático (ligado em NVIDIA)": "자동 (NVIDIA에서 켜짐)",
        "Ligado em qualquer placa (AMD/Intel: experimental)": "모든 그래픽 카드에서 켜기 (AMD/Intel: 실험적)",
        "Vinheta (cantos escurecidos)": "비네트 (모서리 어둡게)",
        "Névoa atmosférica": "대기 안개",
        "Oclusão ambiente (SSAO)": "앰비언트 오클루전 (SSAO)",
        "FSR 1 (AMD, qualquer placa)": "FSR 1 (AMD, 모든 GPU)",
        "Bilinear (simples)": "바이리니어 (기본)",
        "Automática (DLSS-G ou FSR 3, experimental)": "자동 (DLSS-G 또는 FSR 3, 실험적)",
        "AMD FSR 3 (qualquer placa)": "AMD FSR 3 (모든 GPU)",
        "Média (padrão)": "중간 (기본값)",
        "0,5 (lenta)": "0.5 (느림)",
        "1,0 (padrão)": "1.0 (기본값)",
        "2,0 (rápida)": "2.0 (빠름)",
        "Mailbox (baixa latência, sem cortes)": "Mailbox (낮은 지연, 티어링 없음)",
        "Immediate (pode cortar a imagem)": "Immediate (티어링 있음)",
        "Automático (o do jogo)": "자동 (게임 설정)",
        "Português (Portugal)": "포르투갈어 (포르투갈)",
        "Português (Brasil)": "포르투갈어 (브라질)",
        "Alemão": "독일어",
        "Precisas (padrão; o jogo precisa)": "정밀 (기본값; 게임에 필요)",
        "Relaxadas (pode travar)": "완화 (멈출 수 있음)",
        "Automático": "자동",
        "analógico esquerdo": "왼쪽 스틱",
        "analógico direito (câmera)": "오른쪽 스틱 (카메라)",
        "touchpad (esquerda / direita)": "터치패드 (왼쪽 / 오른쪽)",
        "• Verificando a placa de vídeo…": "• 그래픽 카드 확인 중…",
        "• Placa de vídeo: não verificada": "• 그래픽 카드: 확인 안 됨",
        "Saída": "출력",
        "Upscaler": "업스케일러",
        "Geração de quadros": "프레임 생성",
        "FPS desbloqueados (F7 no jogo)": "FPS 제한 없음 (게임 중 F7)",
        "Texturas nítidas (filtro 16x)": "선명한 텍스처 (16x 필터링)",
        "Tela cheia": "전체 화면",
        "Pasta do jogo não escolhida": "게임 폴더가 설정되지 않음",
        "Jogo e saves": "게임 및 저장",
        "O seu dump do jogo, os módulos de som do seu console e a pasta dos saves.": "게임 덤프, 본인 콘솔의 사운드 모듈, 저장 폴더입니다.",
        "Biblioteca de jogos": "게임 라이브러리",
        "Como no shadPS4: adicione as pastas onde ficam os seus jogos e escolha o Shadow of the Colossus na lista (duplo clique).": "shadPS4처럼: 게임이 있는 폴더를 추가하고 목록에서 Shadow of the Colossus를 선택하세요 (더블 클릭).",
        "Jogo": "게임",
        "Pasta do jogo": "게임 폴더",
        "Pasta com eboot.bin": "eboot.bin이 있는 폴더",
        "O dump CUSA08809 (versão europeia 1.01) ou CUSA08034 (versão americana 1.00), com eboot.bin, sce_module e sce_sys.": "eboot.bin, sce_module, sce_sys가 있는 CUSA08809 덤프 (EU 버전 1.01) 또는 CUSA08034 덤프 (US 버전 1.00).",
        "Som": "사운드",
        "Módulos de som": "사운드 모듈",
        "Pasta com libSceNgs2.sprx e libSceUlt.sprx": "libSceNgs2.sprx와 libSceUlt.sprx가 있는 폴더",
        "libSceNgs2.sprx e libSceUlt.sprx do SEU console, decriptados. O lançador procura sozinho num shadPS4 instalado no PC (user/sys_modules) e copia para a pasta de dados do port. São firmware da Sony e nunca vêm com o port. Sem eles o jogo roda sem som.": "본인 콘솔에서 복호화한 libSceNgs2.sprx와 libSceUlt.sprx. 런처는 이 PC에 설치된 shadPS4 (user/sys_modules)에서 찾아 포트의 데이터 폴더로 복사합니다. 소니 펌웨어이므로 포트에 포함되지 않습니다. 없으면 게임에 소리가 나지 않습니다.",
        "DLC": "DLC",
        "Pasta de DLC": "DLC 폴더",
        "Pasta com as DLCs do jogo": "게임 DLC가 있는 폴더",
        "Como no shadPS4: uma pasta com uma subpasta por DLC (cada uma com sce_sys/param.sfo), ou a pasta addcont do shadPS4 (que tem a subpasta CUSA08809 ou CUSA08034). Só valem as DLCs da região do jogo. Vazio = sem DLC.": "shadPS4처럼: DLC마다 하위 폴더가 하나씩 있는 폴더 (각각 sce_sys/param.sfo 포함), 또는 shadPS4의 addcont 폴더 (CUSA08809 또는 CUSA08034 하위 폴더 포함). 게임과 같은 지역의 DLC만 적용됩니다. 비워 두면 DLC 없음.",
        "Saves": "저장",
        "Pasta de dados": "데이터 폴더",
        "Pasta dos saves": "저장 폴더",
        "Saves, cache de shaders e capturas. Vazio = a pasta user ao lado do port.": "저장 파일, 셰이더 캐시, 스크린샷. 비워 두면 포트 옆의 user 폴더.",
        "Sistema": "시스템",
        "Idioma do sistema": "시스템 언어",
        "O idioma que o jogo vê no \"console\".": "게임이 \"콘솔\"에서 보는 언어입니다.",
        "Nome do jogador": "플레이어 이름",
        "Imagem e FPS": "화면 및 FPS",
        "Os modos vêm do fork shadPS4 SotC e valem para as versões EU 1.01 e US 1.00.": "모드는 shadPS4 SotC 포크에서 가져왔으며 EU 버전 1.01과 US 버전 1.00에 적용됩니다.",
        "Modos": "모드",
        "Texturas nítidas (filtro anisotrópico 16x)": "선명한 텍스처 (16x 이방성 필터링)",
        "Chão, grama e rochas ficam nítidos à distância, quase sem custo.": "땅, 풀, 바위가 멀리서도 선명하며 성능 부담이 거의 없습니다.",
        "Começa sem o limite de 30 FPS do jogo (40 a 60 FPS conforme a região, num processador rápido). No jogo, F7 liga e desliga o limite a qualquer momento.": "게임의 30 FPS 제한 없이 시작합니다 (빠른 CPU에서 지역에 따라 40~60 FPS). 게임 중 F7로 언제든지 제한을 켜고 끌 수 있습니다.",
        "Uma imagem gerada entre duas do jogo: com 30 FPS (limite ligado) a tela mostra 60. DLSS-G: NVIDIA RTX 40/50. FSR 3: qualquer placa (RTX 20/30, AMD, Intel). Automática: DLSS-G se a placa tiver, senão FSR 3. Experimental: só faz diferença com o modo 60 FPS desligado, e a barra de vida e de stamina pode tremer (a imagem gerada inclui a interface). No jogo, F8 troca o modo (desligada, DLSS-G, FSR 3). Melhor com a tela a 60 ou 120 Hz, ou G-SYNC/FreeSync.": "게임 프레임 두 개 사이에 프레임 하나를 생성: 30 FPS (제한 켬)에서 화면에 60이 표시됩니다. DLSS-G: NVIDIA RTX 40/50. FSR 3: 모든 GPU (RTX 20/30, AMD, Intel). 자동: 지원되면 DLSS-G, 아니면 FSR 3. 실험적: 60 FPS 모드를 끈 경우에만 효과가 있으며, 체력과 스태미나 바가 떨릴 수 있습니다 (생성된 프레임에 인터페이스가 포함됨). 게임 중 F8로 모드 전환 (끔, DLSS-G, FSR 3). 60 또는 120 Hz 화면, 또는 G-SYNC/FreeSync에서 가장 좋습니다.",
        "Resolução": "해상도",
        "O jogo renderiza em 1080p, como no PS4; a imagem é ampliada ou reduzida para a saída. Num monitor menor que a saída, a janela cabe na tela e a tela cheia usa o monitor todo.": "게임은 PS4처럼 1080p로 렌더링되며, 이미지는 출력 해상도에 맞게 조정됩니다. 모니터가 출력보다 작으면 창이 화면에 맞춰지고 전체 화면은 모니터 전체를 사용합니다.",
        "FSR 1 amplia com bordas nítidas (acima de 1080p).": "FSR 1은 선명한 가장자리로 업스케일합니다 (1080p 초과 시).",
        "Nitidez (RCAS)": "샤프닝 (RCAS)",
        "Modo PS4 Pro": "PS4 Pro 모드",
        "Apresentar-se como PS4 Pro": "PS4 Pro로 인식시키기",
        "O jogo passa a oferecer, no menu Opções > Apresentação, o Modo Grafismo do PS4 Pro: Cinematográfico (1440p, mais detalhe) ou Desempenho. Mais pesado: no campo aberto mediu ~25 FPS contra ~38 no modo normal.": "그러면 게임의 옵션 > 프레젠테이션에서 PS4 Pro 그래픽 모드를 선택할 수 있습니다: 시네마틱 (1440p, 더 많은 디테일) 또는 퍼포먼스. 더 무거움: 오픈 월드에서 약 25 FPS (보통 약 38).",
        "Desempenho": "성능",
        "Culling sem a GPU (recomendado)": "GPU 없이 컬링 (권장)",
        "Desliga o culling de índices feito na GPU (técnica do Pink-shadPS4): mesma imagem e bem menos esperas pela GPU. No santuário: ~22 → ~28 FPS.": "GPU 인덱스 버퍼 컬링을 끕니다 (Pink-shadPS4): 같은 화면, GPU 대기가 훨씬 적음. 성소: 약 22 → 약 28 FPS.",
        "Comandos Vulkan em thread própria (recomendado)": "Vulkan 명령을 별도 스레드에서 (권장)",
        "Grava e envia os comandos da GPU em outra thread (cp_record_thread do Pink-shadPS4). Ponte do cânion no demo: ~24 → ~28 FPS. Desligue se notar travamentos.": "GPU 명령을 다른 스레드에서 기록하고 제출합니다 (Pink-shadPS4의 cp_record_thread). 데모의 협곡 다리: 약 24 → 약 28 FPS. 게임이 멈추면 끄세요.",
        "Reflexos completos da água (acesso direto à memória)": "완전한 물 반사 (직접 메모리 접근)",
        "Deixa os shaders lerem tabelas da memória do jogo direto (como o Pink-shadPS4): o lago ondula e reflete até longe. Desligado ganha ~10% de FPS, mas a água longe fica mais lisa. Ao trocar, os shaders são compilados de novo na primeira vez.": "셰이더가 게임 메모리에서 직접 테이블을 읽게 합니다 (Pink-shadPS4처럼): 호수가 물결치고 멀리까지 반사합니다. 끄면 FPS가 약 10% 오르지만 먼 물이 더 평평해집니다. 변경 후 처음 실행 시 셰이더를 다시 컴파일합니다.",
        "Envio de trabalho à GPU": "GPU 작업 제출",
        "Manda trabalho à GPU a cada 0,5 ms e lê resultados por um atalho (técnicas do Pink-shadPS4). Medido em NVIDIA (+10–15%); em AMD/Intel use \"Ligado\" para testar e volte para \"Automático\" se a tela ficar preta.": "0.5ms마다 GPU에 작업을 보내고 지름길로 결과를 읽습니다 (Pink-shadPS4 기법). NVIDIA에서 측정 (+10–15%); AMD/Intel에서는 \"켜기\"로 시험해 보고 화면이 검게 되면 \"자동\"으로 되돌리세요.",
        "Efeitos": "효과",
        "O motion blur, o brilho e os filtros ficam no menu do próprio jogo (Opções > Apresentação).": "모션 블러, 밝기, 필터는 게임 자체 메뉴에 있습니다 (옵션 > 프레젠테이션).",
        "Tela": "화면",
        "Apresentação": "프레젠테이션",
        "Controles": "조작",
        "Um controle (DualShock 4, DualSense, Xbox…) é usado automaticamente.": "게임패드 (DualShock 4, DualSense, Xbox…)가 자동으로 사용됩니다.",
        "Controle": "게임패드",
        "Controle preferido": "우선 게임패드",
        "Nome (ou parte) do controle a usar quando houver vários; vazio = o primeiro.": "여러 개가 연결되었을 때 사용할 게임패드의 이름 (또는 일부); 비워 두면 첫 번째.",
        "Mouse": "마우스",
        "Câmera no mouse": "마우스 카메라",
        "Clique na janela do jogo para capturar o mouse; Esc solta. Botão esquerdo = R1 (agarrar), direito = □ (atacar), meio = L1. Remapeie com mouse.<entrada>= no sotc.ini.": "게임 창을 클릭하면 마우스가 잡히고 Esc로 해제됩니다. 왼쪽 버튼 = R1 (잡기), 오른쪽 = □ (공격), 가운데 = L1. sotc.ini에서 mouse.<input>=으로 재지정.",
        "Sensibilidade": "감도",
        "Inverter o eixo vertical": "세로축 반전",
        "Teclado (funciona junto com o controle)": "키보드 (게임패드와 함께 사용 가능)",
        "Clique na tecla de uma ação e aperte a nova tecla (Esc cancela). Vale na próxima vez que o jogo abrir.": "동작의 키를 클릭한 다음 새 키를 누르세요 (Esc 취소). 다음 게임 실행 시 적용됩니다.",
        "O controle também pode ser remapeado no sotc.ini, por exemplo pad.circle=b (nomes de botão do SDL).": "게임패드도 sotc.ini에서 재지정할 수 있습니다. 예: pad.circle=b (SDL 버튼 이름).",
        "Nova tecla": "새 키",
        "Avançado": "고급",
        "Opções do lançador e diagnóstico.": "런처 옵션 및 진단.",
        "Lançador": "런처",
        "Idioma do lançador": "런처 언어",
        "Vale na próxima vez que o lançador abrir.": "런처를 다시 열면 적용됩니다.",
        "Fechar o lançador quando o jogo abrir": "게임 시작 시 런처 닫기",
        "Diagnóstico": "진단",
        "FPS no registro (a cada 5 s)": "로그에 FPS 기록 (5초마다)",
        "Leituras da GPU": "GPU 리드백",
        "Cvars do motor": "엔진 cvar",
        "Avançado: NOME=valor separados por espaço, acrescentados à linha de comando do jogo.": "고급: 공백으로 구분된 이름=값, 게임 명령줄에 추가됩니다.",
        "Variáveis extras": "추가 변수",
        "Pares NOME=valor separados por espaço (veja o README).": "공백으로 구분된 이름=값 쌍 (README 참고).",
        "✗ Não há eboot.bin na pasta do jogo (Jogo e saves)": "✗ 게임 폴더에 eboot.bin이 없음 (게임 및 저장)",
        "✓ Módulos de som encontrados": "✓ 사운드 모듈 찾음",
        "⚠ Sem os módulos de som do seu console: o jogo fica mudo (Jogo e saves)": "⚠ 본인 콘솔의 사운드 모듈 없음: 게임에 소리가 나지 않음 (게임 및 저장)",
        "• Sem DLC": "• DLC 없음",
        "Cache de shaders limpo. A próxima partida engasga alguns minutos enquanto ele é refeito.": "셰이더 캐시를 지웠습니다. 다음 실행 시 재생성하는 동안 몇 분간 끊김이 있습니다.",
        "Jogar": "플레이",
        "Registro do jogo": "게임 로그",
        "Configurar de novo": "다시 설정",
        "JOGAR": "플레이",
        "Parar": "중지",
        "Versão": "버전",
        "Pasta": "폴더",
        "Esc cancela": "Esc 취소",
        "FPS desbloqueados": "FPS 제한 없음",
        "30 FPS (como no PS4)": "30 FPS (PS4와 동일)",
        "AF 16x": "16x AF",
        "tela cheia": "전체 화면",
        "janela": "창",
        "Pasta savedata/{} do shadPS4": "shadPS4의 savedata/{} 폴더",
        "Escolher a pasta do jogo…": "게임 폴더 선택…",
        "Pasta do jogo Shadow of the Colossus": "Shadow of the Colossus 게임 폴더",
        "Configurando…": "설정 중…",
        "Trocar a pasta do jogo…": "게임 폴더 변경…",
        "Som pronto.": "사운드 준비됨.",
        "Pasta com os seus jogos de PS4": "PS4 게임이 있는 폴더",
        "Procurando o jogo, os módulos de som e os saves neste PC…": "이 PC에서 게임, 사운드 모듈, 저장 파일을 찾는 중…",
        "Nada novo encontrado.": "새로 찾은 것이 없습니다.",
        "Escolha a pasta do jogo com eboot.bin (CUSA08809 ou CUSA08034).": "eboot.bin이 있는 게임 폴더를 선택하세요 (CUSA08809 또는 CUSA08034).",
        "Preparando o jogo; ele abre na própria janela…": "게임 준비 중; 별도 창에서 열립니다…",
        "Atalho criado na área de trabalho.": "바탕 화면에 바로 가기를 만들었습니다.",
        "Escolha a pasta do jogo (Jogo e saves)": "게임 폴더를 선택하세요 (게임 및 저장)",
        "{} · versão do jogo {}": "{} · 게임 버전 {}",
        "✓ Saves em {}": "✓ 저장 위치 {}",
        "• Ainda sem saves: o jogo cria em {}": "• 아직 저장 없음: 게임이 {}에 만듭니다",
        "✓ DLC: {} instalada(s)": "✓ DLC: {}개 설치됨",
        "✗ Nenhuma placa com Vulkan 1.3 (atualize o driver)": "✗ Vulkan 1.3 그래픽 카드를 찾을 수 없음 (드라이버를 업데이트하세요)",
        "Save importado para {}.": "저장 파일을 {}(으)로 가져왔습니다.",
        "Procurando o jogo neste PC…": "이 PC에서 게임을 찾는 중…",
        "Atualização: nenhuma pasta -UPDATE ou -patch": "업데이트: -UPDATE 또는 -patch 폴더 없음",
        "DLC: nenhuma encontrada na pasta do jogo": "DLC: 게임 폴더에서 찾지 못함",
        "Som: pronto": "사운드: 준비됨",
        "Som: módulos não encontrados — o jogo roda mudo": "사운드: 모듈을 찾지 못함 — 소리 없이 실행됩니다",
        "Essa pasta não tem libSceNgs2.sprx e libSceUlt.sprx.": "그 폴더에는 libSceNgs2.sprx와 libSceUlt.sprx가 없습니다.",
        "save importado": "저장 파일 가져옴",
        "Configurado automaticamente: {}": "자동 설정됨: {}",
        "Procurar…": "찾아보기…",
        "Abrir": "열기",
        "Verificação": "준비 확인",
        "Ajustes rápidos": "빠른 설정",
        "Usar este jogo": "이 게임 사용",
        "Adicionar pasta de jogos…": "게임 폴더 추가…",
        "Remover pasta": "폴더 제거",
        "Procurar no PC": "이 PC 검색",
        "Importar save do shadPS4…": "shadPS4 저장 파일 가져오기…",
        "Copia a pasta savedata/CUSA08809 (ou CUSA08034) do shadPS4 para cá.": "shadPS4의 savedata/CUSA08809 (또는 CUSA08034) 폴더를 여기로 복사합니다.",
        "Restaurar as teclas padrão": "기본 키로 복원",
        "Atalho na área de trabalho": "바탕 화면 바로 가기",
        "Pasta do port": "포트 폴더",
        "Limpar cache de shaders": "셰이더 캐시 지우기",
        "Registro": "로그",
        "Copiar": "복사",
        "Limpar": "지우기",
        "✓ {} versão {}: todos os modos disponíveis": "✓ {} 버전 {}: 모든 모드 사용 가능",
        "⚠ {} versão {}: o port foi feito para {}; os modos não se aplicam": "⚠ {} 버전 {}: 포트는 {}용입니다; 모드가 적용되지 않음",
        "Escolha primeiro a pasta do jogo.": "먼저 게임 폴더를 선택하세요.",
        "✓ Placa de vídeo: {}": "✓ 그래픽 카드: {}",
        "Bem-vindo. Só falta dizer onde está o jogo.": "환영합니다. 게임 위치만 알려 주세요.",
        "A pasta principal do jogo, como no shadPS4: as subpastas do jogo (CUSA08809 ou CUSA08034), da atualização (-UPDATE/-patch) e das DLCs são encontradas sozinhas.": "shadPS4처럼 게임의 기본 폴더: 게임 (CUSA08809 또는 CUSA08034), 업데이트 (-UPDATE/-patch), DLC 하위 폴더는 자동으로 찾습니다.",
        "Encontrado: {}   —   clique aqui para usar": "찾음: {}   —   여기를 클릭해 사용",
        "Não achei o jogo (eboot.bin do CUSA08809 ou CUSA08034) em\n{}\n\nEscolha a pasta do seu dump.": "게임 (CUSA08809 또는 CUSA08034의 eboot.bin)이 다음 위치에 없습니다\n{}\n\n덤프 폴더를 선택하세요.",
        "  (copiado do shadPS4)": "  (shadPS4에서 복사됨)",
        "Começar": "시작",
        "Pastas da biblioteca: {}": "라이브러리 폴더: {}",
        "nenhuma ainda": "아직 없음",
        "Tirar {} da biblioteca? (nada é apagado do disco)": "라이브러리에서 {}을(를) 제거할까요? (디스크에서는 아무것도 삭제되지 않음)",
        "jogo em {}": "게임 위치 {}",
        "DLC em {}": "DLC 위치 {}",
        "port nativo · Windows": "네이티브 포트 · Windows",
        "geração de quadros": "프레임 생성",
        "Não foi possível importar o save: {}": "저장 파일을 가져올 수 없음: {}",
        "Jogo: {} (versão {})": "게임: {} (버전 {})",
        "Atualização: {} (ao lado do jogo)": "업데이트: {} (게임 옆)",
        "DLC: {} encontrada(s)": "DLC: {}개 찾음",
        "Saves: {}": "저장: {}",
        "Escolher a pasta do som…": "사운드 폴더 선택…",
        "som (de {})": "사운드 ({}에서)",
        "Encontrei um save do jogo em\n{}\nImportar para o port?": "다음 위치에서 게임 저장 파일을 찾았습니다\n{}\n포트로 가져올까요?",
        "Aperte a tecla para: {}": "다음 동작의 키를 누르세요: {}",
        "Tecla não suportada: {}": "지원되지 않는 키: {}",
        "Já há saves em {}. Substituir? (uma cópia fica em {}.bak)": "{}에 이미 저장 파일이 있습니다. 바꿀까요? (사본은 {}.bak에 남음)",
        "Não foi possível gravar as teclas no sotc.ini: {}": "키를 sotc.ini에 쓸 수 없음: {}",
        "Não foi possível iniciar: {}": "시작할 수 없음: {}",
        "\n— o jogo terminou (código {}) —\n": "\n— 게임 종료 (코드 {}) —\n",
        "O jogo está rodando.": "게임이 실행 중입니다.",
    },
    'ru': {
        "Espaço / Space": "✕",
        "1 / 3": "L1 / R1",
        "R / F": "L2 / R2",
        "Z / C": "L3 / R3",
        "Andar para frente": "Вперёд",
        "Andar para trás": "Назад",
        "Andar para a esquerda": "Влево",
        "Andar para a direita": "Вправо",
        "Câmera para cima": "Камера вверх",
        "Câmera para baixo": "Камера вниз",
        "Câmera para a esquerda": "Камера влево",
        "Câmera para a direita": "Камера вправо",
        "Touchpad (esquerda)": "Сенсорная панель (слева)",
        "Touchpad (direita)": "Сенсорная панель (справа)",
        "Direcional ↑": "Крестовина ↑",
        "Direcional ↓": "Крестовина ↓",
        "Direcional ←": "Крестовина ←",
        "Direcional →": "Крестовина →",
        "Automático (ligado em NVIDIA)": "Автоматически (включено на NVIDIA)",
        "Ligado em qualquer placa (AMD/Intel: experimental)": "Включено на любой видеокарте (AMD/Intel: экспериментально)",
        "Vinheta (cantos escurecidos)": "Виньетка (затемнённые углы)",
        "Névoa atmosférica": "Атмосферный туман",
        "Oclusão ambiente (SSAO)": "Фоновое затенение (SSAO)",
        "FSR 1 (AMD, qualquer placa)": "FSR 1 (AMD, любая видеокарта)",
        "Bilinear (simples)": "Билинейное (простое)",
        "Automática (DLSS-G ou FSR 3, experimental)": "Автоматически (DLSS-G или FSR 3, экспериментально)",
        "AMD FSR 3 (qualquer placa)": "AMD FSR 3 (любая видеокарта)",
        "Média (padrão)": "Средняя (по умолчанию)",
        "0,5 (lenta)": "0,5 (медленно)",
        "1,0 (padrão)": "1,0 (по умолчанию)",
        "2,0 (rápida)": "2,0 (быстро)",
        "Mailbox (baixa latência, sem cortes)": "Mailbox (низкая задержка, без разрывов)",
        "Immediate (pode cortar a imagem)": "Immediate (с разрывами)",
        "Automático (o do jogo)": "Автоматически (как в игре)",
        "Português (Portugal)": "Португальский (Португалия)",
        "Português (Brasil)": "Португальский (Бразилия)",
        "Alemão": "Немецкий",
        "Precisas (padrão; o jogo precisa)": "Точные (по умолчанию; нужны игре)",
        "Relaxadas (pode travar)": "Упрощённые (может зависнуть)",
        "Automático": "Автоматически",
        "analógico esquerdo": "левый стик",
        "analógico direito (câmera)": "правый стик (камера)",
        "touchpad (esquerda / direita)": "сенсорная панель (слева / справа)",
        "• Verificando a placa de vídeo…": "• Проверка видеокарты…",
        "• Placa de vídeo: não verificada": "• Видеокарта: не проверена",
        "Saída": "Вывод",
        "Upscaler": "Масштабирование",
        "Geração de quadros": "Генерация кадров",
        "FPS desbloqueados (F7 no jogo)": "Без ограничения FPS (F7 в игре)",
        "Texturas nítidas (filtro 16x)": "Чёткие текстуры (фильтрация 16x)",
        "Tela cheia": "Полный экран",
        "Pasta do jogo não escolhida": "Папка игры не указана",
        "Jogo e saves": "Игра и сохранения",
        "O seu dump do jogo, os módulos de som do seu console e a pasta dos saves.": "Ваш дамп игры, звуковые модули вашей консоли и папка сохранений.",
        "Biblioteca de jogos": "Библиотека игр",
        "Como no shadPS4: adicione as pastas onde ficam os seus jogos e escolha o Shadow of the Colossus na lista (duplo clique).": "Как в shadPS4: добавьте папки с играми и выберите Shadow of the Colossus в списке (двойной щелчок).",
        "Jogo": "Игра",
        "Pasta do jogo": "Папка игры",
        "Pasta com eboot.bin": "Папка с eboot.bin",
        "O dump CUSA08809 (versão europeia 1.01) ou CUSA08034 (versão americana 1.00), com eboot.bin, sce_module e sce_sys.": "Дамп CUSA08809 (европейская версия 1.01) или CUSA08034 (американская версия 1.00) с eboot.bin, sce_module и sce_sys.",
        "Som": "Звук",
        "Módulos de som": "Звуковые модули",
        "Pasta com libSceNgs2.sprx e libSceUlt.sprx": "Папка с libSceNgs2.sprx и libSceUlt.sprx",
        "libSceNgs2.sprx e libSceUlt.sprx do SEU console, decriptados. O lançador procura sozinho num shadPS4 instalado no PC (user/sys_modules) e copia para a pasta de dados do port. São firmware da Sony e nunca vêm com o port. Sem eles o jogo roda sem som.": "libSceNgs2.sprx и libSceUlt.sprx с ВАШЕЙ консоли, расшифрованные. Лаунчер ищет их в установленном на этом ПК shadPS4 (user/sys_modules) и копирует в папку данных порта. Это прошивка Sony, она никогда не входит в порт. Без них в игре нет звука.",
        "DLC": "DLC",
        "Pasta de DLC": "Папка DLC",
        "Pasta com as DLCs do jogo": "Папка с DLC игры",
        "Como no shadPS4: uma pasta com uma subpasta por DLC (cada uma com sce_sys/param.sfo), ou a pasta addcont do shadPS4 (que tem a subpasta CUSA08809 ou CUSA08034). Só valem as DLCs da região do jogo. Vazio = sem DLC.": "Как в shadPS4: папка с отдельной подпапкой для каждого DLC (в каждой sce_sys/param.sfo) или папка addcont из shadPS4 (с подпапкой CUSA08809 или CUSA08034). Учитываются только DLC региона игры. Пусто = без DLC.",
        "Saves": "Сохранения",
        "Pasta de dados": "Папка данных",
        "Pasta dos saves": "Папка сохранений",
        "Saves, cache de shaders e capturas. Vazio = a pasta user ao lado do port.": "Сохранения, кэш шейдеров и снимки экрана. Пусто = папка user рядом с портом.",
        "Sistema": "Система",
        "Idioma do sistema": "Язык системы",
        "O idioma que o jogo vê no \"console\".": "Язык, который игра видит на «консоли».",
        "Nome do jogador": "Имя игрока",
        "Imagem e FPS": "Экран и FPS",
        "Os modos vêm do fork shadPS4 SotC e valem para as versões EU 1.01 e US 1.00.": "Режимы взяты из форка shadPS4 для SotC и работают с европейской версией 1.01 и американской версией 1.00.",
        "Modos": "Режимы",
        "Texturas nítidas (filtro anisotrópico 16x)": "Чёткие текстуры (анизотропная фильтрация 16x)",
        "Chão, grama e rochas ficam nítidos à distância, quase sem custo.": "Земля, трава и камни остаются чёткими вдали почти без потери производительности.",
        "Começa sem o limite de 30 FPS do jogo (40 a 60 FPS conforme a região, num processador rápido). No jogo, F7 liga e desliga o limite a qualquer momento.": "Запуск без ограничения игры в 30 FPS (от 40 до 60 FPS в зависимости от места, на быстром процессоре). В игре F7 включает и выключает ограничение в любой момент.",
        "Uma imagem gerada entre duas do jogo: com 30 FPS (limite ligado) a tela mostra 60. DLSS-G: NVIDIA RTX 40/50. FSR 3: qualquer placa (RTX 20/30, AMD, Intel). Automática: DLSS-G se a placa tiver, senão FSR 3. Experimental: só faz diferença com o modo 60 FPS desligado, e a barra de vida e de stamina pode tremer (a imagem gerada inclui a interface). No jogo, F8 troca o modo (desligada, DLSS-G, FSR 3). Melhor com a tela a 60 ou 120 Hz, ou G-SYNC/FreeSync.": "Один сгенерированный кадр между двумя кадрами игры: при 30 FPS (с ограничением) на экране 60. DLSS-G: NVIDIA RTX 40/50. FSR 3: любая видеокарта (RTX 20/30, AMD, Intel). Автоматически: DLSS-G, если видеокарта поддерживает, иначе FSR 3. Экспериментально: заметно только с выключенным режимом 60 FPS, полосы здоровья и выносливости могут дрожать (сгенерированный кадр включает интерфейс). В игре F8 переключает режим (выкл., DLSS-G, FSR 3). Лучше всего с экраном 60 или 120 Гц или с G-SYNC/FreeSync.",
        "Resolução": "Разрешение",
        "O jogo renderiza em 1080p, como no PS4; a imagem é ampliada ou reduzida para a saída. Num monitor menor que a saída, a janela cabe na tela e a tela cheia usa o monitor todo.": "Игра рендерит в 1080p, как на PS4; изображение масштабируется под вывод. На мониторе меньше вывода окно умещается на экране, а полный экран занимает весь монитор.",
        "FSR 1 amplia com bordas nítidas (acima de 1080p).": "FSR 1 масштабирует с чёткими краями (выше 1080p).",
        "Nitidez (RCAS)": "Резкость (RCAS)",
        "Modo PS4 Pro": "Режим PS4 Pro",
        "Apresentar-se como PS4 Pro": "Представляться как PS4 Pro",
        "O jogo passa a oferecer, no menu Opções > Apresentação, o Modo Grafismo do PS4 Pro: Cinematográfico (1440p, mais detalhe) ou Desempenho. Mais pesado: no campo aberto mediu ~25 FPS contra ~38 no modo normal.": "Тогда игра предлагает в Настройках > Изображение графический режим PS4 Pro: Кинематографический (1440p, больше деталей) или Производительность. Тяжелее: ~25 FPS в открытом мире против ~38 обычно.",
        "Desempenho": "Производительность",
        "Culling sem a GPU (recomendado)": "Отсечение без GPU (рекомендуется)",
        "Desliga o culling de índices feito na GPU (técnica do Pink-shadPS4): mesma imagem e bem menos esperas pela GPU. No santuário: ~22 → ~28 FPS.": "Отключает отсечение по индексному буферу на GPU (Pink-shadPS4): та же картинка, гораздо меньше ожиданий GPU. Святилище: ~22 → ~28 FPS.",
        "Comandos Vulkan em thread própria (recomendado)": "Команды Vulkan в отдельном потоке (рекомендуется)",
        "Grava e envia os comandos da GPU em outra thread (cp_record_thread do Pink-shadPS4). Ponte do cânion no demo: ~24 → ~28 FPS. Desligue se notar travamentos.": "Записывает и отправляет команды GPU в другом потоке (cp_record_thread из Pink-shadPS4). Мост через каньон в демо: ~24 → ~28 FPS. Отключите, если игра зависает.",
        "Reflexos completos da água (acesso direto à memória)": "Полные отражения воды (прямой доступ к памяти)",
        "Deixa os shaders lerem tabelas da memória do jogo direto (como o Pink-shadPS4): o lago ondula e reflete até longe. Desligado ganha ~10% de FPS, mas a água longe fica mais lisa. Ao trocar, os shaders são compilados de novo na primeira vez.": "Позволяет шейдерам читать таблицы прямо из памяти игры (как в Pink-shadPS4): озеро покрывается рябью и отражает вдаль. Без этого FPS выше на ~10 %, но дальняя вода более плоская. После изменения шейдеры компилируются заново при первом запуске.",
        "Envio de trabalho à GPU": "Отправка работы на GPU",
        "Manda trabalho à GPU a cada 0,5 ms e lê resultados por um atalho (técnicas do Pink-shadPS4). Medido em NVIDIA (+10–15%); em AMD/Intel use \"Ligado\" para testar e volte para \"Automático\" se a tela ficar preta.": "Отправляет работу на GPU каждые 0,5 мс и читает результаты коротким путём (техники Pink-shadPS4). Проверено на NVIDIA (+10–15 %); на AMD/Intel выберите «Вкл.» для пробы и верните «Автоматически», если экран станет чёрным.",
        "Efeitos": "Эффекты",
        "O motion blur, o brilho e os filtros ficam no menu do próprio jogo (Opções > Apresentação).": "Размытие движения, яркость и фильтры находятся в меню самой игры (Настройки > Изображение).",
        "Tela": "Экран",
        "Apresentação": "Изображение",
        "Controles": "Управление",
        "Um controle (DualShock 4, DualSense, Xbox…) é usado automaticamente.": "Геймпад (DualShock 4, DualSense, Xbox…) используется автоматически.",
        "Controle": "Геймпад",
        "Controle preferido": "Предпочтительный геймпад",
        "Nome (ou parte) do controle a usar quando houver vários; vazio = o primeiro.": "Название (или его часть) геймпада, если подключено несколько; пусто = первый.",
        "Mouse": "Мышь",
        "Câmera no mouse": "Камера мышью",
        "Clique na janela do jogo para capturar o mouse; Esc solta. Botão esquerdo = R1 (agarrar), direito = □ (atacar), meio = L1. Remapeie com mouse.<entrada>= no sotc.ini.": "Щёлкните по окну игры, чтобы захватить мышь; Esc отпускает. Левая кнопка = R1 (захват), правая = □ (атака), средняя = L1. Переназначение: mouse.<input>= в sotc.ini.",
        "Sensibilidade": "Чувствительность",
        "Inverter o eixo vertical": "Инвертировать вертикальную ось",
        "Teclado (funciona junto com o controle)": "Клавиатура (работает вместе с геймпадом)",
        "Clique na tecla de uma ação e aperte a nova tecla (Esc cancela). Vale na próxima vez que o jogo abrir.": "Щёлкните по клавише действия и нажмите новую клавишу (Esc отменяет). Применяется при следующем запуске игры.",
        "O controle também pode ser remapeado no sotc.ini, por exemplo pad.circle=b (nomes de botão do SDL).": "Геймпад тоже можно переназначить в sotc.ini, например pad.circle=b (имена кнопок SDL).",
        "Nova tecla": "Новая клавиша",
        "Avançado": "Дополнительно",
        "Opções do lançador e diagnóstico.": "Настройки лаунчера и диагностика.",
        "Lançador": "Лаунчер",
        "Idioma do lançador": "Язык лаунчера",
        "Vale na próxima vez que o lançador abrir.": "Применяется при следующем открытии лаунчера.",
        "Fechar o lançador quando o jogo abrir": "Закрывать лаунчер при запуске игры",
        "Diagnóstico": "Диагностика",
        "FPS no registro (a cada 5 s)": "FPS в журнале (каждые 5 с)",
        "Leituras da GPU": "Чтение данных GPU",
        "Cvars do motor": "Переменные движка (cvars)",
        "Avançado: NOME=valor separados por espaço, acrescentados à linha de comando do jogo.": "Дополнительно: ИМЯ=значение через пробел, добавляются в командную строку игры.",
        "Variáveis extras": "Дополнительные переменные",
        "Pares NOME=valor separados por espaço (veja o README).": "Пары ИМЯ=значение через пробел (см. README).",
        "✗ Não há eboot.bin na pasta do jogo (Jogo e saves)": "✗ В папке игры нет eboot.bin (Игра и сохранения)",
        "✓ Módulos de som encontrados": "✓ Звуковые модули найдены",
        "⚠ Sem os módulos de som do seu console: o jogo fica mudo (Jogo e saves)": "⚠ Нет звуковых модулей с вашей консоли: в игре не будет звука (Игра и сохранения)",
        "• Sem DLC": "• Нет DLC",
        "Cache de shaders limpo. A próxima partida engasga alguns minutos enquanto ele é refeito.": "Кэш шейдеров очищен. При следующем запуске несколько минут будут подтормаживания, пока он восстанавливается.",
        "Jogar": "Играть",
        "Registro do jogo": "Журнал игры",
        "Configurar de novo": "Настроить заново",
        "JOGAR": "ИГРАТЬ",
        "Parar": "Остановить",
        "Versão": "Версия",
        "Pasta": "Папка",
        "Esc cancela": "Esc — отмена",
        "FPS desbloqueados": "FPS без ограничения",
        "30 FPS (como no PS4)": "30 FPS (как на PS4)",
        "AF 16x": "AF 16x",
        "tela cheia": "полный экран",
        "janela": "окно",
        "Pasta savedata/{} do shadPS4": "папка savedata/{} из shadPS4",
        "Escolher a pasta do jogo…": "Выберите папку игры…",
        "Pasta do jogo Shadow of the Colossus": "Папка игры Shadow of the Colossus",
        "Configurando…": "Настройка…",
        "Trocar a pasta do jogo…": "Сменить папку игры…",
        "Som pronto.": "Звук готов.",
        "Pasta com os seus jogos de PS4": "Папка с вашими играми PS4",
        "Procurando o jogo, os módulos de som e os saves neste PC…": "Поиск игры, звуковых модулей и сохранений на этом ПК…",
        "Nada novo encontrado.": "Ничего нового не найдено.",
        "Escolha a pasta do jogo com eboot.bin (CUSA08809 ou CUSA08034).": "Выберите папку игры с eboot.bin (CUSA08809 или CUSA08034).",
        "Preparando o jogo; ele abre na própria janela…": "Подготовка игры; она откроется в своём окне…",
        "Atalho criado na área de trabalho.": "Ярлык создан на рабочем столе.",
        "Escolha a pasta do jogo (Jogo e saves)": "Выберите папку игры (Игра и сохранения)",
        "{} · versão do jogo {}": "{} · версия игры {}",
        "✓ Saves em {}": "✓ Сохранения в {}",
        "• Ainda sem saves: o jogo cria em {}": "• Сохранений пока нет: игра создаст их в {}",
        "✓ DLC: {} instalada(s)": "✓ DLC: установлено {}",
        "✗ Nenhuma placa com Vulkan 1.3 (atualize o driver)": "✗ Видеокарта с Vulkan 1.3 не найдена (обновите драйвер)",
        "Save importado para {}.": "Сохранение импортировано в {}.",
        "Procurando o jogo neste PC…": "Поиск игры на этом ПК…",
        "Atualização: nenhuma pasta -UPDATE ou -patch": "Обновление: нет папки -UPDATE или -patch",
        "DLC: nenhuma encontrada na pasta do jogo": "DLC: не найдено в папке игры",
        "Som: pronto": "Звук: готов",
        "Som: módulos não encontrados — o jogo roda mudo": "Звук: модули не найдены — игра работает без звука",
        "Essa pasta não tem libSceNgs2.sprx e libSceUlt.sprx.": "В этой папке нет libSceNgs2.sprx и libSceUlt.sprx.",
        "save importado": "сохранение импортировано",
        "Configurado automaticamente: {}": "Настроено автоматически: {}",
        "Procurar…": "Обзор…",
        "Abrir": "Открыть",
        "Verificação": "Проверка готовности",
        "Ajustes rápidos": "Быстрые настройки",
        "Usar este jogo": "Использовать эту игру",
        "Adicionar pasta de jogos…": "Добавить папку с играми…",
        "Remover pasta": "Убрать папку",
        "Procurar no PC": "Искать на этом ПК",
        "Importar save do shadPS4…": "Импортировать сохранение shadPS4…",
        "Copia a pasta savedata/CUSA08809 (ou CUSA08034) do shadPS4 para cá.": "Копирует сюда папку savedata/CUSA08809 (или CUSA08034) из shadPS4.",
        "Restaurar as teclas padrão": "Восстановить клавиши по умолчанию",
        "Atalho na área de trabalho": "Ярлык на рабочем столе",
        "Pasta do port": "Папка порта",
        "Limpar cache de shaders": "Очистить кэш шейдеров",
        "Registro": "Журнал",
        "Copiar": "Копировать",
        "Limpar": "Очистить",
        "✓ {} versão {}: todos os modos disponíveis": "✓ {} версии {}: доступны все режимы",
        "⚠ {} versão {}: o port foi feito para {}; os modos não se aplicam": "⚠ {} версии {}: порт рассчитан на {}; режимы не применяются",
        "Escolha primeiro a pasta do jogo.": "Сначала выберите папку игры.",
        "✓ Placa de vídeo: {}": "✓ Видеокарта: {}",
        "Bem-vindo. Só falta dizer onde está o jogo.": "Добро пожаловать. Просто укажите, где находится игра.",
        "A pasta principal do jogo, como no shadPS4: as subpastas do jogo (CUSA08809 ou CUSA08034), da atualização (-UPDATE/-patch) e das DLCs são encontradas sozinhas.": "Основная папка игры, как в shadPS4: подпапки игры (CUSA08809 или CUSA08034), обновления (-UPDATE/-patch) и DLC находятся сами.",
        "Encontrado: {}   —   clique aqui para usar": "Найдено: {}   —   нажмите здесь, чтобы использовать",
        "Não achei o jogo (eboot.bin do CUSA08809 ou CUSA08034) em\n{}\n\nEscolha a pasta do seu dump.": "Игры (eboot.bin из CUSA08809 или CUSA08034) нет в\n{}\n\nВыберите папку вашего дампа.",
        "  (copiado do shadPS4)": "  (скопировано из shadPS4)",
        "Começar": "Начало",
        "Pastas da biblioteca: {}": "Папки библиотеки: {}",
        "nenhuma ainda": "пока нет",
        "Tirar {} da biblioteca? (nada é apagado do disco)": "Убрать {} из библиотеки? (с диска ничего не удаляется)",
        "jogo em {}": "игра в {}",
        "DLC em {}": "DLC в {}",
        "port nativo · Windows": "нативный порт · Windows",
        "geração de quadros": "генерация кадров",
        "Não foi possível importar o save: {}": "Не удалось импортировать сохранение: {}",
        "Jogo: {} (versão {})": "Игра: {} (версия {})",
        "Atualização: {} (ao lado do jogo)": "Обновление: {} (рядом с игрой)",
        "DLC: {} encontrada(s)": "DLC: найдено {}",
        "Saves: {}": "Сохранения: {}",
        "Escolher a pasta do som…": "Выберите папку звука…",
        "som (de {})": "звук (из {})",
        "Encontrei um save do jogo em\n{}\nImportar para o port?": "Найдено сохранение игры в\n{}\nИмпортировать его в порт?",
        "Aperte a tecla para: {}": "Нажмите клавишу для: {}",
        "Tecla não suportada: {}": "Неподдерживаемая клавиша: {}",
        "Já há saves em {}. Substituir? (uma cópia fica em {}.bak)": "В {} уже есть сохранения. Заменить? (копия останется в {}.bak)",
        "Não foi possível gravar as teclas no sotc.ini: {}": "Не удалось записать клавиши в sotc.ini: {}",
        "Não foi possível iniciar: {}": "Не удалось запустить: {}",
        "\n— o jogo terminou (código {}) —\n": "\n— игра завершилась (код {}) —\n",
        "O jogo está rodando.": "Игра запущена.",
    },
}

# Added after the first translation pass.
TRANSLATIONS['es']["60 FPS (sem o limite do jogo)"] = "60 FPS (sin el límite del juego)"
TRANSLATIONS['zh']["60 FPS (sem o limite do jogo)"] = "60 FPS（取消游戏限制）"
TRANSLATIONS['ko']["60 FPS (sem o limite do jogo)"] = "60 FPS (게임 제한 해제)"
TRANSLATIONS['ru']["60 FPS (sem o limite do jogo)"] = "60 FPS (без ограничения игры)"
TRANSLATIONS['es']["Ilimitado (acima de 60)"] = "Ilimitado (más de 60)"
TRANSLATIONS['zh']["Ilimitado (acima de 60)"] = "不限（高于 60）"
TRANSLATIONS['ko']["Ilimitado (acima de 60)"] = "무제한 (60 이상)"
TRANSLATIONS['ru']["Ilimitado (acima de 60)"] = "Без ограничения (выше 60)"
TRANSLATIONS['es']["30: o limite do próprio jogo, como no PS4 (a física é feita para ele). 60: sem o limite do jogo, no máximo 60 (40 a 60 conforme a região, num processador rápido). Ilimitado: acima de 60 em telas rápidas. Sem o limite, algumas cenas podem se comportar diferente. No jogo, F7 liga e desliga o limite de 30 a qualquer momento."] = "30: el límite del propio juego, como en PS4 (su física está hecha para él). 60: sin el límite del juego, como máximo 60 (40 a 60 según la zona, con un procesador rápido). Ilimitado: más de 60 en pantallas rápidas. Sin el límite, algunas escenas pueden comportarse distinto. En el juego, F7 activa y desactiva el límite de 30 en cualquier momento."
TRANSLATIONS['zh']["30: o limite do próprio jogo, como no PS4 (a física é feita para ele). 60: sem o limite do jogo, no máximo 60 (40 a 60 conforme a região, num processador rápido). Ilimitado: acima de 60 em telas rápidas. Sem o limite, algumas cenas podem se comportar diferente. No jogo, F7 liga e desliga o limite de 30 a qualquer momento."] = "30：游戏自身的限制，与 PS4 相同（物理效果按此设计）。60：取消游戏限制，最高 60（取决于区域，在快速处理器上为 40 到 60）。不限：在高刷新率屏幕上高于 60。取消限制后，某些场景的表现可能不同。游戏中可随时按 F7 开关 30 FPS 限制。"
TRANSLATIONS['ko']["30: o limite do próprio jogo, como no PS4 (a física é feita para ele). 60: sem o limite do jogo, no máximo 60 (40 a 60 conforme a região, num processador rápido). Ilimitado: acima de 60 em telas rápidas. Sem o limite, algumas cenas podem se comportar diferente. No jogo, F7 liga e desliga o limite de 30 a qualquer momento."] = "30: 게임 자체 제한, PS4와 동일 (물리가 이에 맞춰져 있음). 60: 게임 제한 해제, 최대 60 (빠른 CPU에서 지역에 따라 40~60). 무제한: 빠른 화면에서 60 이상. 제한이 없으면 일부 장면이 다르게 동작할 수 있습니다. 게임 중 F7로 30 제한을 언제든지 켜고 끌 수 있습니다."
TRANSLATIONS['ru']["30: o limite do próprio jogo, como no PS4 (a física é feita para ele). 60: sem o limite do jogo, no máximo 60 (40 a 60 conforme a região, num processador rápido). Ilimitado: acima de 60 em telas rápidas. Sem o limite, algumas cenas podem se comportar diferente. No jogo, F7 liga e desliga o limite de 30 a qualquer momento."] = "30: собственное ограничение игры, как на PS4 (под него сделана физика). 60: без ограничения игры, не больше 60 (от 40 до 60 в зависимости от места, на быстром процессоре). Без ограничения: выше 60 на быстрых экранах. Без ограничения некоторые сцены могут вести себя иначе. В игре F7 в любой момент включает и выключает ограничение 30."
TRANSLATIONS['es']["PlayStation (do jogo)"] = "PlayStation (los del juego)"
TRANSLATIONS['zh']["PlayStation (do jogo)"] = "PlayStation（游戏原版）"
TRANSLATIONS['ko']["PlayStation (do jogo)"] = "PlayStation (게임 기본)"
TRANSLATIONS['ru']["PlayStation (do jogo)"] = "PlayStation (как в игре)"
TRANSLATIONS['es']["Ícones dos botões"] = "Iconos de botones"
TRANSLATIONS['zh']["Ícones dos botões"] = "按键图标"
TRANSLATIONS['ko']["Ícones dos botões"] = "버튼 아이콘"
TRANSLATIONS['ru']["Ícones dos botões"] = "Значки кнопок"
TRANSLATIONS['es']["Os ícones que o jogo mostra nas dicas: os do PlayStation ou os do Xbox (A B X Y, LB/RB, LT/RT, Menu, View), desenhados para o port. Vale na próxima vez que o jogo abrir."] = "Los iconos que el juego muestra en sus indicaciones: los de PlayStation o los de Xbox (A B X Y, LB/RB, LT/RT, Menú, Vista), dibujados para el port. Se aplica la próxima vez que se abra el juego."
TRANSLATIONS['zh']["Os ícones que o jogo mostra nas dicas: os do PlayStation ou os do Xbox (A B X Y, LB/RB, LT/RT, Menu, View), desenhados para o port. Vale na próxima vez que o jogo abrir."] = "游戏提示中显示的图标：PlayStation 或 Xbox（A B X Y、LB/RB、LT/RT、菜单、视图），为本移植绘制。下次启动游戏时生效。"
TRANSLATIONS['ko']["Os ícones que o jogo mostra nas dicas: os do PlayStation ou os do Xbox (A B X Y, LB/RB, LT/RT, Menu, View), desenhados para o port. Vale na próxima vez que o jogo abrir."] = "게임 안내에 표시되는 아이콘: PlayStation 또는 Xbox (A B X Y, LB/RB, LT/RT, 메뉴, 보기), 포트용으로 그린 것. 다음 게임 실행 시 적용됩니다."
TRANSLATIONS['ru']["Os ícones que o jogo mostra nas dicas: os do PlayStation ou os do Xbox (A B X Y, LB/RB, LT/RT, Menu, View), desenhados para o port. Vale na próxima vez que o jogo abrir."] = "Значки, которые игра показывает в подсказках: PlayStation или Xbox (A B X Y, LB/RB, LT/RT, Меню, Просмотр), нарисованные для порта. Применяется при следующем запуске игры."
TRANSLATIONS['es']["Texturas em alta qualidade"] = "Texturas de alta calidad"
TRANSLATIONS['zh']["Texturas em alta qualidade"] = "高质量纹理"
TRANSLATIONS['ko']["Texturas em alta qualidade"] = "고품질 텍스처"
TRANSLATIONS['ru']["Texturas em alta qualidade"] = "Текстуры высокого качества"
TRANSLATIONS['es']["Ícone da janela do jogo"] = "Icono de la ventana del juego"
TRANSLATIONS['zh']["Ícone da janela do jogo"] = "游戏窗口图标"
TRANSLATIONS['ko']["Ícone da janela do jogo"] = "게임 창 아이콘"
TRANSLATIONS['ru']["Ícone da janela do jogo"] = "Значок окна игры"
TRANSLATIONS['es']["Escolher imagem…"] = "Elegir imagen…"
TRANSLATIONS['zh']["Escolher imagem…"] = "选择图片…"
TRANSLATIONS['ko']["Escolher imagem…"] = "이미지 선택…"
TRANSLATIONS['ru']["Escolher imagem…"] = "Выбрать изображение…"
TRANSLATIONS['es']["Usar o do jogo"] = "Usar el del juego"
TRANSLATIONS['zh']["Usar o do jogo"] = "使用游戏图标"
TRANSLATIONS['ko']["Usar o do jogo"] = "게임 아이콘 사용"
TRANSLATIONS['ru']["Usar o do jogo"] = "Значок игры"
TRANSLATIONS['es']["Imagem para o ícone da janela do jogo"] = "Imagen para el icono de la ventana del juego"
TRANSLATIONS['zh']["Imagem para o ícone da janela do jogo"] = "游戏窗口图标的图片"
TRANSLATIONS['ko']["Imagem para o ícone da janela do jogo"] = "게임 창 아이콘 이미지"
TRANSLATIONS['ru']["Imagem para o ícone da janela do jogo"] = "Изображение для значка окна игры"
TRANSLATIONS['es']["Imagens"] = "Imágenes"
TRANSLATIONS['zh']["Imagens"] = "图片"
TRANSLATIONS['ko']["Imagens"] = "이미지"
TRANSLATIONS['ru']["Imagens"] = "Изображения"
TRANSLATIONS['es']["Vazio: o ícone do próprio jogo. Ou escolha uma imagem sua (PNG/JPG): ela é recortada em quadrado no centro. Vale na próxima vez que o jogo abrir."] = "Vacío: el icono del propio juego. O elige una imagen tuya (PNG/JPG): se recorta en un cuadrado centrado. Se aplica la próxima vez que se abra el juego."
TRANSLATIONS['zh']["Vazio: o ícone do próprio jogo. Ou escolha uma imagem sua (PNG/JPG): ela é recortada em quadrado no centro. Vale na próxima vez que o jogo abrir."] = "留空：使用游戏自身的图标。或选择你自己的图片（PNG/JPG）：会居中裁剪为正方形。下次启动游戏时生效。"
TRANSLATIONS['ko']["Vazio: o ícone do próprio jogo. Ou escolha uma imagem sua (PNG/JPG): ela é recortada em quadrado no centro. Vale na próxima vez que o jogo abrir."] = "비워 두면 게임 자체 아이콘. 또는 직접 이미지를 선택 (PNG/JPG): 가운데를 정사각형으로 자릅니다. 다음 게임 실행 시 적용됩니다."
TRANSLATIONS['ru']["Vazio: o ícone do próprio jogo. Ou escolha uma imagem sua (PNG/JPG): ela é recortada em quadrado no centro. Vale na próxima vez que o jogo abrir."] = "Пусто: значок самой игры. Или выберите своё изображение (PNG/JPG): оно обрезается до квадрата по центру. Применяется при следующем запуске игры."
TRANSLATIONS['es']["Padrão"] = "Predeterminado"
TRANSLATIONS['zh']["Padrão"] = "默认"
TRANSLATIONS['ko']["Padrão"] = "기본값"
TRANSLATIONS['ru']["Padrão"] = "По умолчанию"
TRANSLATIONS['es']["Padrão: o desenho do port (o menino erguendo a espada). \"game\": o ícone do próprio jogo. Ou escolha uma imagem sua (PNG/JPG): ela é recortada em quadrado no centro. Vale na próxima vez que o jogo abrir."] = "Predeterminado: el dibujo del port (el chico alzando su espada). \"game\": el icono del propio juego. O elige una imagen tuya (PNG/JPG): se recorta en un cuadrado centrado. Se aplica la próxima vez que se abra el juego."
TRANSLATIONS['zh']["Padrão: o desenho do port (o menino erguendo a espada). \"game\": o ícone do próprio jogo. Ou escolha uma imagem sua (PNG/JPG): ela é recortada em quadrado no centro. Vale na próxima vez que o jogo abrir."] = "默认：本移植的图画（举剑的少年）。\"game\"：游戏自身的图标。或选择你自己的图片（PNG/JPG）：会居中裁剪为正方形。下次启动游戏时生效。"
TRANSLATIONS['ko']["Padrão: o desenho do port (o menino erguendo a espada). \"game\": o ícone do próprio jogo. Ou escolha uma imagem sua (PNG/JPG): ela é recortada em quadrado no centro. Vale na próxima vez que o jogo abrir."] = "기본값: 포트의 그림 (검을 든 소년). \"game\": 게임 자체 아이콘. 또는 직접 이미지를 선택 (PNG/JPG): 가운데를 정사각형으로 자릅니다. 다음 게임 실행 시 적용됩니다."
TRANSLATIONS['ru']["Padrão: o desenho do port (o menino erguendo a espada). \"game\": o ícone do próprio jogo. Ou escolha uma imagem sua (PNG/JPG): ela é recortada em quadrado no centro. Vale na próxima vez que o jogo abrir."] = "По умолчанию: рисунок порта (мальчик, поднимающий меч). \"game\": значок самой игры. Или выберите своё изображение (PNG/JPG): оно обрезается до квадрата по центру. Применяется при следующем запуске игры."

# Video memory use, wide screen vs PS4 Pro
TRANSLATIONS['es']['Econômico (placas de 4–6 GB)'] = 'Económico (tarjetas de 4–6 GB)'
TRANSLATIONS['zh']['Econômico (placas de 4–6 GB)'] = '节省（4–6 GB 显卡）'
TRANSLATIONS['ko']['Econômico (placas de 4–6 GB)'] = '절약 (4–6GB 그래픽카드)'
TRANSLATIONS['ru']['Econômico (placas de 4–6 GB)'] = 'Экономный (видеокарты 4–6 ГБ)'
TRANSLATIONS['es']['Alto (placas de 8–12 GB)'] = 'Alto (tarjetas de 8–12 GB)'
TRANSLATIONS['zh']['Alto (placas de 8–12 GB)'] = '高（8–12 GB 显卡）'
TRANSLATIONS['ko']['Alto (placas de 8–12 GB)'] = '높음 (8–12GB 그래픽카드)'
TRANSLATIONS['ru']['Alto (placas de 8–12 GB)'] = 'Высокий (видеокарты 8–12 ГБ)'
TRANSLATIONS['es']['Máximo (placas de 16 GB ou mais)'] = 'Máximo (tarjetas de 16 GB o más)'
TRANSLATIONS['zh']['Máximo (placas de 16 GB ou mais)'] = '最大（16 GB 及以上显卡）'
TRANSLATIONS['ko']['Máximo (placas de 16 GB ou mais)'] = '최대 (16GB 이상 그래픽카드)'
TRANSLATIONS['ru']['Máximo (placas de 16 GB ou mais)'] = 'Максимальный (видеокарты от 16 ГБ)'
TRANSLATIONS['es']['Uso de memória de vídeo'] = 'Uso de memoria de vídeo'
TRANSLATIONS['zh']['Uso de memória de vídeo'] = '显存使用'
TRANSLATIONS['ko']['Uso de memória de vídeo'] = '비디오 메모리 사용'
TRANSLATIONS['ru']['Uso de memória de vídeo'] = 'Использование видеопамяти'
TRANSLATIONS['es']['PS4 Pro desligado (tela larga)'] = 'PS4 Pro desactivado (pantalla ancha)'
TRANSLATIONS['zh']['PS4 Pro desligado (tela larga)'] = 'PS4 Pro 已关闭（宽屏）'
TRANSLATIONS['ko']['PS4 Pro desligado (tela larga)'] = 'PS4 Pro 꺼짐 (와이드 화면)'
TRANSLATIONS['ru']['PS4 Pro desligado (tela larga)'] = 'PS4 Pro выключен (широкий экран)'
TRANSLATIONS['es']['Até onde o jogo enche a memória da placa antes de liberar texturas e buffers. Padrão: libera a partir de 60%. Em placas de 8 GB ou mais, "Alto" ou "Máximo" evita recarregar texturas (menos engasgos). Se aparecer erro de falta de memória, volte um nível.'] = 'Hasta dónde el juego llena la memoria de la tarjeta antes de liberar texturas y búferes. Predeterminado: libera desde el 60%. En tarjetas de 8 GB o más, "Alto" o "Máximo" evita recargar texturas (menos tirones). Si aparece un error de falta de memoria, baja un nivel.'
TRANSLATIONS['zh']['Até onde o jogo enche a memória da placa antes de liberar texturas e buffers. Padrão: libera a partir de 60%. Em placas de 8 GB ou mais, "Alto" ou "Máximo" evita recarregar texturas (menos engasgos). Se aparecer erro de falta de memória, volte um nível.'] = '游戏在释放纹理和缓冲区之前可占用显存的程度。默认：从 60% 开始释放。8 GB 及以上显卡选"高"或"最大"可避免重复加载纹理（更少卡顿）。如出现显存不足错误，请降低一级。'
TRANSLATIONS['ko']['Até onde o jogo enche a memória da placa antes de liberar texturas e buffers. Padrão: libera a partir de 60%. Em placas de 8 GB ou mais, "Alto" ou "Máximo" evita recarregar texturas (menos engasgos). Se aparecer erro de falta de memória, volte um nível.'] = '텍스처와 버퍼를 해제하기 전에 게임이 그래픽카드 메모리를 얼마나 채울지 정합니다. 기본: 60%부터 해제. 8GB 이상 카드에서는 "높음" 또는 "최대"가 텍스처 재로딩을 줄입니다(끊김 감소). 메모리 부족 오류가 나면 한 단계 낮추세요.'
TRANSLATIONS['ru']['Até onde o jogo enche a memória da placa antes de liberar texturas e buffers. Padrão: libera a partir de 60%. Em placas de 8 GB ou mais, "Alto" ou "Máximo" evita recarregar texturas (menos engasgos). Se aparecer erro de falta de memória, volte um nível.'] = 'Насколько игра заполняет память видеокарты, прежде чем освобождать текстуры и буферы. По умолчанию: с 60%. На картах от 8 ГБ «Высокий» или «Максимальный» избавляет от повторной загрузки текстур (меньше рывков). При ошибке нехватки памяти понизьте на один уровень.'

# Volume
TRANSLATIONS['es']['300% (máximo)'] = '300% (máximo)'
TRANSLATIONS['zh']['300% (máximo)'] = '300%（最大）'
TRANSLATIONS['ko']['300% (máximo)'] = '300% (최대)'
TRANSLATIONS['ru']['300% (máximo)'] = '300% (максимум)'
TRANSLATIONS['es']['100% (original)'] = '100% (original)'
TRANSLATIONS['zh']['100% (original)'] = '100%（原始）'
TRANSLATIONS['ko']['100% (original)'] = '100% (원본)'
TRANSLATIONS['ru']['100% (original)'] = '100% (исходная)'
TRANSLATIONS['es']['Volume'] = 'Volumen'
TRANSLATIONS['zh']['Volume'] = '音量'
TRANSLATIONS['ko']['Volume'] = '볼륨'
TRANSLATIONS['ru']['Volume'] = 'Громкость'
TRANSLATIONS['es']['Aumenta o som do jogo, que sai baixo. Acima de 100% os picos são suavizados em vez de estourar. No jogo, o modo de alto-falante "TV" também deixa o som mais alto.'] = 'Sube el sonido del juego, que sale bajo. Por encima del 100% los picos se suavizan en lugar de saturar. En el juego, el modo de altavoz "TV" también suena más alto.'
TRANSLATIONS['zh']['Aumenta o som do jogo, que sai baixo. Acima de 100% os picos são suavizados em vez de estourar. No jogo, o modo de alto-falante "TV" também deixa o som mais alto.'] = '提高游戏音量（原本偏小）。超过 100% 时会柔化峰值，避免爆音。游戏内将扬声器模式设为"电视"也会更响。'
TRANSLATIONS['ko']['Aumenta o som do jogo, que sai baixo. Acima de 100% os picos são suavizados em vez de estourar. No jogo, o modo de alto-falante "TV" também deixa o som mais alto.'] = '작게 나오는 게임 소리를 키웁니다. 100%를 넘으면 피크를 부드럽게 눌러 찢어지지 않게 합니다. 게임에서 스피커 모드 "TV"도 소리가 더 큽니다.'
TRANSLATIONS['ru']['Aumenta o som do jogo, que sai baixo. Acima de 100% os picos são suavizados em vez de estourar. No jogo, o modo de alto-falante "TV" também deixa o som mais alto.'] = 'Повышает громкость игры, которая звучит тихо. Выше 100% пики смягчаются, а не обрезаются. В игре режим динамиков «ТВ» тоже громче.'

# Self-update (Oussama268)
TRANSLATIONS['es']['Procurar atualizações ao abrir'] = 'Buscar actualizaciones al abrir'
TRANSLATIONS['zh']['Procurar atualizações ao abrir'] = '启动时检查更新'
TRANSLATIONS['ko']['Procurar atualizações ao abrir'] = '시작할 때 업데이트 확인'
TRANSLATIONS['ru']['Procurar atualizações ao abrir'] = 'Проверять обновления при запуске'
TRANSLATIONS['es']['Pergunta antes de baixar. Saves, cache de shaders e sotc.ini são mantidos.'] = 'Pregunta antes de descargar. Se conservan las partidas, la caché de shaders y sotc.ini.'
TRANSLATIONS['zh']['Pergunta antes de baixar. Saves, cache de shaders e sotc.ini são mantidos.'] = '下载前会询问。存档、着色器缓存和 sotc.ini 会保留。'
TRANSLATIONS['ko']['Pergunta antes de baixar. Saves, cache de shaders e sotc.ini são mantidos.'] = '다운로드 전에 묻습니다. 세이브, 셰이더 캐시, sotc.ini는 유지됩니다.'
TRANSLATIONS['ru']['Pergunta antes de baixar. Saves, cache de shaders e sotc.ini são mantidos.'] = 'Спрашивает перед загрузкой. Сохранения, кэш шейдеров и sotc.ini сохраняются.'
TRANSLATIONS['es']['Procurar atualização'] = 'Buscar actualización'
TRANSLATIONS['zh']['Procurar atualização'] = '检查更新'
TRANSLATIONS['ko']['Procurar atualização'] = '업데이트 확인'
TRANSLATIONS['ru']['Procurar atualização'] = 'Проверить обновление'
TRANSLATIONS['es']['Há uma versão nova: v{new} (você tem v{cur}).\n\n{notes}\n\n'] = 'Hay una versión nueva: v{new} (tienes v{cur}).\n\n{notes}\n\n'
TRANSLATIONS['zh']['Há uma versão nova: v{new} (você tem v{cur}).\n\n{notes}\n\n'] = '有新版本：v{new}（当前 v{cur}）。\n\n{notes}\n\n'
TRANSLATIONS['ko']['Há uma versão nova: v{new} (você tem v{cur}).\n\n{notes}\n\n'] = '새 버전이 있습니다: v{new} (현재 v{cur}).\n\n{notes}\n\n'
TRANSLATIONS['ru']['Há uma versão nova: v{new} (você tem v{cur}).\n\n{notes}\n\n'] = 'Доступна новая версия: v{new} (у вас v{cur}).\n\n{notes}\n\n'
TRANSLATIONS['es']['Baixar e instalar agora? Saves, cache de shaders e sotc.ini são mantidos, e o lançador abre de novo sozinho.'] = '¿Descargar e instalar ahora? Se conservan las partidas, la caché de shaders y sotc.ini, y el lanzador se vuelve a abrir solo.'
TRANSLATIONS['zh']['Baixar e instalar agora? Saves, cache de shaders e sotc.ini são mantidos, e o lançador abre de novo sozinho.'] = '现在下载并安装吗？存档、着色器缓存和 sotc.ini 会保留，启动器会自动重新打开。'
TRANSLATIONS['ko']['Baixar e instalar agora? Saves, cache de shaders e sotc.ini são mantidos, e o lançador abre de novo sozinho.'] = '지금 다운로드하고 설치할까요? 세이브, 셰이더 캐시, sotc.ini는 유지되며 런처가 자동으로 다시 열립니다.'
TRANSLATIONS['ru']['Baixar e instalar agora? Saves, cache de shaders e sotc.ini são mantidos, e o lançador abre de novo sozinho.'] = 'Скачать и установить сейчас? Сохранения, кэш шейдеров и sotc.ini сохранятся, а лаунчер откроется сам.'
TRANSLATIONS['es']['Feche o jogo antes de atualizar.'] = 'Cierra el juego antes de actualizar.'
TRANSLATIONS['zh']['Feche o jogo antes de atualizar.'] = '请先关闭游戏再更新。'
TRANSLATIONS['ko']['Feche o jogo antes de atualizar.'] = '업데이트하기 전에 게임을 종료하세요.'
TRANSLATIONS['ru']['Feche o jogo antes de atualizar.'] = 'Закройте игру перед обновлением.'
TRANSLATIONS['es']['Instalando a atualização…'] = 'Instalando la actualización…'
TRANSLATIONS['zh']['Instalando a atualização…'] = '正在安装更新…'
TRANSLATIONS['ko']['Instalando a atualização…'] = '업데이트 설치 중…'
TRANSLATIONS['ru']['Instalando a atualização…'] = 'Установка обновления…'
TRANSLATIONS['es']['Procurando atualização…'] = 'Buscando actualización…'
TRANSLATIONS['zh']['Procurando atualização…'] = '正在检查更新…'
TRANSLATIONS['ko']['Procurando atualização…'] = '업데이트 확인 중…'
TRANSLATIONS['ru']['Procurando atualização…'] = 'Поиск обновления…'
TRANSLATIONS['es']['Abrir a página?'] = '¿Abrir la página?'
TRANSLATIONS['zh']['Abrir a página?'] = '打开页面？'
TRANSLATIONS['ko']['Abrir a página?'] = '페이지를 열까요?'
TRANSLATIONS['ru']['Abrir a página?'] = 'Открыть страницу?'
TRANSLATIONS['es']['Baixando a atualização: {} de {} MB'] = 'Descargando la actualización: {} de {} MB'
TRANSLATIONS['zh']['Baixando a atualização: {} de {} MB'] = '正在下载更新：{} / {} MB'
TRANSLATIONS['ko']['Baixando a atualização: {} de {} MB'] = '업데이트 다운로드 중: {} / {} MB'
TRANSLATIONS['ru']['Baixando a atualização: {} de {} MB'] = 'Загрузка обновления: {} из {} МБ'
TRANSLATIONS['es']['A atualização não foi instalada:\n{}'] = 'La actualización no se instaló:\n{}'
TRANSLATIONS['zh']['A atualização não foi instalada:\n{}'] = '更新未安装：\n{}'
TRANSLATIONS['ko']['A atualização não foi instalada:\n{}'] = '업데이트가 설치되지 않았습니다:\n{}'
TRANSLATIONS['ru']['A atualização não foi instalada:\n{}'] = 'Обновление не установлено:\n{}'
TRANSLATIONS['es']['Não foi possível procurar atualização:\n{}'] = 'No se pudo buscar actualización:\n{}'
TRANSLATIONS['zh']['Não foi possível procurar atualização:\n{}'] = '无法检查更新：\n{}'
TRANSLATIONS['ko']['Não foi possível procurar atualização:\n{}'] = '업데이트를 확인할 수 없습니다:\n{}'
TRANSLATIONS['ru']['Não foi possível procurar atualização:\n{}'] = 'Не удалось проверить обновление:\n{}'
TRANSLATIONS['es']['Você já tem a versão mais recente (v{}).'] = 'Ya tienes la versión más reciente (v{}).'
TRANSLATIONS['zh']['Você já tem a versão mais recente (v{}).'] = '已是最新版本（v{}）。'
TRANSLATIONS['ko']['Você já tem a versão mais recente (v{}).'] = '이미 최신 버전입니다 (v{}).'
TRANSLATIONS['ru']['Você já tem a versão mais recente (v{}).'] = 'У вас последняя версия (v{}).'
TRANSLATIONS['es']['A atualização falhou e a versão anterior foi mantida:\n{}'] = 'La actualización falló y se mantuvo la versión anterior:\n{}'
TRANSLATIONS['zh']['A atualização falhou e a versão anterior foi mantida:\n{}'] = '更新失败，已保留之前的版本：\n{}'
TRANSLATIONS['ko']['A atualização falhou e a versão anterior foi mantida:\n{}'] = '업데이트에 실패하여 이전 버전을 유지했습니다:\n{}'
TRANSLATIONS['ru']['A atualização falhou e a versão anterior foi mantida:\n{}'] = 'Обновление не удалось, предыдущая версия сохранена:\n{}'

# Far shadows (#178)
TRANSLATIONS['es']['Automático (ligado na NVIDIA, desligado na AMD/Intel)'] = 'Automático (activado en NVIDIA, desactivado en AMD/Intel)'
TRANSLATIONS['zh']['Automático (ligado na NVIDIA, desligado na AMD/Intel)'] = '自动（NVIDIA 开启，AMD/Intel 关闭）'
TRANSLATIONS['ko']['Automático (ligado na NVIDIA, desligado na AMD/Intel)'] = '자동 (NVIDIA 켜짐, AMD/Intel 꺼짐)'
TRANSLATIONS['ru']['Automático (ligado na NVIDIA, desligado na AMD/Intel)'] = 'Авто (вкл. на NVIDIA, выкл. на AMD/Intel)'
TRANSLATIONS['es']['Ligado (mais FPS; sombras distantes podem piscar)'] = 'Activado (más FPS; las sombras lejanas pueden parpadear)'
TRANSLATIONS['zh']['Ligado (mais FPS; sombras distantes podem piscar)'] = '开启（帧数更高；远处阴影可能闪烁）'
TRANSLATIONS['ko']['Ligado (mais FPS; sombras distantes podem piscar)'] = '켜짐 (FPS 증가, 먼 그림자가 깜빡일 수 있음)'
TRANSLATIONS['ru']['Ligado (mais FPS; sombras distantes podem piscar)'] = 'Вкл. (больше FPS; дальние тени могут мерцать)'
TRANSLATIONS['es']['Desligado (sombras sem piscar)'] = 'Desactivado (sombras sin parpadeo)'
TRANSLATIONS['zh']['Desligado (sombras sem piscar)'] = '关闭（阴影不闪烁）'
TRANSLATIONS['ko']['Desligado (sombras sem piscar)'] = '꺼짐 (그림자 깜빡임 없음)'
TRANSLATIONS['ru']['Desligado (sombras sem piscar)'] = 'Выкл. (тени не мерцают)'
TRANSLATIONS['es']['Sombras distantes'] = 'Sombras lejanas'
TRANSLATIONS['zh']['Sombras distantes'] = '远处阴影'
TRANSLATIONS['ko']['Sombras distantes'] = '먼 그림자'
TRANSLATIONS['ru']['Sombras distantes'] = 'Дальние тени'
TRANSLATIONS['es']['Redesenha as sombras distantes do sol só a cada dois quadros e reaproveita no outro: um pouco mais de FPS (~0,5%), mas elas piscam ao longe (AMD e NVIDIA GTX 1080, RTX 40/50). Por isso vem desligado.'] = 'Redibuja las sombras lejanas del sol solo cada dos fotogramas y las reutiliza en el otro: un poco más de FPS (~0,5%), pero parpadean a lo lejos (AMD y NVIDIA GTX 1080, RTX 40/50). Por eso viene desactivado.'
TRANSLATIONS['zh']['Redesenha as sombras distantes do sol só a cada dois quadros e reaproveita no outro: um pouco mais de FPS (~0,5%), mas elas piscam ao longe (AMD e NVIDIA GTX 1080, RTX 40/50). Por isso vem desligado.'] = '远处的太阳阴影每两帧才重绘一次，中间一帧复用：帧数略高（约 0.5%），但远处阴影会闪烁（AMD 以及 NVIDIA GTX 1080、RTX 40/50）。因此默认关闭。'
TRANSLATIONS['ko']['Redesenha as sombras distantes do sol só a cada dois quadros e reaproveita no outro: um pouco mais de FPS (~0,5%), mas elas piscam ao longe (AMD e NVIDIA GTX 1080, RTX 40/50). Por isso vem desligado.'] = '먼 태양 그림자를 두 프레임마다 한 번만 다시 그리고 그 사이에는 재사용합니다: FPS가 조금 오르지만(약 0.5%) 먼 그림자가 깜빡입니다(AMD, NVIDIA GTX 1080, RTX 40/50). 그래서 기본은 꺼짐입니다.'
TRANSLATIONS['ru']['Redesenha as sombras distantes do sol só a cada dois quadros e reaproveita no outro: um pouco mais de FPS (~0,5%), mas elas piscam ao longe (AMD e NVIDIA GTX 1080, RTX 40/50). Por isso vem desligado.'] = 'Дальние солнечные тени перерисовываются только через кадр, а между ними используются повторно: чуть больше FPS (~0,5%), но вдали они мерцают (AMD и NVIDIA GTX 1080, RTX 40/50). Поэтому по умолчанию выключено.'
# Frame generation: FSR 3 marked experimental (tested on an RTX 3060, 2026-10-21).
TRANSLATIONS['es']['AMD FSR 3 (experimental)'] = 'AMD FSR 3 (experimental)'
TRANSLATIONS['es']['FSR 3 é experimental: numa RTX 3060 a taxa real do jogo caiu (24-30 FPS em vez de 40-50), com mais travadas e falhas na imagem. DLSS-G só funciona nas RTX 40/50: nas outras placas ela fica desligada e o F8 passa para FSR 3.'] = 'FSR 3 es experimental: en una RTX 3060 la tasa real del juego bajó (24-30 FPS en vez de 40-50), con más tirones y fallos de imagen. DLSS-G solo funciona en las RTX 40/50: en otras tarjetas queda desactivada y F8 pasa a FSR 3.'
TRANSLATIONS['zh']['AMD FSR 3 (experimental)'] = 'AMD FSR 3（实验性）'
TRANSLATIONS['zh']['FSR 3 é experimental: numa RTX 3060 a taxa real do jogo caiu (24-30 FPS em vez de 40-50), com mais travadas e falhas na imagem. DLSS-G só funciona nas RTX 40/50: nas outras placas ela fica desligada e o F8 passa para FSR 3.'] = 'FSR 3 为实验性功能：在 RTX 3060 上游戏的实际帧率下降（24-30 FPS，而不是 40-50），卡顿和画面错误更多。DLSS-G 仅支持 RTX 40/50：在其他显卡上保持关闭，F8 会切换到 FSR 3。'
TRANSLATIONS['ko']['AMD FSR 3 (experimental)'] = 'AMD FSR 3 (실험적)'
TRANSLATIONS['ko']['FSR 3 é experimental: numa RTX 3060 a taxa real do jogo caiu (24-30 FPS em vez de 40-50), com mais travadas e falhas na imagem. DLSS-G só funciona nas RTX 40/50: nas outras placas ela fica desligada e o F8 passa para FSR 3.'] = 'FSR 3은 실험적 기능입니다: RTX 3060에서 게임의 실제 프레임이 떨어졌고(40-50 대신 24-30 FPS) 끊김과 화면 오류가 늘었습니다. DLSS-G는 RTX 40/50에서만 작동합니다: 다른 그래픽카드에서는 꺼진 상태로 남고 F8은 FSR 3으로 바뀝니다.'
TRANSLATIONS['ru']['AMD FSR 3 (experimental)'] = 'AMD FSR 3 (экспериментально)'
TRANSLATIONS['ru']['FSR 3 é experimental: numa RTX 3060 a taxa real do jogo caiu (24-30 FPS em vez de 40-50), com mais travadas e falhas na imagem. DLSS-G só funciona nas RTX 40/50: nas outras placas ela fica desligada e o F8 passa para FSR 3.'] = 'FSR 3 экспериментальная: на RTX 3060 реальная частота кадров игры упала (24-30 FPS вместо 40-50), рывков и ошибок изображения стало больше. DLSS-G работает только на RTX 40/50: на других видеокартах она остаётся выключенной, а F8 переключает на FSR 3.'
TRANSLATIONS['es']['NVIDIA DLSS (experimental)'] = 'NVIDIA DLSS (experimental)'
TRANSLATIONS['zh']['NVIDIA DLSS (experimental)'] = 'NVIDIA DLSS（实验性）'
TRANSLATIONS['ko']['NVIDIA DLSS (experimental)'] = 'NVIDIA DLSS (실험적)'
TRANSLATIONS['ru']['NVIDIA DLSS (experimental)'] = 'NVIDIA DLSS (экспериментально)'

# Linux-native launcher texts (item 4).
TRANSLATIONS['es']['Automático (como o sistema estiver configurado)'] = 'Automático (como esté configurado el sistema)'
TRANSLATIONS['zh']['Automático (como o sistema estiver configurado)'] = '自动（按系统当前配置）'
TRANSLATIONS['ko']['Automático (como o sistema estiver configurado)'] = '자동 (시스템 설정에 따라)'
TRANSLATIONS['ru']['Automático (como o sistema estiver configurado)'] = 'Автоматически (как настроена система)'

TRANSLATIONS['es']['HDR (HDR do sistema ligado)'] = 'HDR (HDR del sistema activado)'
TRANSLATIONS['zh']['HDR (HDR do sistema ligado)'] = 'HDR（系统 HDR 已开启）'
TRANSLATIONS['ko']['HDR (HDR do sistema ligado)'] = 'HDR (시스템 HDR 켜짐)'
TRANSLATIONS['ru']['HDR (HDR do sistema ligado)'] = 'HDR (HDR системы включён)'

TRANSLATIONS['es']['Saída HDR10 e a renderização HDR do jogo. Ligue o HDR nas configurações do sistema antes de jogar.'] = 'Salida HDR10 y el renderizado HDR del juego. Activa el HDR en los ajustes del sistema antes de jugar.'
TRANSLATIONS['zh']['Saída HDR10 e a renderização HDR do jogo. Ligue o HDR nas configurações do sistema antes de jogar.'] = 'HDR10 输出和游戏自身的 HDR 渲染。请在游玩前在系统设置中开启 HDR。'
TRANSLATIONS['ko']['Saída HDR10 e a renderização HDR do jogo. Ligue o HDR nas configurações do sistema antes de jogar.'] = 'HDR10 출력 및 게임 자체 HDR 렌더링입니다. 플레이하기 전에 시스템 설정에서 HDR을 켜세요.'
TRANSLATIONS['ru']['Saída HDR10 e a renderização HDR do jogo. Ligue o HDR nas configurações do sistema antes de jogar.'] = 'Вывод HDR10 и собственный HDR-рендеринг игры. Включите HDR в настройках системы перед запуском.'

TRANSLATIONS['es']['Saída HDR10 a partir da imagem do jogo. Precisa de HDR ligado no sistema (Wayland/compositor) e de um monitor HDR; sem isso nada muda. Ajustes: SOTC_HDR_PAPER e SOTC_HDR_GAIN em "Variáveis extras".'] = 'Salida HDR10 a partir de la imagen del juego. Necesita HDR activado en el sistema (Wayland/compositor) y un monitor HDR; si no, nada cambia. Ajustes: SOTC_HDR_PAPER y SOTC_HDR_GAIN en "Variables extra".'
TRANSLATIONS['zh']['Saída HDR10 a partir da imagem do jogo. Precisa de HDR ligado no sistema (Wayland/compositor) e de um monitor HDR; sem isso nada muda. Ajustes: SOTC_HDR_PAPER e SOTC_HDR_GAIN em "Variáveis extras".'] = '从游戏画面输出 HDR10。需要在系统（Wayland/合成器）中开启 HDR 并使用 HDR 显示器；否则不会有任何变化。调节项："额外变量"中的 SOTC_HDR_PAPER 和 SOTC_HDR_GAIN。'
TRANSLATIONS['ko']['Saída HDR10 a partir da imagem do jogo. Precisa de HDR ligado no sistema (Wayland/compositor) e de um monitor HDR; sem isso nada muda. Ajustes: SOTC_HDR_PAPER e SOTC_HDR_GAIN em "Variáveis extras".'] = '게임 화면에서 HDR10을 출력합니다. 시스템(Wayland/컴포지터)에서 HDR이 켜져 있어야 하고 HDR 모니터가 필요합니다. 그렇지 않으면 변화가 없습니다. 조정: "추가 변수"의 SOTC_HDR_PAPER 및 SOTC_HDR_GAIN.'
TRANSLATIONS['ru']['Saída HDR10 a partir da imagem do jogo. Precisa de HDR ligado no sistema (Wayland/compositor) e de um monitor HDR; sem isso nada muda. Ajustes: SOTC_HDR_PAPER e SOTC_HDR_GAIN em "Variáveis extras".'] = 'Вывод HDR10 из изображения игры. Требуется включённый HDR в системе (Wayland/композитор) и HDR-монитор; иначе ничего не изменится. Настройка: SOTC_HDR_PAPER и SOTC_HDR_GAIN в «Дополнительных переменных».'

TRANSLATIONS['es']['O jogo mistura o som em 7.1. Automático deixa o sistema (PipeWire/PulseAudio) adaptar ao seu dispositivo. Estéreo 2.0 e Surround 5.1 fazem a mistura no próprio port (padrão ITU, sem estourar); use Estéreo se o som sair baixo ou faltando vozes em fones e caixas comuns. 7.1 manda os 8 canais como estão. Vale na próxima vez que o jogo abrir.'] = 'El juego mezcla el sonido en 7.1. Automático deja que el sistema (PipeWire/PulseAudio) lo adapte a tu dispositivo. Estéreo 2.0 y Surround 5.1 hacen la mezcla en el propio port (coeficientes ITU, sin distorsión); elige Estéreo si el sonido sale bajo o faltan voces en auriculares o altavoces normales. 7.1 envía los 8 canales tal cual. Se aplica la próxima vez que se abra el juego.'
TRANSLATIONS['zh']['O jogo mistura o som em 7.1. Automático deixa o sistema (PipeWire/PulseAudio) adaptar ao seu dispositivo. Estéreo 2.0 e Surround 5.1 fazem a mistura no próprio port (padrão ITU, sem estourar); use Estéreo se o som sair baixo ou faltando vozes em fones e caixas comuns. 7.1 manda os 8 canais como estão. Vale na próxima vez que o jogo abrir.'] = '游戏以 7.1 混音。自动会让系统（PipeWire/PulseAudio）适配你的设备。立体声 2.0 和环绕 5.1 由移植版自行混音（ITU 标准，不爆音）；如果耳机或普通音箱声音小或缺少人声，请选择立体声。7.1 按原样输出 8 个声道。下次启动游戏时生效。'
TRANSLATIONS['ko']['O jogo mistura o som em 7.1. Automático deixa o sistema (PipeWire/PulseAudio) adaptar ao seu dispositivo. Estéreo 2.0 e Surround 5.1 fazem a mistura no próprio port (padrão ITU, sem estourar); use Estéreo se o som sair baixo ou faltando vozes em fones e caixas comuns. 7.1 manda os 8 canais como estão. Vale na próxima vez que o jogo abrir.'] = '게임은 소리를 7.1로 믹싱합니다. 자동은 시스템(PipeWire/PulseAudio)이 장치에 맞추게 합니다. 스테레오 2.0과 서라운드 5.1은 포트 자체에서 다운믹스(ITU 계수, 클리핑 없음)합니다. 헤드폰이나 일반 스피커에서 소리가 작거나 목소리가 빠지면 스테레오를 선택하세요. 7.1은 8채널을 그대로 보냅니다. 다음 게임 실행 때 적용됩니다.'
TRANSLATIONS['ru']['O jogo mistura o som em 7.1. Automático deixa o sistema (PipeWire/PulseAudio) adaptar ao seu dispositivo. Estéreo 2.0 e Surround 5.1 fazem a mistura no próprio port (padrão ITU, sem estourar); use Estéreo se o som sair baixo ou faltando vozes em fones e caixas comuns. 7.1 manda os 8 canais como estão. Vale na próxima vez que o jogo abrir.'] = 'Игра микширует звук в 7.1. «Автоматически» позволяет системе (PipeWire/PulseAudio) адаптировать его под ваше устройство. Стерео 2.0 и Surround 5.1 сводятся самим портом (коэффициенты ITU, без клиппинга); выберите Стерео, если в наушниках или обычных колонках звук тихий или пропадают голоса. 7.1 передаёт 8 каналов как есть. Применяется при следующем запуске игры.'

TRANSLATIONS['es']['Nome (ou parte) do dispositivo de som, por exemplo "Headset" ou "TV"; vazio = o padrão do sistema. O registro do jogo lista os nomes (linhas "audio device").'] = 'Nombre (o parte) del dispositivo de sonido, p. ej. "Headset" o "TV"; vacío = el predeterminado del sistema. El registro del juego lista los nombres (líneas "audio device").'
TRANSLATIONS['zh']['Nome (ou parte) do dispositivo de som, por exemplo "Headset" ou "TV"; vazio = o padrão do sistema. O registro do jogo lista os nomes (linhas "audio device").'] = '音频设备的名称（或部分名称），例如 "Headset" 或 "TV"；留空表示使用系统默认设备。游戏日志会列出设备名称（"audio device" 行）。'
TRANSLATIONS['ko']['Nome (ou parte) do dispositivo de som, por exemplo "Headset" ou "TV"; vazio = o padrão do sistema. O registro do jogo lista os nomes (linhas "audio device").'] = '오디오 장치 이름(또는 일부), 예: "Headset" 또는 "TV"; 비워 두면 시스템 기본값입니다. 게임 로그에 이름이 나옵니다("audio device" 줄).'
TRANSLATIONS['ru']['Nome (ou parte) do dispositivo de som, por exemplo "Headset" ou "TV"; vazio = o padrão do sistema. O registro do jogo lista os nomes (linhas "audio device").'] = 'Название (или его часть) аудиоустройства, например «Headset» или «TV»; пусто — системное устройство по умолчанию. Список названий есть в журнале игры (строки «audio device»).'

TRANSLATIONS['es']['Desde a 0.75 o port tem um mixer de som embutido e o jogo tem som sem nada do console. Se mesmo assim estiver mudo, confira o volume do jogo e do sistema e o dispositivo de saída. Os módulos libSceNgs2 e libSceUlt do seu console continuam opcionais (com eles o som é o do firmware).'] = 'Desde la 0.75 el port tiene un mezclador de sonido integrado y el juego tiene sonido sin nada de la consola. Si aun así está mudo, revisa el volumen del juego y del sistema y el dispositivo de salida. Los módulos libSceNgs2 y libSceUlt de tu consola siguen siendo opcionales (con ellos el firmware reproduce el sonido).'
TRANSLATIONS['zh']['Desde a 0.75 o port tem um mixer de som embutido e o jogo tem som sem nada do console. Se mesmo assim estiver mudo, confira o volume do jogo e do sistema e o dispositivo de saída. Os módulos libSceNgs2 e libSceUlt do seu console continuam opcionais (com eles o som é o do firmware).'] = '从 0.75 起移植版内置了混音器，无需主机文件即可播放声音。如果仍然静音，请检查游戏与系统音量以及输出设备。主机的 libSceNgs2 和 libSceUlt 模块仍为可选（使用它们时由固件播放声音）。'
TRANSLATIONS['ko']['Desde a 0.75 o port tem um mixer de som embutido e o jogo tem som sem nada do console. Se mesmo assim estiver mudo, confira o volume do jogo e do sistema e o dispositivo de saída. Os módulos libSceNgs2 e libSceUlt do seu console continuam opcionais (com eles o som é o do firmware).'] = '0.75부터 포트에 자체 사운드 믹서가 내장되어 콘솔 파일 없이도 소리가 납니다. 그래도 소리가 나지 않으면 게임과 시스템 음량 및 출력 장치를 확인하세요. 콘솔의 libSceNgs2 및 libSceUlt 모듈은 계속 선택 사항입니다(사용 시 펌웨어가 소리를 재생합니다).'
TRANSLATIONS['ru']['Desde a 0.75 o port tem um mixer de som embutido e o jogo tem som sem nada do console. Se mesmo assim estiver mudo, confira o volume do jogo e do sistema e o dispositivo de saída. Os módulos libSceNgs2 e libSceUlt do seu console continuam opcionais (com eles o som é o do firmware).'] = 'Начиная с версии 0.75 в порт встроен звуковой микшер, и звук работает без файлов консоли. Если звука всё равно нет, проверьте громкость игры и системы и устройство вывода. Модули libSceNgs2 и libSceUlt от вашей консоли остаются необязательными (с ними звук воспроизводит прошивка).'

TRANSLATIONS['es']['Escolha o Modo de jogo Normal, Leve ou Pro, ou 30 FPS. Feche programas por cima do jogo (OBS, gravação de tela, overlays extras). Em placas com pouca memória, use "Uso de memória de vídeo" Econômico.'] = 'Elige el Modo de juego Normal, Ligero o Pro, o 30 FPS. Cierra programas superpuestos al juego (OBS, grabación de pantalla, overlays extra). En tarjetas con poca memoria, pon "Uso de memoria de vídeo" en Económico.'
TRANSLATIONS['zh']['Escolha o Modo de jogo Normal, Leve ou Pro, ou 30 FPS. Feche programas por cima do jogo (OBS, gravação de tela, overlays extras). Em placas com pouca memória, use "Uso de memória de vídeo" Econômico.'] = '请选择普通、轻量或 Pro 游戏模式，或 30 FPS。关闭覆盖在游戏上的程序（OBS、录屏软件、额外叠加层）。显存较小的显卡请将“显存使用”设为节能。'
TRANSLATIONS['ko']['Escolha o Modo de jogo Normal, Leve ou Pro, ou 30 FPS. Feche programas por cima do jogo (OBS, gravação de tela, overlays extras). Em placas com pouca memória, use "Uso de memória de vídeo" Econômico.'] = '일반, 라이트 또는 Pro 게임 모드나 30 FPS를 선택하세요. 게임 위에 뜨는 프로그램(OBS, 화면 녹화, 추가 오버레이)을 닫으세요. 메모리가 적은 그래픽카드에서는 "비디오 메모리 사용"을 절약으로 설정하세요.'
TRANSLATIONS['ru']['Escolha o Modo de jogo Normal, Leve ou Pro, ou 30 FPS. Feche programas por cima do jogo (OBS, gravação de tela, overlays extras). Em placas com pouca memória, use "Uso de memória de vídeo" Econômico.'] = 'Выберите игровой режим Обычный, Лёгкий или Pro, либо 30 FPS. Закройте программы поверх игры (OBS, запись экрана, лишние оверлеи). На видеокартах с небольшим объёмом памяти установите «Использование видеопамяти» на Экономный.'
TRANSLATIONS['es']['Texturas'] = 'Texturas'
TRANSLATIONS['es']['Alta (estável)'] = 'Alta (estable)'
TRANSLATIONS['es']['Máxima (nítida, experimental no modo Pro)'] = 'Máxima (nítida, experimental en modo Pro)'
TRANSLATIONS['zh']['Texturas'] = '纹理'
TRANSLATIONS['zh']['Alta (estável)'] = '高（稳定）'
TRANSLATIONS['zh']['Máxima (nítida, experimental no modo Pro)'] = '最高（清晰，Pro 模式下为实验性）'
TRANSLATIONS['ko']['Texturas'] = '텍스처'
TRANSLATIONS['ko']['Alta (estável)'] = '높음 (안정)'
TRANSLATIONS['ko']['Máxima (nítida, experimental no modo Pro)'] = '최고 (선명, Pro 모드에서 실험적)'
TRANSLATIONS['ru']['Texturas'] = 'Текстуры'
TRANSLATIONS['ru']['Alta (estável)'] = 'Высокое (стабильно)'
TRANSLATIONS['ru']['Máxima (nítida, pode fechar no modo Pro)'] = 'Максимальное (чётко, может вылететь в режиме Pro)'
TRANSLATIONS['es']['Desligada'] = 'Desactivada'
TRANSLATIONS['zh']['Desligada'] = '关闭'
TRANSLATIONS['ko']['Desligada'] = '끄기'
TRANSLATIONS['ru']['Desligada'] = 'Выкл.'
# Launch check: too little commit memory for the guest pool (issue #95).
TRANSLATIONS['es']['O Windows só tem {:.1f} GB livres para programas (RAM + arquivo de paginação). O jogo reserva cerca de 6 GB ao abrir e precisa de mais alguns GB depois; com menos, ele fecha logo no início (erro 1455 no log).\n\nPara resolver: Iniciar → "Ajustar a aparência e o desempenho do Windows" → Avançado → Memória virtual → Alterar… → marque "Gerenciar automaticamente o tamanho do arquivo de paginação" (ou defina pelo menos 16 GB) e reinicie o PC. Fechar navegadores e outros programas grandes também ajuda.\n\nAbrir o jogo mesmo assim?'] = 'Windows solo tiene {:.1f} GB libres para programas (RAM + archivo de paginación). El juego reserva unos 6 GB al abrirse y necesita algunos GB más después; con menos, se cierra al empezar (error 1455 en el registro).\n\nPara solucionarlo: Inicio → "Ajustar la apariencia y el rendimiento de Windows" → Opciones avanzadas → Memoria virtual → Cambiar… → marca "Administrar automáticamente el tamaño del archivo de paginación" (o pon al menos 16 GB) y reinicia el PC. Cerrar navegadores y otros programas grandes también ayuda.\n\n¿Abrir el juego de todos modos?'
TRANSLATIONS['zh']['O Windows só tem {:.1f} GB livres para programas (RAM + arquivo de paginação). O jogo reserva cerca de 6 GB ao abrir e precisa de mais alguns GB depois; com menos, ele fecha logo no início (erro 1455 no log).\n\nPara resolver: Iniciar → "Ajustar a aparência e o desempenho do Windows" → Avançado → Memória virtual → Alterar… → marque "Gerenciar automaticamente o tamanho do arquivo de paginação" (ou defina pelo menos 16 GB) e reinicie o PC. Fechar navegadores e outros programas grandes também ajuda.\n\nAbrir o jogo mesmo assim?'] = 'Windows 只剩 {:.1f} GB 可供程序使用（内存 + 页面文件）。游戏启动时会预留约 6 GB，之后还需要几 GB；不足时会在开头直接关闭（日志中为错误 1455）。\n\n解决方法：开始 →“调整 Windows 的外观和性能”→ 高级 → 虚拟内存 → 更改… → 勾选“自动管理所有驱动器的分页文件大小”（或至少设置 16 GB），然后重启电脑。关闭浏览器和其他大型程序也有帮助。\n\n仍要启动游戏吗？'
TRANSLATIONS['ko']['O Windows só tem {:.1f} GB livres para programas (RAM + arquivo de paginação). O jogo reserva cerca de 6 GB ao abrir e precisa de mais alguns GB depois; com menos, ele fecha logo no início (erro 1455 no log).\n\nPara resolver: Iniciar → "Ajustar a aparência e o desempenho do Windows" → Avançado → Memória virtual → Alterar… → marque "Gerenciar automaticamente o tamanho do arquivo de paginação" (ou defina pelo menos 16 GB) e reinicie o PC. Fechar navegadores e outros programas grandes também ajuda.\n\nAbrir o jogo mesmo assim?'] = 'Windows에서 프로그램이 쓸 수 있는 메모리(RAM + 페이징 파일)가 {:.1f} GB밖에 없습니다. 게임은 시작할 때 약 6 GB를 예약하고 그 뒤에 몇 GB가 더 필요합니다. 부족하면 시작하자마자 종료됩니다(로그의 오류 1455).\n\n해결 방법: 시작 → "Windows의 모양 및 성능 조정" → 고급 → 가상 메모리 → 변경… → "모든 드라이브에 대한 페이징 파일 크기 자동 관리"를 선택(또는 16 GB 이상 설정)하고 PC를 다시 시작하세요. 브라우저와 다른 큰 프로그램을 닫는 것도 도움이 됩니다.\n\n그래도 게임을 시작할까요?'
TRANSLATIONS['ru']['O Windows só tem {:.1f} GB livres para programas (RAM + arquivo de paginação). O jogo reserva cerca de 6 GB ao abrir e precisa de mais alguns GB depois; com menos, ele fecha logo no início (erro 1455 no log).\n\nPara resolver: Iniciar → "Ajustar a aparência e o desempenho do Windows" → Avançado → Memória virtual → Alterar… → marque "Gerenciar automaticamente o tamanho do arquivo de paginação" (ou defina pelo menos 16 GB) e reinicie o PC. Fechar navegadores e outros programas grandes também ajuda.\n\nAbrir o jogo mesmo assim?'] = 'Windows может выделить программам только {:.1f} ГБ (ОЗУ + файл подкачки). При запуске игра резервирует около 6 ГБ и потом требует ещё несколько ГБ; при нехватке она закрывается сразу после запуска (ошибка 1455 в журнале).\n\nКак исправить: Пуск → «Настройка представления и производительности системы» → Дополнительно → Виртуальная память → Изменить… → отметьте «Автоматически выбирать объём файла подкачки» (или задайте не меньше 16 ГБ) и перезагрузите ПК. Также помогает закрыть браузеры и другие большие программы.\n\nВсё равно запустить игру?'
TRANSLATIONS['es']['NVIDIA DLSS (experimental)'] = 'NVIDIA DLSS (experimental)'
TRANSLATIONS['zh']['NVIDIA DLSS (experimental)'] = 'NVIDIA DLSS（实验性）'
TRANSLATIONS['ko']['NVIDIA DLSS (experimental)'] = 'NVIDIA DLSS (실험적)'
TRANSLATIONS['ru']['NVIDIA DLSS (experimental)'] = 'NVIDIA DLSS (экспериментально)'

# Linux-native launcher texts (item 4).
TRANSLATIONS['es']['Automático (como o sistema estiver configurado)'] = 'Automático (como esté configurado el sistema)'
TRANSLATIONS['zh']['Automático (como o sistema estiver configurado)'] = '自动（按系统当前配置）'
TRANSLATIONS['ko']['Automático (como o sistema estiver configurado)'] = '자동 (시스템 설정에 따라)'
TRANSLATIONS['ru']['Automático (como o sistema estiver configurado)'] = 'Автоматически (как настроена система)'

TRANSLATIONS['es']['HDR (HDR do sistema ligado)'] = 'HDR (HDR del sistema activado)'
TRANSLATIONS['zh']['HDR (HDR do sistema ligado)'] = 'HDR（系统 HDR 已开启）'
TRANSLATIONS['ko']['HDR (HDR do sistema ligado)'] = 'HDR (시스템 HDR 켜짐)'
TRANSLATIONS['ru']['HDR (HDR do sistema ligado)'] = 'HDR (HDR системы включён)'

TRANSLATIONS['es']['Saída HDR10 e a renderização HDR do jogo. Ligue o HDR nas configurações do sistema antes de jogar.'] = 'Salida HDR10 y el renderizado HDR del juego. Activa el HDR en los ajustes del sistema antes de jugar.'
TRANSLATIONS['zh']['Saída HDR10 e a renderização HDR do jogo. Ligue o HDR nas configurações do sistema antes de jogar.'] = 'HDR10 输出和游戏自身的 HDR 渲染。请在游玩前在系统设置中开启 HDR。'
TRANSLATIONS['ko']['Saída HDR10 e a renderização HDR do jogo. Ligue o HDR nas configurações do sistema antes de jogar.'] = 'HDR10 출력 및 게임 자체 HDR 렌더링입니다. 플레이하기 전에 시스템 설정에서 HDR을 켜세요.'
TRANSLATIONS['ru']['Saída HDR10 e a renderização HDR do jogo. Ligue o HDR nas configurações do sistema antes de jogar.'] = 'Вывод HDR10 и собственный HDR-рендеринг игры. Включите HDR в настройках системы перед запуском.'

TRANSLATIONS['es']['Saída HDR10 a partir da imagem do jogo. Precisa de HDR ligado no sistema (Wayland/compositor) e de um monitor HDR; sem isso nada muda. Ajustes: SOTC_HDR_PAPER e SOTC_HDR_GAIN em "Variáveis extras".'] = 'Salida HDR10 a partir de la imagen del juego. Necesita HDR activado en el sistema (Wayland/compositor) y un monitor HDR; si no, nada cambia. Ajustes: SOTC_HDR_PAPER y SOTC_HDR_GAIN en "Variables extra".'
TRANSLATIONS['zh']['Saída HDR10 a partir da imagem do jogo. Precisa de HDR ligado no sistema (Wayland/compositor) e de um monitor HDR; sem isso nada muda. Ajustes: SOTC_HDR_PAPER e SOTC_HDR_GAIN em "Variáveis extras".'] = '从游戏画面输出 HDR10。需要在系统（Wayland/合成器）中开启 HDR 并使用 HDR 显示器；否则不会有任何变化。调节项："额外变量"中的 SOTC_HDR_PAPER 和 SOTC_HDR_GAIN。'
TRANSLATIONS['ko']['Saída HDR10 a partir da imagem do jogo. Precisa de HDR ligado no sistema (Wayland/compositor) e de um monitor HDR; sem isso nada muda. Ajustes: SOTC_HDR_PAPER e SOTC_HDR_GAIN em "Variáveis extras".'] = '게임 화면에서 HDR10을 출력합니다. 시스템(Wayland/컴포지터)에서 HDR이 켜져 있어야 하고 HDR 모니터가 필요합니다. 그렇지 않으면 변화가 없습니다. 조정: "추가 변수"의 SOTC_HDR_PAPER 및 SOTC_HDR_GAIN.'
TRANSLATIONS['ru']['Saída HDR10 a partir da imagem do jogo. Precisa de HDR ligado no sistema (Wayland/compositor) e de um monitor HDR; sem isso nada muda. Ajustes: SOTC_HDR_PAPER e SOTC_HDR_GAIN em "Variáveis extras".'] = 'Вывод HDR10 из изображения игры. Требуется включённый HDR в системе (Wayland/композитор) и HDR-монитор; иначе ничего не изменится. Настройка: SOTC_HDR_PAPER и SOTC_HDR_GAIN в «Дополнительных переменных».'

TRANSLATIONS['es']['O jogo mistura o som em 7.1. Automático deixa o sistema (PipeWire/PulseAudio) adaptar ao seu dispositivo. Estéreo 2.0 e Surround 5.1 fazem a mistura no próprio port (padrão ITU, sem estourar); use Estéreo se o som sair baixo ou faltando vozes em fones e caixas comuns. 7.1 manda os 8 canais como estão. Vale na próxima vez que o jogo abrir.'] = 'El juego mezcla el sonido en 7.1. Automático deja que el sistema (PipeWire/PulseAudio) lo adapte a tu dispositivo. Estéreo 2.0 y Surround 5.1 hacen la mezcla en el propio port (coeficientes ITU, sin distorsión); elige Estéreo si el sonido sale bajo o faltan voces en auriculares o altavoces normales. 7.1 envía los 8 canales tal cual. Se aplica la próxima vez que se abra el juego.'
TRANSLATIONS['zh']['O jogo mistura o som em 7.1. Automático deixa o sistema (PipeWire/PulseAudio) adaptar ao seu dispositivo. Estéreo 2.0 e Surround 5.1 fazem a mistura no próprio port (padrão ITU, sem estourar); use Estéreo se o som sair baixo ou faltando vozes em fones e caixas comuns. 7.1 manda os 8 canais como estão. Vale na próxima vez que o jogo abrir.'] = '游戏以 7.1 混音。自动会让系统（PipeWire/PulseAudio）适配你的设备。立体声 2.0 和环绕 5.1 由移植版自行混音（ITU 标准，不爆音）；如果耳机或普通音箱声音小或缺少人声，请选择立体声。7.1 按原样输出 8 个声道。下次启动游戏时生效。'
TRANSLATIONS['ko']['O jogo mistura o som em 7.1. Automático deixa o sistema (PipeWire/PulseAudio) adaptar ao seu dispositivo. Estéreo 2.0 e Surround 5.1 fazem a mistura no próprio port (padrão ITU, sem estourar); use Estéreo se o som sair baixo ou faltando vozes em fones e caixas comuns. 7.1 manda os 8 canais como estão. Vale na próxima vez que o jogo abrir.'] = '게임은 소리를 7.1로 믹싱합니다. 자동은 시스템(PipeWire/PulseAudio)이 장치에 맞추게 합니다. 스테레오 2.0과 서라운드 5.1은 포트 자체에서 다운믹스(ITU 계수, 클리핑 없음)합니다. 헤드폰이나 일반 스피커에서 소리가 작거나 목소리가 빠지면 스테레오를 선택하세요. 7.1은 8채널을 그대로 보냅니다. 다음 게임 실행 때 적용됩니다.'
TRANSLATIONS['ru']['O jogo mistura o som em 7.1. Automático deixa o sistema (PipeWire/PulseAudio) adaptar ao seu dispositivo. Estéreo 2.0 e Surround 5.1 fazem a mistura no próprio port (padrão ITU, sem estourar); use Estéreo se o som sair baixo ou faltando vozes em fones e caixas comuns. 7.1 manda os 8 canais como estão. Vale na próxima vez que o jogo abrir.'] = 'Игра микширует звук в 7.1. «Автоматически» позволяет системе (PipeWire/PulseAudio) адаптировать его под ваше устройство. Стерео 2.0 и Surround 5.1 сводятся самим портом (коэффициенты ITU, без клиппинга); выберите Стерео, если в наушниках или обычных колонках звук тихий или пропадают голоса. 7.1 передаёт 8 каналов как есть. Применяется при следующем запуске игры.'

TRANSLATIONS['es']['Nome (ou parte) do dispositivo de som, por exemplo "Headset" ou "TV"; vazio = o padrão do sistema. O registro do jogo lista os nomes (linhas "audio device").'] = 'Nombre (o parte) del dispositivo de sonido, p. ej. "Headset" o "TV"; vacío = el predeterminado del sistema. El registro del juego lista los nombres (líneas "audio device").'
TRANSLATIONS['zh']['Nome (ou parte) do dispositivo de som, por exemplo "Headset" ou "TV"; vazio = o padrão do sistema. O registro do jogo lista os nomes (linhas "audio device").'] = '音频设备的名称（或部分名称），例如 "Headset" 或 "TV"；留空表示使用系统默认设备。游戏日志会列出设备名称（"audio device" 行）。'
TRANSLATIONS['ko']['Nome (ou parte) do dispositivo de som, por exemplo "Headset" ou "TV"; vazio = o padrão do sistema. O registro do jogo lista os nomes (linhas "audio device").'] = '오디오 장치 이름(또는 일부), 예: "Headset" 또는 "TV"; 비워 두면 시스템 기본값입니다. 게임 로그에 이름이 나옵니다("audio device" 줄).'
TRANSLATIONS['ru']['Nome (ou parte) do dispositivo de som, por exemplo "Headset" ou "TV"; vazio = o padrão do sistema. O registro do jogo lista os nomes (linhas "audio device").'] = 'Название (или его часть) аудиоустройства, например «Headset» или «TV»; пусто — системное устройство по умолчанию. Список названий есть в журнале игры (строки «audio device»).'

TRANSLATIONS['es']['Desde a 0.75 o port tem um mixer de som embutido e o jogo tem som sem nada do console. Se mesmo assim estiver mudo, confira o volume do jogo e do sistema e o dispositivo de saída. Os módulos libSceNgs2 e libSceUlt do seu console continuam opcionais (com eles o som é o do firmware).'] = 'Desde la 0.75 el port tiene un mezclador de sonido integrado y el juego tiene sonido sin nada de la consola. Si aun así está mudo, revisa el volumen del juego y del sistema y el dispositivo de salida. Los módulos libSceNgs2 y libSceUlt de tu consola siguen siendo opcionales (con ellos el firmware reproduce el sonido).'
TRANSLATIONS['zh']['Desde a 0.75 o port tem um mixer de som embutido e o jogo tem som sem nada do console. Se mesmo assim estiver mudo, confira o volume do jogo e do sistema e o dispositivo de saída. Os módulos libSceNgs2 e libSceUlt do seu console continuam opcionais (com eles o som é o do firmware).'] = '从 0.75 起移植版内置了混音器，无需主机文件即可播放声音。如果仍然静音，请检查游戏与系统音量以及输出设备。主机的 libSceNgs2 和 libSceUlt 模块仍为可选（使用它们时由固件播放声音）。'
TRANSLATIONS['ko']['Desde a 0.75 o port tem um mixer de som embutido e o jogo tem som sem nada do console. Se mesmo assim estiver mudo, confira o volume do jogo e do sistema e o dispositivo de saída. Os módulos libSceNgs2 e libSceUlt do seu console continuam opcionais (com eles o som é o do firmware).'] = '0.75부터 포트에 자체 사운드 믹서가 내장되어 콘솔 파일 없이도 소리가 납니다. 그래도 소리가 나지 않으면 게임과 시스템 음량 및 출력 장치를 확인하세요. 콘솔의 libSceNgs2 및 libSceUlt 모듈은 계속 선택 사항입니다(사용 시 펌웨어가 소리를 재생합니다).'
TRANSLATIONS['ru']['Desde a 0.75 o port tem um mixer de som embutido e o jogo tem som sem nada do console. Se mesmo assim estiver mudo, confira o volume do jogo e do sistema e o dispositivo de saída. Os módulos libSceNgs2 e libSceUlt do seu console continuam opcionais (com eles o som é o do firmware).'] = 'Начиная с версии 0.75 в порт встроен звуковой микшер, и звук работает без файлов консоли. Если звука всё равно нет, проверьте громкость игры и системы и устройство вывода. Модули libSceNgs2 и libSceUlt от вашей консоли остаются необязательными (с ними звук воспроизводит прошивка).'

TRANSLATIONS['es']['Escolha o Modo de jogo Normal, Leve ou Pro, ou 30 FPS. Feche programas por cima do jogo (OBS, gravação de tela, overlays extras). Em placas com pouca memória, use "Uso de memória de vídeo" Econômico.'] = 'Elige el Modo de juego Normal, Ligero o Pro, o 30 FPS. Cierra programas superpuestos al juego (OBS, grabación de pantalla, overlays extra). En tarjetas con poca memoria, pon "Uso de memoria de vídeo" en Económico.'
TRANSLATIONS['zh']['Escolha o Modo de jogo Normal, Leve ou Pro, ou 30 FPS. Feche programas por cima do jogo (OBS, gravação de tela, overlays extras). Em placas com pouca memória, use "Uso de memória de vídeo" Econômico.'] = '请选择普通、轻量或 Pro 游戏模式，或 30 FPS。关闭覆盖在游戏上的程序（OBS、录屏软件、额外叠加层）。显存较小的显卡请将“显存使用”设为节能。'
TRANSLATIONS['ko']['Escolha o Modo de jogo Normal, Leve ou Pro, ou 30 FPS. Feche programas por cima do jogo (OBS, gravação de tela, overlays extras). Em placas com pouca memória, use "Uso de memória de vídeo" Econômico.'] = '일반, 라이트 또는 Pro 게임 모드나 30 FPS를 선택하세요. 게임 위에 뜨는 프로그램(OBS, 화면 녹화, 추가 오버레이)을 닫으세요. 메모리가 적은 그래픽카드에서는 "비디오 메모리 사용"을 절약으로 설정하세요.'
TRANSLATIONS['ru']['Escolha o Modo de jogo Normal, Leve ou Pro, ou 30 FPS. Feche programas por cima do jogo (OBS, gravação de tela, overlays extras). Em placas com pouca memória, use "Uso de memória de vídeo" Econômico.'] = 'Выберите игровой режим Обычный, Лёгкий или Pro, либо 30 FPS. Закройте программы поверх игры (OBS, запись экрана, лишние оверлеи). На видеокартах с небольшим объёмом памяти установите «Использование видеопамяти» на Экономный.'

# FG-aware dynamic FPS, Light mode, and VRAM estimator/warnings (Priority 3).
TRANSLATIONS['es']['Para PCs modestos: 60 FPS, o jogo desenha em 2/3 da resolução (720p para 1080p) com AMD FSR 3.1, trava os quadros reais num degrau firme (ex.: 30→60 em 60/120 Hz) e a geração de quadros FSR 3 completa os 60 estáveis na tela. Mais FPS ainda: desligar as sombras do sol (Ajustes > Efeitos).'] = 'Para PC modestos: 60 FPS, el juego renderiza a 2/3 de la resolución (720p para 1080p) con AMD FSR 3.1, fija los fotogramas reales en un escalón estable (p. ej. 30→60 a 60/120 Hz) y la generación de fotogramas FSR 3 completa unos 60 estables en pantalla. Aún más FPS: desactivar las sombras del sol (Ajustes > Efectos).'
TRANSLATIONS['zh']['Para PCs modestos: 60 FPS, o jogo desenha em 2/3 da resolução (720p para 1080p) com AMD FSR 3.1, trava os quadros reais num degrau firme (ex.: 30→60 em 60/120 Hz) e a geração de quadros FSR 3 completa os 60 estáveis na tela. Mais FPS ainda: desligar as sombras do sol (Ajustes > Efeitos).'] = '适合配置较温和的电脑：60 FPS，游戏以 2/3 分辨率渲染（1080p 下为 720p）并由 AMD FSR 3.1 重建画面，将真实帧率锁定在稳定档位（如 60/120 Hz 下 30→60），再由 FSR 3 帧生成补齐稳定的 60 帧画面。想要更高帧率：关闭太阳阴影（设置 > 效果）。'
TRANSLATIONS['ko']['Para PCs modestos: 60 FPS, o jogo desenha em 2/3 da resolução (720p para 1080p) com AMD FSR 3.1, trava os quadros reais num degrau firme (ex.: 30→60 em 60/120 Hz) e a geração de quadros FSR 3 completa os 60 estáveis na tela. Mais FPS ainda: desligar as sombras do sol (Ajustes > Efeitos).'] = '보급형 PC용: 60 FPS, 게임은 2/3 해상도(1080p 기준 720p)로 렌더링하고 AMD FSR 3.1이 화질을 복원하며, 실제 프레임을 안정적인 단계(예: 60/120 Hz에서 30→60)에 고정해 FSR 3 프레임 생성으로 화면에 안정적인 60 FPS를 채웁니다. 더 높은 FPS를 원하면 태양 그림자를 끄세요(설정 > 효과).'
TRANSLATIONS['ru']['Para PCs modestos: 60 FPS, o jogo desenha em 2/3 da resolução (720p para 1080p) com AMD FSR 3.1, trava os quadros reais num degrau firme (ex.: 30→60 em 60/120 Hz) e a geração de quadros FSR 3 completa os 60 estáveis na tela. Mais FPS ainda: desligar as sombras do sol (Ajustes > Efeitos).'] = 'Для недорогих ПК: 60 FPS, игра рисуется в 2/3 разрешения (720p для 1080p) с AMD FSR 3.1, реальные кадры фиксируются на стабильной ступени (напр. 30→60 при 60/120 Гц), а генерация кадров FSR 3 дополняет картинку до ровных 60 на экране. Ещё больше FPS: отключить тени от солнца (Настройки > Эффекты).'

TRANSLATIONS['es']['Quando o jogo não segura 60, trava num degrau estável que combina com a tela (48 em 144 Hz, 40 em 120 Hz, 30 em 60 Hz) em vez de oscilar, e volta a 60 quando sobra folga. Com geração de quadros ligada, escolhe o degrau para os quadros dobrados fecharem na tela (ex.: 30→60 em 60/120 Hz, 36→72 em 144 Hz).'] = 'Cuando el juego no sostiene 60, fija un escalón estable acorde a la pantalla (48 a 144 Hz, 40 a 120 Hz, 30 a 60 Hz) en lugar de oscilar, y vuelve a 60 cuando sobra margen. Con generación de fotogramas activa, elige un escalón cuyos fotogramas generados coincidan con la pantalla (p. ej. 30→60 a 60/120 Hz, 36→72 a 144 Hz).'
TRANSLATIONS['zh']['Quando o jogo não segura 60, trava num degrau estável que combina com a tela (48 em 144 Hz, 40 em 120 Hz, 30 em 60 Hz) em vez de oscilar, e volta a 60 quando sobra folga. Com geração de quadros ligada, escolhe o degrau para os quadros dobrados fecharem na tela (ex.: 30→60 em 60/120 Hz, 36→72 em 144 Hz).'] = '当游戏无法稳定 60 帧时，会锁定到与屏幕匹配的稳定档位（144 Hz 下 48、120 Hz 下 40、60 Hz 下 30）而不是波动，有余量时再回到 60。开启帧生成时，会选择使生成帧对齐屏幕刷新率的档位（如 60/120 Hz 下 30→60、144 Hz 下 36→72）。'
TRANSLATIONS['ko']['Quando o jogo não segura 60, trava num degrau estável que combina com a tela (48 em 144 Hz, 40 em 120 Hz, 30 em 60 Hz) em vez de oscilar, e volta a 60 quando sobra folga. Com geração de quadros ligada, escolhe o degrau para os quadros dobrados fecharem na tela (ex.: 30→60 em 60/120 Hz, 36→72 em 144 Hz).'] = '게임이 60을 유지하지 못할 때 출렁이는 대신 화면에 맞는 안정된 단계(144 Hz에서 48, 120 Hz에서 40, 60 Hz에서 30)로 고정하고 여유가 생기면 60으로 돌아옵니다. 프레임 생성을 켜면 생성된 프레임이 화면 주사율에 맞도록 단계를 고릅니다(예: 60/120 Hz에서 30→60, 144 Hz에서 36→72).'
TRANSLATIONS['ru']['Quando o jogo não segura 60, trava num degrau estável que combina com a tela (48 em 144 Hz, 40 em 120 Hz, 30 em 60 Hz) em vez de oscilar, e volta a 60 quando sobra folga. Com geração de quadros ligada, escolhe o degrau para os quadros dobrados fecharem na tela (ex.: 30→60 em 60/120 Hz, 36→72 em 144 Hz).'] = 'Когда игра не держит 60, она фиксируется на стабильной ступени под экран (48 при 144 Гц, 40 при 120 Гц, 30 при 60 Гц) вместо скачков и возвращается к 60 при появлении запаса. С генерацией кадров выбирает ступень, чтобы удвоенные кадры совпадали с частотой экрана (напр. 30→60 при 60/120 Гц, 36→72 при 144 Гц).'

TRANSLATIONS['es']['⚠ Estimado ~{:.1f} / {:.1f} GB (risco de fechar por falta de VRAM): reduza resolução, texturas ou geração de quadros.'] = '⚠ Estimado ~{:.1f} / {:.1f} GB (riesgo de cierre por falta de VRAM): reduce resolución, texturas o generación de fotogramas.'
TRANSLATIONS['zh']['⚠ Estimado ~{:.1f} / {:.1f} GB (risco de fechar por falta de VRAM): reduza resolução, texturas ou geração de quadros.'] = '⚠ 预计约 {:.1f} / {:.1f} GB（有显存不足崩溃风险）：请降低分辨率、纹理或帧生成。'
TRANSLATIONS['ko']['⚠ Estimado ~{:.1f} / {:.1f} GB (risco de fechar por falta de VRAM): reduza resolução, texturas ou geração de quadros.'] = '⚠ 예상 ~{:.1f} / {:.1f} GB (VRAM 부족으로 종료될 위험): 해상도, 텍스처 또는 프레임 생성을 낮추세요.'
TRANSLATIONS['ru']['⚠ Estimado ~{:.1f} / {:.1f} GB (risco de fechar por falta de VRAM): reduza resolução, texturas ou geração de quadros.'] = '⚠ Оценка ~{:.1f} / {:.1f} ГБ (риск вылета из-за нехватки VRAM): снизьте разрешение, текстуры или генерацию кадров.'

TRANSLATIONS['es']['Leve automático (placa com {:.0f} GB · estimado ~{:.1f} / {:.1f} GB): ajustes pesados para a VRAM; usando perfil Leve.'] = 'Ligero automático (tarjeta de {:.0f} GB · estimado ~{:.1f} / {:.1f} GB): ajustes pesados para la VRAM; usando perfil Ligero.'
TRANSLATIONS['zh']['Leve automático (placa com {:.0f} GB · estimado ~{:.1f} / {:.1f} GB): ajustes pesados para a VRAM; usando perfil Leve.'] = '自动轻量模式（{:.0f} GB 显卡 · 预计约 {:.1f} / {:.1f} GB）：当前设置较占显存，已使用轻量配置。'
TRANSLATIONS['ko']['Leve automático (placa com {:.0f} GB · estimado ~{:.1f} / {:.1f} GB): ajustes pesados para a VRAM; usando perfil Leve.'] = '자동 라이트 ({:.0f} GB 카드 · 예상 ~{:.1f} / {:.1f} GB): VRAM 부담이 큰 설정이라 라이트 프로필을 사용합니다.'
TRANSLATIONS['ru']['Leve automático (placa com {:.0f} GB · estimado ~{:.1f} / {:.1f} GB): ajustes pesados para a VRAM; usando perfil Leve.'] = 'Авто-лёгкий режим (карта {:.0f} ГБ · оценка ~{:.1f} / {:.1f} ГБ): тяжёлые настройки для VRAM; используется лёгкий профиль.'

TRANSLATIONS['es'][' · estimado ~{:.1f} GB'] = ' · estimado ~{:.1f} GB'
TRANSLATIONS['zh'][' · estimado ~{:.1f} GB'] = ' · 预计约 {:.1f} GB'
TRANSLATIONS['ko'][' · estimado ~{:.1f} GB'] = ' · 예상 ~{:.1f} GB'
TRANSLATIONS['ru'][' · estimado ~{:.1f} GB'] = ' · оценка ~{:.1f} ГБ'

TRANSLATIONS['es']['Leve ({}{}): uso de memória de vídeo no máximo Padrão, sem reserva de envio nela.'] = 'Ligero ({}{}): uso de memoria de vídeo como máximo Predeterminado, sin reserva de envío.'
TRANSLATIONS['zh']['Leve ({}{}): uso de memória de vídeo no máximo Padrão, sem reserva de envio nela.'] = '轻量（{}{}）：显存使用最高为默认，不预留上传缓冲。'
TRANSLATIONS['ko']['Leve ({}{}): uso de memória de vídeo no máximo Padrão, sem reserva de envio nela.'] = '라이트 ({}{}): 비디오 메모리 사용을 최대 기본으로 제한하고 업로드 예약을 두지 않습니다.'
TRANSLATIONS['ru']['Leve ({}{}): uso de memória de vídeo no máximo Padrão, sem reserva de envio nela.'] = 'Лёгкий ({}{}): использование видеопамяти не выше «По умолчанию», без резерва загрузки.'

TRANSLATIONS['es']['Completo ({}{}): uso de memória de vídeo como escolhido.'] = 'Completo ({}{}): uso de memoria de vídeo según lo elegido.'
TRANSLATIONS['zh']['Completo ({}{}): uso de memória de vídeo como escolhido.'] = '完整（{}{}）：按所选方式使用显存。'
TRANSLATIONS['ko']['Completo ({}{}): uso de memória de vídeo como escolhido.'] = '전체 ({}{}): 선택한 대로 비디오 메모리를 사용합니다.'
TRANSLATIONS['ru']['Completo ({}{}): uso de memória de vídeo como escolhido.'] = 'Полный ({}{}): использование видеопамяти как выбрано.'

TRANSLATIONS['es']['A configuração atual pode passar da memória da sua placa de vídeo (estimado ~{:.1f} GB de {:.1f} GB disponíveis) e fechar o jogo ao carregar áreas ou em 4K.\n\n• Sim: ativar "Memória da placa: Leve" e "Uso de memória de vídeo: Econômico" agora e abrir o jogo.\n• Não: abrir o jogo mesmo assim sem mudar nada.\n• Cancelar: voltar ao lançador para ajustar resolução, texturas ou geração de quadros.'] = 'La configuración actual puede superar la memoria de tu tarjeta gráfica (estimado ~{:.1f} GB de {:.1f} GB disponibles) y cerrar el juego al cargar zonas o en 4K.\n\n• Sí: activar "Memoria de la tarjeta: Ligero" y "Uso de memoria de vídeo: Económico" ahora y abrir el juego.\n• No: abrir el juego de todos modos sin cambiar nada.\n• Cancelar: volver al lanzador para ajustar resolución, texturas o generación de fotogramas.'
TRANSLATIONS['zh']['A configuração atual pode passar da memória da sua placa de vídeo (estimado ~{:.1f} GB de {:.1f} GB disponíveis) e fechar o jogo ao carregar áreas ou em 4K.\n\n• Sim: ativar "Memória da placa: Leve" e "Uso de memória de vídeo: Econômico" agora e abrir o jogo.\n• Não: abrir o jogo mesmo assim sem mudar nada.\n• Cancelar: voltar ao lançador para ajustar resolução, texturas ou geração de quadros.'] = '当前设置可能会超出显卡显存（预计约 {:.1f} GB，可用 {:.1f} GB），并在加载区域或 4K 下导致游戏关闭。\n\n• 是：立即启用“显卡内存：轻量”和“显存使用：节能”并启动游戏。\n• 否：不做更改直接启动游戏。\n• 取消：返回启动器以调整分辨率、纹理或帧生成。'
TRANSLATIONS['ko']['A configuração atual pode passar da memória da sua placa de vídeo (estimado ~{:.1f} GB de {:.1f} GB disponíveis) e fechar o jogo ao carregar áreas ou em 4K.\n\n• Sim: ativar "Memória da placa: Leve" e "Uso de memória de vídeo: Econômico" agora e abrir o jogo.\n• Não: abrir o jogo mesmo assim sem mudar nada.\n• Cancelar: voltar ao lançador para ajustar resolução, texturas ou geração de quadros.'] = '현재 설정이 그래픽카드 메모리를 초과하여(예상 ~{:.1f} GB / 사용 가능 {:.1f} GB) 지역 로딩이나 4K에서 게임이 종료될 수 있습니다.\n\n• 예: 지금 "카드 메모리: 라이트" 및 "비디오 메모리 사용: 절약"을 켜고 게임을 시작합니다.\n• 아니요: 변경 없이 그대로 게임을 시작합니다.\n• 취소: 런처로 돌아가 해상도, 텍스처 또는 프레임 생성을 조정합니다.'
TRANSLATIONS['ru']['A configuração atual pode passar da memória da sua placa de vídeo (estimado ~{:.1f} GB de {:.1f} GB disponíveis) e fechar o jogo ao carregar áreas ou em 4K.\n\n• Sim: ativar "Memória da placa: Leve" e "Uso de memória de vídeo: Econômico" agora e abrir o jogo.\n• Não: abrir o jogo mesmo assim sem mudar nada.\n• Cancelar: voltar ao lançador para ajustar resolução, texturas ou geração de quadros.'] = 'Текущие настройки могут превысить память видеокарты (оценка ~{:.1f} ГБ из {:.1f} ГБ доступных) и привести к вылету при загрузке локаций или в 4K.\n\n• Да: включить «Память видеокарты: Лёгкий» и «Использование видеопамяти: Экономный» сейчас и запустить игру.\n• Нет: всё равно запустить игру без изменений.\n• Отмена: вернуться в лаунчер, чтобы снизить разрешение, текстуры или генерацию кадров.'

TRANSLATIONS['es']['A configuração atual pode passar da memória da sua placa de vídeo mesmo no modo econômico (estimado ~{:.1f} GB de {:.1f} GB disponíveis). Reduza a resolução, texturas ou geração de quadros para evitar quedas.\n\nAbrir o jogo mesmo assim?'] = 'La configuración actual puede superar la memoria de tu tarjeta gráfica incluso en modo económico (estimado ~{:.1f} GB de {:.1f} GB disponibles). Reduce la resolución, texturas o generación de fotogramas para evitar cierres.\n\n¿Abrir el juego de todos modos?'
TRANSLATIONS['zh']['A configuração atual pode passar da memória da sua placa de vídeo mesmo no modo econômico (estimado ~{:.1f} GB de {:.1f} GB disponíveis). Reduza a resolução, texturas ou geração de quadros para evitar quedas.\n\nAbrir o jogo mesmo assim?'] = '即使在节能模式下，当前设置仍可能超出显卡显存（预计约 {:.1f} GB，可用 {:.1f} GB）。请降低分辨率、纹理或帧生成以避免崩溃。\n\n仍要启动游戏吗？'
TRANSLATIONS['ko']['A configuração atual pode passar da memória da sua placa de vídeo mesmo no modo econômico (estimado ~{:.1f} GB de {:.1f} GB disponíveis). Reduza a resolução, texturas ou geração de quadros para evitar quedas.\n\nAbrir o jogo mesmo assim?'] = '절약 모드에서도 현재 설정이 그래픽카드 메모리를 초과할 수 있습니다(예상 ~{:.1f} GB / 사용 가능 {:.1f} GB). 충돌을 피하려면 해상도, 텍스처 또는 프레임 생성을 낮추세요.\n\n그래도 게임을 시작할까요?'
TRANSLATIONS['ru']['A configuração atual pode passar da memória da sua placa de vídeo mesmo no modo econômico (estimado ~{:.1f} GB de {:.1f} GB disponíveis). Reduza a resolução, texturas ou geração de quadros para evitar quedas.\n\nAbrir o jogo mesmo assim?'] = 'Текущие настройки могут превысить память видеокарты даже в экономном режиме (оценка ~{:.1f} ГБ из {:.1f} ГБ доступных). Снизьте разрешение, текстуры или генерацию кадров, чтобы избежать вылетов.\n\nВсё равно запустить игру?'

# Steam Deck / Gamescope preset (Priority 4).
TRANSLATIONS['es']['Steam Deck (800p, portátil)'] = 'Steam Deck (800p, portátil)'
TRANSLATIONS['zh']['Steam Deck (800p, portátil)'] = 'Steam Deck（800p，掌机）'
TRANSLATIONS['ko']['Steam Deck (800p, portátil)'] = 'Steam Deck (800p, 휴대용)'
TRANSLATIONS['ru']['Steam Deck (800p, portátil)'] = 'Steam Deck (800p, портативный)'

TRANSLATIONS['es']['Para Steam Deck e Gamescope: 1280×800 em tela cheia, AMD FSR 3.1 Qualidade, geração de quadros FSR 3 sem tremer a HUD, trava em degrau firme (30→60 no LCD ou 45→90 no OLED) e perfil Leve de VRAM.'] = 'Para Steam Deck y Gamescope: 1280×800 en pantalla completa, AMD FSR 3.1 Calidad, generación de fotogramas FSR 3 sin vibración del HUD, escalón fijo (30→60 en LCD o 45→90 en OLED) y perfil Ligero de VRAM.'
TRANSLATIONS['zh']['Para Steam Deck e Gamescope: 1280×800 em tela cheia, AMD FSR 3.1 Qualidade, geração de quadros FSR 3 sem tremer a HUD, trava em degrau firme (30→60 no LCD ou 45→90 no OLED) e perfil Leve de VRAM.'] = '适用于 Steam Deck 和 Gamescope：1280×800 全屏、AMD FSR 3.1 质量模式、无 HUD 抖动的 FSR 3 帧生成、稳定锁帧档位（LCD 为 30→60，OLED 为 45→90）以及轻量显存配置。'
TRANSLATIONS['ko']['Para Steam Deck e Gamescope: 1280×800 em tela cheia, AMD FSR 3.1 Qualidade, geração de quadros FSR 3 sem tremer a HUD, trava em degrau firme (30→60 no LCD ou 45→90 no OLED) e perfil Leve de VRAM.'] = 'Steam Deck 및 Gamescope용: 1280×800 전체 화면, AMD FSR 3.1 품질, HUD 떨림 없는 FSR 3 프레임 생성, 고정 단계(LCD 30→60 또는 OLED 45→90), 라이트 VRAM 프로필.'
TRANSLATIONS['ru']['Para Steam Deck e Gamescope: 1280×800 em tela cheia, AMD FSR 3.1 Qualidade, geração de quadros FSR 3 sem tremer a HUD, trava em degrau firme (30→60 no LCD ou 45→90 no OLED) e perfil Leve de VRAM.'] = 'Для Steam Deck и Gamescope: 1280×800 в полноэкранном режиме, AMD FSR 3.1 Качество, генерация кадров FSR 3 без дрожания HUD, фиксированная ступень (30→60 на LCD или 45→90 на OLED) и лёгкий профиль VRAM.'

# Linux pre-launch checks and .desktop shortcuts (Priority 5).
TRANSLATIONS['es']['Atalho no menu de aplicativos'] = 'Acceso directo en el menú de aplicaciones'
TRANSLATIONS['zh']['Atalho no menu de aplicativos'] = '应用菜单快捷方式'
TRANSLATIONS['ko']['Atalho no menu de aplicativos'] = '애플리케이션 메뉴 바로 가기'
TRANSLATIONS['ru']['Atalho no menu de aplicativos'] = 'Ярлык в меню приложений'

TRANSLATIONS['es']['Atalho criado em {}. Ele aparece no menu de aplicativos e pode ser adicionado ao Steam como jogo não-Steam.'] = 'Acceso directo creado en {}. Aparece en el menú de aplicaciones y se puede añadir a Steam como juego que no es de Steam.'
TRANSLATIONS['zh']['Atalho criado em {}. Ele aparece no menu de aplicativos e pode ser adicionado ao Steam como jogo não-Steam.'] = '已在 {} 创建快捷方式。它会出现在应用菜单中，也可以作为非 Steam 游戏添加到 Steam。'
TRANSLATIONS['ko']['Atalho criado em {}. Ele aparece no menu de aplicativos e pode ser adicionado ao Steam como jogo não-Steam.'] = '{}에 바로 가기가 생성되었습니다. 애플리케이션 메뉴에 나타나며 Steam에 비-Steam 게임으로 추가할 수 있습니다.'
TRANSLATIONS['ru']['Atalho criado em {}. Ele aparece no menu de aplicativos e pode ser adicionado ao Steam como jogo não-Steam.'] = 'Ярлык создан в {}. Он появится в меню приложений, и его можно добавить в Steam как стороннюю игру.'

TRANSLATIONS['es']['Atalho criado em {}.'] = 'Acceso directo creado en {}.'
TRANSLATIONS['zh']['Atalho criado em {}.'] = '已在 {} 创建快捷方式。'
TRANSLATIONS['ko']['Atalho criado em {}.'] = '{}에 바로 가기가 생성되었습니다.'
TRANSLATIONS['ru']['Atalho criado em {}.'] = 'Ярлык создан в {}.'

TRANSLATIONS['es']['O sistema só tem {:.1f} GB livres para programas (RAM disponível + swap). O jogo reserva cerca de 6 GB ao abrir e precisa de mais alguns GB depois; com menos, pode ser encerrado pelo sistema ao iniciar.\n\nPara evitar quedas: feche navegadores ou programas pesados e habilite um arquivo de swap ou zram (recomendado pelo menos 16 GB no total).\n\nAbrir o jogo mesmo assim?'] = 'El sistema solo tiene {:.1f} GB libres para programas (RAM disponible + swap). El juego reserva unos 6 GB al abrirse y necesita algunos GB más después; con menos, el sistema puede cerrarlo al iniciar.\n\nPara evitar cierres: cierra navegadores o programas pesados y activa un archivo swap o zram (se recomiendan al menos 16 GB en total).\n\n¿Abrir el juego de todos modos?'
TRANSLATIONS['zh']['O sistema só tem {:.1f} GB livres para programas (RAM disponível + swap). O jogo reserva cerca de 6 GB ao abrir e precisa de mais alguns GB depois; com menos, pode ser encerrado pelo sistema ao iniciar.\n\nPara evitar quedas: feche navegadores ou programas pesados e habilite um arquivo de swap ou zram (recomendado pelo menos 16 GB no total).\n\nAbrir o jogo mesmo assim?'] = '系统仅剩 {:.1f} GB 可供程序使用（可用内存 + swap）。游戏启动时会预留约 6 GB，之后还需要几 GB；不足时可能在启动时被系统终止。\n\n为避免崩溃：请关闭浏览器或大型程序，并启用 swap 文件或 zram（建议总计至少 16 GB）。\n\n仍要启动游戏吗？'
TRANSLATIONS['ko']['O sistema só tem {:.1f} GB livres para programas (RAM disponível + swap). O jogo reserva cerca de 6 GB ao abrir e precisa de mais alguns GB depois; com menos, pode ser encerrado pelo sistema ao iniciar.\n\nPara evitar quedas: feche navegadores ou programas pesados e habilite um arquivo de swap ou zram (recomendado pelo menos 16 GB no total).\n\nAbrir o jogo mesmo assim?'] = '시스템에서 프로그램이 사용할 수 있는 메모리(사용 가능한 RAM + swap)가 {:.1f} GB뿐입니다. 게임은 시작 시 약 6 GB를 예약하며 이후 몇 GB가 더 필요합니다. 부족하면 시작 시 시스템에 의해 종료될 수 있습니다.\n\n충돌을 피하려면: 브라우저나 무거운 프로그램을 닫고 swap 파일 또는 zram을 활성화하세요(총 16 GB 이상 권장).\n\n그래도 게임을 시작할까요?'
TRANSLATIONS['ru']['O sistema só tem {:.1f} GB livres para programas (RAM disponível + swap). O jogo reserva cerca de 6 GB ao abrir e precisa de mais alguns GB depois; com menos, pode ser encerrado pelo sistema ao iniciar.\n\nPara evitar quedas: feche navegadores ou programas pesados e habilite um arquivo de swap ou zram (recomendado pelo menos 16 GB no total).\n\nAbrir o jogo mesmo assim?'] = 'В системе свободно только {:.1f} ГБ для программ (доступная ОЗУ + swap). При запуске игра резервирует около 6 ГБ и требует ещё несколько ГБ позже; при нехватке система может завершить её при запуске.\n\nЧтобы избежать вылетов: закройте браузеры или тяжёлые программы и включите файл подкачки (swap) или zram (рекомендуется не менее 16 ГБ суммарно).\n\nВсё равно запустить игру?'

TRANSLATIONS['es']['O limite do kernel vm.max_map_count está em {} (recomendado: 262144 ou maior). Com um limite baixo, a reserva de memória do jogo pode falhar ao abrir ou durante o jogo.\n\nPara aumentar agora:\n  sudo sysctl -w vm.max_map_count=1048576\nPara tornar permanente:\n  echo "vm.max_map_count=1048576" | sudo tee /etc/sysctl.d/99-sotc.conf\n\nAbrir o jogo mesmo assim?'] = 'El límite del kernel vm.max_map_count está en {} (recomendado: 262144 o mayor). Con un límite bajo, la reserva de memoria del juego puede fallar al abrir o durante el juego.\n\nPara aumentarlo ahora:\n  sudo sysctl -w vm.max_map_count=1048576\nPara hacerlo permanente:\n  echo "vm.max_map_count=1048576" | sudo tee /etc/sysctl.d/99-sotc.conf\n\n¿Abrir el juego de todos modos?'
TRANSLATIONS['zh']['O limite do kernel vm.max_map_count está em {} (recomendado: 262144 ou maior). Com um limite baixo, a reserva de memória do jogo pode falhar ao abrir ou durante el jogo.\n\nPara aumentar agora:\n  sudo sysctl -w vm.max_map_count=1048576\nPara tornar permanente:\n  echo "vm.max_map_count=1048576" | sudo tee /etc/sysctl.d/99-sotc.conf\n\nAbrir o jogo mesmo assim?'] = '内核限制 vm.max_map_count 当前为 {}（建议：262144 或更高）。限制过低时，游戏内存分配可能在启动或游玩过程中失败。\n\n立即提高：\n  sudo sysctl -w vm.max_map_count=1048576\n永久生效：\n  echo "vm.max_map_count=1048576" | sudo tee /etc/sysctl.d/99-sotc.conf\n\n仍要启动游戏吗？'
TRANSLATIONS['ko']['O limite do kernel vm.max_map_count está em {} (recomendado: 262144 ou maior). Com um limite baixo, a reserva de memória do jogo pode falhar ao abrir ou durante el jogo.\n\nPara aumentar agora:\n  sudo sysctl -w vm.max_map_count=1048576\nPara tornar permanente:\n  echo "vm.max_map_count=1048576" | sudo tee /etc/sysctl.d/99-sotc.conf\n\nAbrir o jogo mesmo assim?'] = '커널 제한 vm.max_map_count 값이 {}입니다(권장: 262144 이상). 제한이 낮으면 게임 시작 시 또는 플레이 중에 메모리 할당이 실패할 수 있습니다.\n\n지금 늘리기:\n  sudo sysctl -w vm.max_map_count=1048576\n영구 적용:\n  echo "vm.max_map_count=1048576" | sudo tee /etc/sysctl.d/99-sotc.conf\n\n그래도 게임을 시작할까요?'
TRANSLATIONS['ru']['O limite do kernel vm.max_map_count está em {} (recomendado: 262144 ou maior). Com um limite baixo, a reserva de memória do jogo pode falhar ao abrir ou durante o jogo.\n\nPara aumentar agora:\n  sudo sysctl -w vm.max_map_count=1048576\nPara tornar permanente:\n  echo "vm.max_map_count=1048576" | sudo tee /etc/sysctl.d/99-sotc.conf\n\nAbrir o jogo mesmo assim?'] = 'Ограничение ядра vm.max_map_count сейчас равно {} (рекомендуется 262144 или выше). При низком значении выделение памяти игры может завершиться ошибкой при запуске или во время игры.\n\nУвеличить сейчас:\n  sudo sysctl -w vm.max_map_count=1048576\nСделать постоянным:\n  echo "vm.max_map_count=1048576" | sudo tee /etc/sysctl.d/99-sotc.conf\n\nВсё равно запустить игру?'

# Linux GameMode, MangoHud, and userfaultfd check.
TRANSLATIONS['es']['Usar GameMode (gamemoderun)'] = 'Usar GameMode (gamemoderun)'
TRANSLATIONS['zh']['Usar GameMode (gamemoderun)'] = '使用 GameMode (gamemoderun)'
TRANSLATIONS['ko']['Usar GameMode (gamemoderun)'] = 'GameMode 사용 (gamemoderun)'
TRANSLATIONS['ru']['Usar GameMode (gamemoderun)'] = 'Использовать GameMode (gamemoderun)'

TRANSLATIONS['es']['Ativa o Feral GameMode ao abrir o jogo (governador de CPU em performance e prioridade de E/S). Vale na próxima vez que o jogo abrir.'] = 'Activa Feral GameMode al abrir el juego (gobernador de CPU en performance y prioridad de E/S). Se aplica la próxima vez que se abra el juego.'
TRANSLATIONS['zh']['Ativa o Feral GameMode ao abrir o jogo (governador de CPU em performance e prioridade de E/S). Vale na próxima vez que o jogo abrir.'] = '启动游戏时启用 Feral GameMode（将 CPU 调度器设为 performance 并提高 I/O 优先级）。下次启动游戏时生效。'
TRANSLATIONS['ko']['Ativa o Feral GameMode ao abrir o jogo (governador de CPU em performance e prioridade de E/S). Vale na próxima vez que o jogo abrir.'] = '게임을 실행할 때 Feral GameMode를 켭니다(CPU 거버너를 performance로 설정하고 I/O 우선순위를 높임). 다음 게임 실행 때 적용됩니다.'
TRANSLATIONS['ru']['Ativa o Feral GameMode ao abrir o jogo (governador de CPU em performance e prioridade de E/S). Vale na próxima vez que o jogo abrir.'] = 'Включает Feral GameMode при запуске игры (режим CPU performance и приоритет ввода-вывода). Применяется при следующем запуске игры.'

TRANSLATIONS['es']['Ativa o Feral GameMode ao abrir o jogo (governador de CPU em performance e prioridade de E/S). Vale na próxima vez que o jogo abrir. (não encontrado no PATH — instale gamemode)'] = 'Activa Feral GameMode al abrir el juego (gobernador de CPU en performance y prioridad de E/S). Se aplica la próxima vez que se abra el juego. (no encontrado en PATH — instala gamemode)'
TRANSLATIONS['zh']['Ativa o Feral GameMode ao abrir o jogo (governador de CPU em performance e prioridade de E/S). Vale na próxima vez que o jogo abrir. (não encontrado no PATH — instale gamemode)'] = '启动游戏时启用 Feral GameMode（将 CPU 调度器设为 performance 并提高 I/O 优先级）。下次启动游戏时生效。（未在 PATH 中找到 — 请安装 gamemode）'
TRANSLATIONS['ko']['Ativa o Feral GameMode ao abrir o jogo (governador de CPU em performance e prioridade de E/S). Vale na próxima vez que o jogo abrir. (não encontrado no PATH — instale gamemode)'] = '게임을 실행할 때 Feral GameMode를 켭니다(CPU 거버너를 performance로 설정하고 I/O 우선순위를 높임). 다음 게임 실행 때 적용됩니다. (PATH에서 찾을 수 없음 — gamemode를 설치하세요)'
TRANSLATIONS['ru']['Ativa o Feral GameMode ao abrir o jogo (governador de CPU em performance e prioridade de E/S). Vale na próxima vez que o jogo abrir. (não encontrado no PATH — instale gamemode)'] = 'Включает Feral GameMode при запуске игры (режим CPU performance и приоритет ввода-вывода). Применяется при следующем запуске игры. (не найден в PATH — установите gamemode)'

TRANSLATIONS['es']['Usar MangoHud (overlay de desempenho)'] = 'Usar MangoHud (overlay de rendimiento)'
TRANSLATIONS['zh']['Usar MangoHud (overlay de desempenho)'] = '使用 MangoHud（性能叠加层）'
TRANSLATIONS['ko']['Usar MangoHud (overlay de desempenho)'] = 'MangoHud 사용 (성능 오버레이)'
TRANSLATIONS['ru']['Usar MangoHud (overlay de desempenho)'] = 'Использовать MangoHud (оверлей производительности)'

TRANSLATIONS['es']['Mostra FPS, frametime e uso de GPU/CPU pelo MangoHud no Linux. Vale na próxima vez que o jogo abrir.'] = 'Muestra FPS, frametime y uso de GPU/CPU mediante MangoHud en Linux. Se aplica la próxima vez que se abra el juego.'
TRANSLATIONS['zh']['Mostra FPS, frametime e uso de GPU/CPU pelo MangoHud no Linux. Vale na próxima vez que o jogo abrir.'] = '在 Linux 上通过 MangoHud 显示 FPS、帧时间和 GPU/CPU 占用。下次启动游戏时生效。'
TRANSLATIONS['ko']['Mostra FPS, frametime e uso de GPU/CPU pelo MangoHud no Linux. Vale na próxima vez que o jogo abrir.'] = 'Linux에서 MangoHud로 FPS, 프레임 시간 및 GPU/CPU 사용량을 표시합니다. 다음 게임 실행 때 적용됩니다.'
TRANSLATIONS['ru']['Mostra FPS, frametime e uso de GPU/CPU pelo MangoHud no Linux. Vale na próxima vez que o jogo abrir.'] = 'Показывает FPS, время кадра и загрузку GPU/CPU через MangoHud в Linux. Применяется при следующем запуске игры.'

TRANSLATIONS['es']['Mostra FPS, frametime e uso de GPU/CPU pelo MangoHud no Linux. Vale na próxima vez que o jogo abrir. (não encontrado no PATH — instale mangohud)'] = 'Muestra FPS, frametime y uso de GPU/CPU mediante MangoHud en Linux. Se aplica la próxima vez que se abra el juego. (no encontrado en PATH — instala mangohud)'
TRANSLATIONS['zh']['Mostra FPS, frametime e uso de GPU/CPU pelo MangoHud no Linux. Vale na próxima vez que o jogo abrir. (não encontrado no PATH — instale mangohud)'] = '在 Linux 上通过 MangoHud 显示 FPS、帧时间和 GPU/CPU 占用。下次启动游戏时生效。（未在 PATH 中找到 — 请安装 mangohud）'
TRANSLATIONS['ko']['Mostra FPS, frametime e uso de GPU/CPU pelo MangoHud no Linux. Vale na próxima vez que o jogo abrir. (não encontrado no PATH — instale mangohud)'] = 'Linux에서 MangoHud로 FPS, 프레임 시간 및 GPU/CPU 사용량을 표시합니다. 다음 게임 실행 때 적용됩니다. (PATH에서 찾을 수 없음 — mangohud를 설치하세요)'
TRANSLATIONS['ru']['Mostra FPS, frametime e uso de GPU/CPU pelo MangoHud no Linux. Vale na próxima vez que o jogo abrir. (não encontrado no PATH — instale mangohud)'] = 'Показывает FPS, время кадра и загрузку GPU/CPU через MangoHud в Linux. Применяется при следующем запуске игры. (не найден в PATH — установите mangohud)'

TRANSLATIONS['es']['✓ Memória Linux: userfaultfd ativo'] = '✓ Memoria Linux: userfaultfd activo'
TRANSLATIONS['zh']['✓ Memória Linux: userfaultfd ativo'] = '✓ Linux 内存：userfaultfd 已启用'
TRANSLATIONS['ko']['✓ Memória Linux: userfaultfd ativo'] = '✓ Linux 메모리: userfaultfd 활성'
TRANSLATIONS['ru']['✓ Memória Linux: userfaultfd ativo'] = '✓ Память Linux: userfaultfd активен'

TRANSLATIONS['es']['• Memória Linux: userfaultfd desativado (usando SIGSEGV) — opcional: sudo sysctl -w vm.unprivileged_userfaultfd=1'] = '• Memoria Linux: userfaultfd desactivado (usando SIGSEGV) — opcional: sudo sysctl -w vm.unprivileged_userfaultfd=1'
TRANSLATIONS['zh']['• Memória Linux: userfaultfd desativado (usando SIGSEGV) — opcional: sudo sysctl -w vm.unprivileged_userfaultfd=1'] = '• Linux 内存：userfaultfd 已禁用（正使用 SIGSEGV）— 可选：sudo sysctl -w vm.unprivileged_userfaultfd=1'
TRANSLATIONS['ko']['• Memória Linux: userfaultfd desativado (usando SIGSEGV) — opcional: sudo sysctl -w vm.unprivileged_userfaultfd=1'] = '• Linux 메모리: userfaultfd 비활성화됨 (SIGSEGV 사용 중) — 선택 사항: sudo sysctl -w vm.unprivileged_userfaultfd=1'
TRANSLATIONS['ru']['• Memória Linux: userfaultfd desativado (usando SIGSEGV) — opcional: sudo sysctl -w vm.unprivileged_userfaultfd=1'] = '• Память Linux: userfaultfd отключён (используется SIGSEGV) — опционально: sudo sysctl -w vm.unprivileged_userfaultfd=1'

# One-click Steam non-Steam shortcut & dump artwork.
TRANSLATIONS['es']['Adicionar ao Steam'] = 'Añadir a Steam'
TRANSLATIONS['zh']['Adicionar ao Steam'] = '添加到 Steam'
TRANSLATIONS['ko']['Adicionar ao Steam'] = 'Steam에 추가'
TRANSLATIONS['ru']['Adicionar ao Steam'] = 'Добавить в Steam'

TRANSLATIONS['es']['Adiciona o jogo como não-Steam com capa e ícone do seu dump (Desktop e Steam Deck).'] = 'Añade el juego como no-Steam con portada e icono de tu volcado (escritorio y Steam Deck).'
TRANSLATIONS['zh']['Adiciona o jogo como não-Steam com capa e ícone do seu dump (Desktop e Steam Deck).'] = '将游戏作为非 Steam 游戏添加，并附带游戏转储中的封面和图标（桌面端和 Steam Deck）。'
TRANSLATIONS['ko']['Adiciona o jogo como não-Steam com capa e ícone do seu dump (Desktop e Steam Deck).'] = '덤프의 커버와 아이콘을 포함해 비-Steam 게임으로 추가합니다(데스크톱 및 Steam Deck).'
TRANSLATIONS['ru']['Adiciona o jogo como não-Steam com capa e ícone do seu dump (Desktop e Steam Deck).'] = 'Добавляет игру как стороннюю в Steam с обложкой и значком из вашего дампа (ПК и Steam Deck).'

TRANSLATIONS['es']['Nenhuma pasta de usuário do Steam foi encontrada. Abra o Steam pelo menos uma vez neste PC e tente novamente.'] = 'No se encontró ninguna carpeta de usuario de Steam. Abre Steam al menos una vez en este PC e inténtalo de nuevo.'
TRANSLATIONS['zh']['Nenhuma pasta de usuário do Steam foi encontrada. Abra o Steam pelo menos uma vez neste PC e tente novamente.'] = '未找到 Steam 用户文件夹。请在此电脑上至少打开一次 Steam 后重试。'
TRANSLATIONS['ko']['Nenhuma pasta de usuário do Steam foi encontrada. Abra o Steam pelo menos uma vez neste PC e tente novamente.'] = 'Steam 사용자 폴더를 찾을 수 없습니다. 이 PC에서 Steam을 한 번 이상 실행한 뒤 다시 시도하세요.'
TRANSLATIONS['ru']['Nenhuma pasta de usuário do Steam foi encontrada. Abra o Steam pelo menos uma vez neste PC e tente novamente.'] = 'Папка пользователя Steam не найдена. Запустите Steam на этом ПК хотя бы один раз и повторите попытку.'

TRANSLATIONS['es']['Atalho adicionado ao Steam com capa, banner e ícone do jogo ({} conta(s)). Reinicie o Steam para aparecer na biblioteca.'] = 'Acceso directo añadido a Steam con portada, banner e icono del juego ({} cuenta(s)). Reinicia Steam para que aparezca en tu biblioteca.'
TRANSLATIONS['zh']['Atalho adicionado ao Steam com capa, banner e ícone do jogo ({} conta(s)). Reinicie o Steam para aparecer na biblioteca.'] = '已将快捷方式及游戏封面、横幅和图标添加到 Steam（{} 个账号）。请重启 Steam 以在库中显示。'
TRANSLATIONS['ko']['Atalho adicionado ao Steam com capa, banner e ícone do jogo ({} conta(s)). Reinicie o Steam para aparecer na biblioteca.'] = '게임 커버, 배너 및 아이콘과 함께 Steam 바로가기가 추가되었습니다({}개 계정). 라이브러리에 표시되도록 Steam을 재시작하세요.'
TRANSLATIONS['ru']['Atalho adicionado ao Steam com capa, banner e ícone do jogo ({} conta(s)). Reinicie o Steam para aparecer na biblioteca.'] = 'Ярлык добавлен в Steam вместе с обложкой, баннером и значком игры (аккаунтов: {}). Перезапустите Steam, чтобы игра появилась в библиотеке.'

TRANSLATIONS['es']['Atalho adicionado ao Steam ({} conta(s)). Reinicie o Steam para aparecer na biblioteca.'] = 'Acceso directo añadido a Steam ({} cuenta(s)). Reinicia Steam para que aparezca en tu biblioteca.'
TRANSLATIONS['zh']['Atalho adicionado ao Steam ({} conta(s)). Reinicie o Steam para aparecer na biblioteca.'] = '已将快捷方式添加到 Steam（{} 个账号）。请重启 Steam 以在库中显示。'
TRANSLATIONS['ko']['Atalho adicionado ao Steam ({} conta(s)). Reinicie o Steam para aparecer na biblioteca.'] = 'Steam 바로가기가 추가되었습니다({}개 계정). 라이브러리에 표시되도록 Steam을 재시작하세요.'
TRANSLATIONS['ru']['Atalho adicionado ao Steam ({} conta(s)). Reinicie o Steam para aparecer na biblioteca.'] = 'Ярлык добавлен в Steam (аккаунтов: {}). Перезапустите Steam, чтобы игра появилась в библиотеке.'

# PC direct memory modes and Linux GPU CPU affinity.
TRANSLATIONS['es']['Memória direta do PC (texturas)'] = 'Memoria directa del PC (texturas)'
TRANSLATIONS['zh']['Memória direta do PC (texturas)'] = 'PC 直接内存（纹理）'
TRANSLATIONS['ko']['Memória direta do PC (texturas)'] = 'PC 직접 메모리(텍스처)'
TRANSLATIONS['ru']['Memória direta do PC (texturas)'] = 'Прямая память ПК (текстуры)'

TRANSLATIONS['es']['Automático (24 GB+ pré-importado)'] = 'Automático (24 GB+ preimportado)'
TRANSLATIONS['zh']['Automático (24 GB+ pré-importado)'] = '自动（24 GB+ 预导入）'
TRANSLATIONS['ko']['Automático (24 GB+ pré-importado)'] = '자동 (24 GB+ 사전 가져오기)'
TRANSLATIONS['ru']['Automático (24 GB+ pré-importado)'] = 'Автоматически (предимпорт от 24 ГБ)'

TRANSLATIONS['es']['Sob demanda — 3 GB LRU (ideal para 16 GB RAM)'] = 'Bajo demanda — 3 GB LRU (ideal para 16 GB RAM)'
TRANSLATIONS['zh']['Sob demanda — 3 GB LRU (ideal para 16 GB RAM)'] = '按需 — 3 GB LRU（适合 16 GB 内存）'
TRANSLATIONS['ko']['Sob demanda — 3 GB LRU (ideal para 16 GB RAM)'] = '필요 시 — 3 GB LRU (16 GB RAM 권장)'
TRANSLATIONS['ru']['Sob demanda — 3 GB LRU (ideal para 16 GB RAM)'] = 'По запросу — 3 ГБ LRU (для 16 ГБ ОЗУ)'

TRANSLATIONS['es']['Pré-importar tudo (~10 GB RAM fixa)'] = 'Preimportar todo (~10 GB RAM fija)'
TRANSLATIONS['zh']['Pré-importar tudo (~10 GB RAM fixa)'] = '全部预导入（约 10 GB 固定内存）'
TRANSLATIONS['ko']['Pré-importar tudo (~10 GB RAM fixa)'] = '모두 사전 가져오기 (고정 RAM ~10 GB)'
TRANSLATIONS['ru']['Pré-importar tudo (~10 GB RAM fixa)'] = 'Предимпорт всей памяти (~10 ГБ ОЗУ)'

TRANSLATIONS['es']['Permite que a GPU copie texturas e tabelas direto da memória do jogo (SOTC_PC_MEMORY + TEX_DIRECT/GATHER), reduzindo engasgos ao entrar em áreas. Em 16 GB de RAM, "Sob demanda — 3 GB LRU" limita a memória fixa e descarta blocos frios com segurança.'] = 'Permite que la GPU copie texturas y tablas directamente de la memoria del juego (SOTC_PC_MEMORY + TEX_DIRECT/GATHER), reduciendo tirones al entrar en zonas. Con 16 GB de RAM, "Bajo demanda — 3 GB LRU" limita la memoria fijada y libera bloques fríos de forma segura.'
TRANSLATIONS['zh']['Permite que a GPU copie texturas e tabelas direto da memória do jogo (SOTC_PC_MEMORY + TEX_DIRECT/GATHER), reduzindo engasgos ao entrar em áreas. Em 16 GB de RAM, "Sob demanda — 3 GB LRU" limita a memória fixa e descarta blocos frios com segurança.'] = '允许 GPU 直接从游戏内存复制纹理和表（SOTC_PC_MEMORY + TEX_DIRECT/GATHER），减少进入新区域时的卡顿。在 16 GB 内存上，“按需 — 3 GB LRU”会限制固定内存并安全释放冷块。'
TRANSLATIONS['ko']['Permite que a GPU copie texturas e tabelas direto da memória do jogo (SOTC_PC_MEMORY + TEX_DIRECT/GATHER), reduzindo engasgos ao entrar em áreas. Em 16 GB de RAM, "Sob demanda — 3 GB LRU" limita a memória fixa e descarta blocos frios com segurança.'] = 'GPU가 게임 메모리에서 직접 텍스처와 테이블을 복사해 구역 진입 시 끊김을 줄입니다(SOTC_PC_MEMORY + TEX_DIRECT/GATHER). 16 GB RAM에서는 "필요 시 — 3 GB LRU"가 고정 메모리를 제한하고 오래된 청크를 안전하게 해제합니다.'
TRANSLATIONS['ru']['Permite que a GPU copie texturas e tabelas direto da memória do jogo (SOTC_PC_MEMORY + TEX_DIRECT/GATHER), reduzindo engasgos ao entrar em áreas. Em 16 GB de RAM, "Sob demanda — 3 GB LRU" limita a memória fixa e descarta blocos frios com segurança.'] = 'Позволяет GPU копировать текстуры и таблицы напрямую из памяти игры (SOTC_PC_MEMORY + TEX_DIRECT/GATHER), снижая фризы при входе в зоны. При 16 ГБ ОЗУ режим «По запросу — 3 ГБ LRU» ограничивает закреплённую память и безопасно освобождает неиспользуемые блоки.'

TRANSLATIONS['es']['Afinidade de CPU da GPU (SOTC_PIN)'] = 'Afinidad de CPU de la GPU (SOTC_PIN)'
TRANSLATIONS['zh']['Afinidade de CPU da GPU (SOTC_PIN)'] = 'GPU 线程 CPU 亲和性 (SOTC_PIN)'
TRANSLATIONS['ko']['Afinidade de CPU da GPU (SOTC_PIN)'] = 'GPU 스레드 CPU 친화도 (SOTC_PIN)'
TRANSLATIONS['ru']['Afinidade de CPU da GPU (SOTC_PIN)'] = 'Привязка потоков GPU к CPU (SOTC_PIN)'

TRANSLATIONS['es']['Desligado (agendador do Linux)'] = 'Desactivado (planificador de Linux)'
TRANSLATIONS['zh']['Desligado (agendador do Linux)'] = '关闭（使用 Linux 调度器）'
TRANSLATIONS['ko']['Desligado (agendador do Linux)'] = '끄기 (Linux 스케줄러)'
TRANSLATIONS['ru']['Desligado (agendador do Linux)'] = 'Отключено (планировщик Linux)'

TRANSLATIONS['es']['1 núcleo exclusivo (GpuDraw)'] = '1 núcleo exclusivo (GpuDraw)'
TRANSLATIONS['zh']['1 núcleo exclusivo (GpuDraw)'] = '1 个独占核心 (GpuDraw)'
TRANSLATIONS['ko']['1 núcleo exclusivo (GpuDraw)'] = '전용 코어 1개 (GpuDraw)'
TRANSLATIONS['ru']['1 núcleo exclusivo (GpuDraw)'] = '1 выделенное ядро (GpuDraw)'

TRANSLATIONS['es']['2 núcleos exclusivos (GpuDraw + GpuComm)'] = '2 núcleos exclusivos (GpuDraw + GpuComm)'
TRANSLATIONS['zh']['2 núcleos exclusivos (GpuDraw + GpuComm)'] = '2 个独占核心 (GpuDraw + GpuComm)'
TRANSLATIONS['ko']['2 núcleos exclusivos (GpuDraw + GpuComm)'] = '전용 코어 2개 (GpuDraw + GpuComm)'
TRANSLATIONS['ru']['2 núcleos exclusivos (GpuDraw + GpuComm)'] = '2 выделенных ядра (GpuDraw + GpuComm)'

TRANSLATIONS['es']['3 núcleos exclusivos (GpuDraw + GpuComm + GpuReco)'] = '3 núcleos exclusivos (GpuDraw + GpuComm + GpuReco)'
TRANSLATIONS['zh']['3 núcleos exclusivos (GpuDraw + GpuComm + GpuReco)'] = '3 个独占核心 (GpuDraw + GpuComm + GpuReco)'
TRANSLATIONS['ko']['3 núcleos exclusivos (GpuDraw + GpuComm + GpuReco)'] = '전용 코어 3개 (GpuDraw + GpuComm + GpuReco)'
TRANSLATIONS['ru']['3 núcleos exclusivos (GpuDraw + GpuComm + GpuReco)'] = '3 выделенных ядра (GpuDraw + GpuComm + GpuReco)'

TRANSLATIONS['es']['Prende threads pesadas da GPU em núcleos físicos exclusivos (deixando o irmão SMT vazio) quando o jogo passa de 25 FPS. No Linux costuma empatar ou perder no desktop ocioso com 6 núcleos; teste em 1, 2 ou 3 núcleos.'] = 'Fija los hilos pesados de la GPU a núcleos físicos exclusivos (dejando vacío el hermano SMT) cuando el juego supera los 25 FPS. En Linux suele empatar o perder en escritorios con 6 núcleos en reposo; prueba 1, 2 o 3 núcleos.'
TRANSLATIONS['zh']['Prende threads pesadas da GPU em núcleos físicos exclusivos (deixando o irmão SMT vazio) quando o jogo passa de 25 FPS. No Linux costuma empatar ou perder no desktop ocioso com 6 núcleos; teste em 1, 2 ou 3 núcleos.'] = '当帧率超过 25 FPS 时，将繁重的 GPU 线程绑定到独占物理核心（保留 SMT 超线程空闲）。在空闲的 6 核 Linux 桌面上通常持平或略慢；可测试 1、2 或 3 个核心。'
TRANSLATIONS['ko']['Prende threads pesadas da GPU em núcleos físicos exclusivos (deixando o irmão SMT vazio) quando o jogo passa de 25 FPS. No Linux costuma empatar ou perder no desktop ocioso com 6 núcleos; teste em 1, 2 ou 3 núcleos.'] = '게임이 25 FPS를 넘으면 무거운 GPU 스레드를 전용 물리 코어에 고정합니다(SMT 형제 코어 비움). 유휴 상태의 6코어 Linux 데스크톱에서는 보통 비슷하거나 약간 느릴 수 있어 1, 2 또는 3코어로 테스트해 보세요.'
TRANSLATIONS['ru']['Prende threads pesadas da GPU em núcleos físicos exclusivos (deixando o irmão SMT vazio) quando o jogo passa de 25 FPS. No Linux costuma empatar ou perder no desktop ocioso com 6 núcleos; teste em 1, 2 ou 3 núcleos.'] = 'Закрепляет тяжёлые потоки GPU за выделенными физическими ядрами (оставляя второй поток SMT свободным) при частоте выше 25 FPS. На 6-ядерном ПК под Linux в простое результат часто равен планировщику или чуть ниже; проверьте 1, 2 или 3 ядра.'

# Accurate Linux vm.max_map_count + SIGSEGV diagnostic status.
TRANSLATIONS['es']['✓ Memória Linux: vm.max_map_count = {} (rastreamento SIGSEGV)'] = '✓ Memoria Linux: vm.max_map_count = {} (seguimiento SIGSEGV)'
TRANSLATIONS['zh']['✓ Memória Linux: vm.max_map_count = {} (rastreamento SIGSEGV)'] = '✓ Linux 内存：vm.max_map_count = {}（SIGSEGV 追踪）'
TRANSLATIONS['ko']['✓ Memória Linux: vm.max_map_count = {} (rastreamento SIGSEGV)'] = '✓ Linux 메모리: vm.max_map_count = {} (SIGSEGV 추적)'
TRANSLATIONS['ru']['✓ Memória Linux: vm.max_map_count = {} (rastreamento SIGSEGV)'] = '✓ Память Linux: vm.max_map_count = {} (отслеживание SIGSEGV)'

TRANSLATIONS['es']['⚠ Memória Linux: vm.max_map_count = {} (baixo — recomendado: sudo sysctl -w vm.max_map_count=1048576)'] = '⚠ Memoria Linux: vm.max_map_count = {} (bajo — recomendado: sudo sysctl -w vm.max_map_count=1048576)'
TRANSLATIONS['zh']['⚠ Memória Linux: vm.max_map_count = {} (baixo — recomendado: sudo sysctl -w vm.max_map_count=1048576)'] = '⚠ Linux 内存：vm.max_map_count = {}（偏低 — 建议：sudo sysctl -w vm.max_map_count=1048576）'
TRANSLATIONS['ko']['⚠ Memória Linux: vm.max_map_count = {} (baixo — recomendado: sudo sysctl -w vm.max_map_count=1048576)'] = '⚠ Linux 메모리: vm.max_map_count = {} (낮음 — 권장: sudo sysctl -w vm.max_map_count=1048576)'
TRANSLATIONS['ru']['⚠ Memória Linux: vm.max_map_count = {} (baixo — recomendado: sudo sysctl -w vm.max_map_count=1048576)'] = '⚠ Память Linux: vm.max_map_count = {} (низкий — рекомендуется: sudo sysctl -w vm.max_map_count=1048576)'

# Auto-updater banner, release-notes dialog, and progress strings.
TRANSLATIONS['es']['Nova versão disponível: v{} (atual: v{})'] = 'Nueva versión disponible: v{} (actual: v{})'
TRANSLATIONS['zh']['Nova versão disponível: v{} (atual: v{})'] = '发现新版本：v{}（当前：v{}）'
TRANSLATIONS['ko']['Nova versão disponível: v{} (atual: v{})'] = '새 버전 사용 가능: v{} (현재: v{})'
TRANSLATIONS['ru']['Nova versão disponível: v{} (atual: v{})'] = 'Доступна новая версия: v{} (текущая: v{})'

TRANSLATIONS['es']['Atualizar agora'] = 'Actualizar ahora'
TRANSLATIONS['zh']['Atualizar agora'] = '立即更新'
TRANSLATIONS['ko']['Atualizar agora'] = '지금 업데이트'
TRANSLATIONS['ru']['Atualizar agora'] = 'Обновить сейчас'

TRANSLATIONS['es']['Ver novidades'] = 'Ver novedades'
TRANSLATIONS['zh']['Ver novidades'] = '查看更新日志'
TRANSLATIONS['ko']['Ver novidades'] = '변경 사항 보기'
TRANSLATIONS['ru']['Ver novidades'] = 'Что нового'

TRANSLATIONS['es']['Atualização disponível'] = 'Actualización disponible'
TRANSLATIONS['zh']['Atualização disponível'] = '有可用更新'
TRANSLATIONS['ko']['Atualização disponível'] = '업데이트 가능'
TRANSLATIONS['ru']['Atualização disponível'] = 'Доступно обновление'

TRANSLATIONS['es']['Há uma versão nova: v{new} (você tem v{cur})'] = 'Hay una nueva versión: v{new} (tienes v{cur})'
TRANSLATIONS['zh']['Há uma versão nova: v{new} (você tem v{cur})'] = '发现新版本：v{new}（当前为 v{cur}）'
TRANSLATIONS['ko']['Há uma versão nova: v{new} (você tem v{cur})'] = '새 버전이 있습니다: v{new} (현재 v{cur})'
TRANSLATIONS['ru']['Há uma versão nova: v{new} (você tem v{cur})'] = 'Доступна новая версия: v{new} (установлена v{cur})'

TRANSLATIONS['es']['Pacote: {asset} ({size} MB) — Saves, cache de shaders e sotc.ini são mantidos.'] = 'Paquete: {asset} ({size} MB) — Se conservan partidas guardadas, caché de shaders y sotc.ini.'
TRANSLATIONS['zh']['Pacote: {asset} ({size} MB) — Saves, cache de shaders e sotc.ini são mantidos.'] = '安装包：{asset} ({size} MB) — 存档、着色器缓存和 sotc.ini 将保留。'
TRANSLATIONS['ko']['Pacote: {asset} ({size} MB) — Saves, cache de shaders e sotc.ini são mantidos.'] = '패키지: {asset} ({size} MB) — 저장 데이터, 셰이더 캐시 및 sotc.ini는 유지됩니다.'
TRANSLATIONS['ru']['Pacote: {asset} ({size} MB) — Saves, cache de shaders e sotc.ini são mantidos.'] = 'Пакет: {asset} ({size} MB) — сохранения, кэш шейдеров и sotc.ini сохраняются.'

TRANSLATIONS['es']['Sem notas de lançamento.'] = 'Sin notas de lanzamiento.'
TRANSLATIONS['zh']['Sem notas de lançamento.'] = '暂无发行说明。'
TRANSLATIONS['ko']['Sem notas de lançamento.'] = '릴리스 노트가 없습니다.'
TRANSLATIONS['ru']['Sem notas de lançamento.'] = 'Примечания к выпуску отсутствуют.'

TRANSLATIONS['es']['Baixar e instalar agora'] = 'Descargar e instalar ahora'
TRANSLATIONS['zh']['Baixar e instalar agora'] = '立即下载并安装'
TRANSLATIONS['ko']['Baixar e instalar agora'] = '지금 다운로드 및 설치'
TRANSLATIONS['ru']['Baixar e instalar agora'] = 'Скачать и установить'

TRANSLATIONS['es']['Abrir no GitHub'] = 'Abrir en GitHub'
TRANSLATIONS['zh']['Abrir no GitHub'] = '在 GitHub 上打开'
TRANSLATIONS['ko']['Abrir no GitHub'] = 'GitHub에서 열기'
TRANSLATIONS['ru']['Abrir no GitHub'] = 'Открыть на GitHub'

TRANSLATIONS['es']['Depois'] = 'Después'
TRANSLATIONS['zh']['Depois'] = '稍后'
TRANSLATIONS['ko']['Depois'] = '나중에'
TRANSLATIONS['ru']['Depois'] = 'Позже'

TRANSLATIONS['es']['O destino de instalação não tem permissão de escrita:\n{target}\n\nMova o jogo/AppImage para sua pasta de usuário ou baixe manualmente no GitHub. Abrir a página?'] = 'La ruta de instalación no tiene permiso de escritura:\n{target}\n\nMueve el juego/AppImage a tu carpeta de usuario o descárgalo manualmente en GitHub. ¿Abrir la página?'
TRANSLATIONS['zh']['O destino de instalação não tem permissão de escrita:\n{target}\n\nMova o jogo/AppImage para sua pasta de usuário ou baixe manualmente no GitHub. Abrir a página?'] = '安装目标目录没有写入权限：\n{target}\n\n请将游戏/AppImage 移动到用户目录，或前往 GitHub 手动下载。是否打开页面？'
TRANSLATIONS['ko']['O destino de instalação não tem permissão de escrita:\n{target}\n\nMova o jogo/AppImage para sua pasta de usuário ou baixe manualmente no GitHub. Abrir a página?'] = '설치 위치에 쓰기 권한이 없습니다:\n{target}\n\n게임/AppImage를 사용자 폴더로 옮기거나 GitHub에서 수동으로 다운로드하세요. 페이지를 열까요?'
TRANSLATIONS['ru']['O destino de instalação não tem permissão de escrita:\n{target}\n\nMova o jogo/AppImage para sua pasta de usuário ou baixe manualmente no GitHub. Abrir a página?'] = 'Каталог установки недоступен для записи:\n{target}\n\nПереместите игру/AppImage в домашнюю папку или скачайте вручную с GitHub. Открыть страницу?'

TRANSLATIONS['es']['Atualizando para v{}'] = 'Actualizando a v{}'
TRANSLATIONS['zh']['Atualizando para v{}'] = '正在更新至 v{}'
TRANSLATIONS['ko']['Atualizando para v{}'] = 'v{}(으)로 업데이트 중'
TRANSLATIONS['ru']['Atualizando para v{}'] = 'Обновление до v{}'

TRANSLATIONS['es']['Conectando ao GitHub…'] = 'Conectando a GitHub…'
TRANSLATIONS['zh']['Conectando ao GitHub…'] = '正在连接 GitHub…'
TRANSLATIONS['ko']['Conectando ao GitHub…'] = 'GitHub에 연결 중…'
TRANSLATIONS['ru']['Conectando ao GitHub…'] = 'Подключение к GitHub…'

TRANSLATIONS['es']['Verificando integridade (SHA-256)…'] = 'Verificando integridad (SHA-256)…'
TRANSLATIONS['zh']['Verificando integridade (SHA-256)…'] = '正在校验完整性 (SHA-256)…'
TRANSLATIONS['ko']['Verificando integridade (SHA-256)…'] = '무결성 확인 중 (SHA-256)…'
TRANSLATIONS['ru']['Verificando integridade (SHA-256)…'] = 'Проверка целостности (SHA-256)…'

TRANSLATIONS['es']['Extraindo arquivos…'] = 'Extrayendo archivos…'
TRANSLATIONS['zh']['Extraindo arquivos…'] = '正在解压文件…'
TRANSLATIONS['ko']['Extraindo arquivos…'] = '파일 압축 해제 중…'
TRANSLATIONS['ru']['Extraindo arquivos…'] = 'Распаковка файлов…'

TRANSLATIONS['es']['Instalando e reiniciando…'] = 'Instalando y reiniciando…'
TRANSLATIONS['zh']['Instalando e reiniciando…'] = '正在安装并重启…'
TRANSLATIONS['ko']['Instalando e reiniciando…'] = '설치 및 재시작 중…'
TRANSLATIONS['ru']['Instalando e reiniciando…'] = 'Установка и перезапуск…'

TRANSLATIONS['es']['Cancelar'] = 'Cancelar'
TRANSLATIONS['zh']['Cancelar'] = '取消'
TRANSLATIONS['ko']['Cancelar'] = '취소'
TRANSLATIONS['ru']['Cancelar'] = 'Отмена'

TRANSLATIONS['es']['Cancelando…'] = 'Cancelando…'
TRANSLATIONS['zh']['Cancelando…'] = '正在取消…'
TRANSLATIONS['ko']['Cancelando…'] = '취소 중…'
TRANSLATIONS['ru']['Cancelando…'] = 'Отмена…'

TRANSLATIONS['es']['Atualização cancelada.'] = 'Actualización cancelada.'
TRANSLATIONS['zh']['Atualização cancelada.'] = '更新已取消。'
TRANSLATIONS['ko']['Atualização cancelada.'] = '업데이트가 취소되었습니다.'
TRANSLATIONS['ru']['Atualização cancelada.'] = 'Обновление отменено.'

TRANSLATIONS['es']['Não foi possível aplicar a atualização no pacote portátil.'] = 'No se pudo aplicar la actualización al paquete portátil.'
TRANSLATIONS['zh']['Não foi possível aplicar a atualização no pacote portátil.'] = '无法将更新应用到便携包。'
TRANSLATIONS['ko']['Não foi possível aplicar a atualização no pacote portátil.'] = '포터블 패키지에 업데이트를 적용할 수 없습니다.'
TRANSLATIONS['ru']['Não foi possível aplicar a atualização no pacote portátil.'] = 'Не удалось установить обновление в портативный пакет.'
