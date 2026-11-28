# 03 · Manual de marca — LUMI & FRIENDS

> Todos los archivos de esta carpeta se generan con `node lumi-friends/tools/build-brand-assets.mjs`. Los **SVG son editables** (Figma, Illustrator, Inkscape o Canva) y los **PNG** están listos para subir.
> El diseño 2D vectorial es la **referencia canónica de forma, color y proporción**. Los renders 3D cinematográficos se generan a partir de él (ver 04-personajes y 11-prompts).

## 1. Piezas entregadas

| Pieza | Archivo | Uso |
|---|---|---|
| Logotipo principal | `svg/logo-principal.svg` / `png/logo-principal.png` | Intro, web, documentos |
| Logotipo principal (fondo oscuro) | `logo-principal-oscuro` | LUMI DREAMS, fondos nocturnos |
| Logotipo secundario horizontal | `logo-secundario-horizontal` | Cabeceras, marcas de agua discretas |
| Isotipo | `isotipo` | Favicon, sello, icono de app |
| Foto de perfil YouTube 800×800 | `youtube-foto-perfil-800` | Perfil del canal (se recorta en círculo) |
| Banner YouTube 2560×1440 | `youtube-banner-2560x1440` | Todo el contenido clave dentro de la **zona segura 1546×423** |
| Plantillas de miniatura 1280×720 | `miniatura-plantilla-{music,adventures,dreams}` | Una por colección |
| Lineup y escala | `personajes-lineup` | Biblia visual |
| Hojas de expresiones | `expresiones-{lumi,nuba,bombo,pixel}` | Consistencia emocional |
| Mapa | `mapa-valle-luminoso` | Universo |
| Paleta | `paleta-cromatica` | Referencia de color |

## 2. Paleta cromática

| Nombre | HEX | Uso |
|---|---|---|
| Naranja Lumi | `#FF8A3D` | Color principal, Lumi, LUMI MUSIC |
| Naranja profundo | `#E8692A` | Sombras de Lumi, contornos de texto |
| Crema | `#FFF1D9` | Fondos claros, hocico de Lumi |
| Turquesa | `#22B8B0` | Pañuelo de Lumi, Pixel, LUMI ADVENTURES, «& FRIENDS» |
| Turquesa claro | `#7FE0D6` | Brillo de pantalla de Pixel |
| Lavanda | `#B9A3E3` | Nuba, LUMI DREAMS (acento) |
| Amarillo Bombo | `#FFD23F` | Peto de Bombo |
| Tinta | `#2D2A4A` | Texto, ojos (nunca negro puro) |
| Noche Dreams | `#1C2A4F` | Fondo de LUMI DREAMS |
| Oro estrella | `#FFC94D` | Estrellas, antena de Pixel, magia |
| Hoja | `#7BC67E` | Naturaleza |
| Cielo | `#9ED8F0` | Cielos diurnos |

**Contraste:** el texto en Tinta sobre Crema supera el nivel AA. Los textos blancos sobre Naranja o Turquesa deben llevar contorno (miniaturas) o ser de 24 px o más en negrita.

## 3. Tipografías (licencia SIL Open Font, uso comercial libre)

- **Fredoka** (600/700): logotipo, títulos y miniaturas. Redondeada y amable.
- **Nunito** (600/800): textos, subtítulos y descripciones. Muy legible.

Los archivos y licencias están en `fuentes/`. Para subtítulos en vídeo: Nunito 800, blanca con contorno Tinta de 4 px y un máximo de 2 líneas.

## 4. Reglas del logotipo

- Área de respeto: la altura de la «L» alrededor de todo el logo.
- Tamaño mínimo: 180 px de ancho en digital.
- Sobre fondos oscuros se usa la versión `oscuro`.
- **No:** deformar, cambiar colores, añadir sombras duras, rotar ni colocar sobre fondos con mucho detalle.
- **La estrella sobre la «i»** es el elemento gráfico recurrente (transiciones, separadores, brillo de la magia).

## 5. Identidad visual por colección

| | LUMI MUSIC | LUMI ADVENTURES | LUMI DREAMS |
|---|---|---|---|
| Color dominante | Amarillo → Naranja | Turquesa claro → Turquesa | Azul noche + Lavanda |
| Luz | Sol de media mañana, cálida | Luz de tarde dorada con contraluces | Luna, faroles y luciérnagas (2700 K) |
| Cámara | Planos medios y bailes frontales | Variedad de planos y travellings suaves | Planos largos, movimientos lentos y fundidos |
| Etiqueta en miniatura | Pastilla blanca, texto naranja | Pastilla blanca, texto turquesa | Pastilla lavanda, texto blanco |
| Ritmo de montaje | Al compás (2–4 s por plano) | 3–6 s | 6–12 s, fundidos de 1–2 s |

## 6. Intro y outro

**Intro (4 s, igual en todos los vídeos):**
1. 0,0–1,0 s: fondo crema y una estrella dorada que cae suavemente.
2. 1,0–2,5 s: la estrella se posa sobre la «i» mientras el logotipo aparece con un rebote suave (escala de 0,9 a 1,0, sin destello).
3. 2,5–4,0 s: Lumi asoma por la izquierda y saluda. Suena el **motivo sonoro de 3 notas** (ver identidad sonora).
- En DREAMS la intro es de 6 s, con fondo noche, la estrella más lenta y la versión de nana del motivo.

**Outro (8–10 s):** los cuatro amigos se despiden con la mano y aparece el texto «¡Hasta pronto!». **No hay llamadas a suscribirse dirigidas a niños** ni pantallas finales (no están disponibles en contenido para niños). El mensaje adulto opcional aparece en pequeño: «Más canciones en la lista LUMI MUSIC».

## 7. Identidad sonora

- **Motivo de marca (3 notas):** Sol4–Do5–Mi5 (5ª → 1ª → 3ª en Do mayor), en celesta + marimba y con duración ≤ 1,5 s. Archivo MIDI: `12-recursos-audiovisuales/midi/motivo-marca.mid`.
- **Timbre de cada personaje:**
  - Lumi: glockenspiel + ukelele (cálido y luminoso).
  - Nuba: flauta suave + arpa (delicado).
  - Bombo: tuba de juguete + bombo suave y pandereta (divertido, sin golpes fuertes).
  - Pixel: sintetizador suave de onda cuadrada filtrada + bleeps cortos (amables, nunca agudos ni estridentes).
- **Normas de mezcla:** −14 LUFS integrados en Music/Adventures y −18 LUFS en Dreams. Pico máximo −1 dBTP. Sin efectos por encima de −6 dB respecto a la voz.

## 8. Recursos para redes (adultos)

Plantillas derivadas: 1080×1080 (Instagram), 1080×1920 (historias y Shorts) y 1000×1500 (Pinterest). Se componen con los SVG de personajes y la paleta. Las redes sociales se dirigen **a padres y educadores**, nunca a menores.
