# Simulación gastronómica

Desde esta carpeta, activá la versión de `.nvmrc` con node-environment y ejecutá `npm ci`, `npm test` y `npm run build`. Python 3 sirve los archivos de prueba en loopback. `DEMO_BASE=/demo/ npm run build` permite comprobar el alojamiento bajo un prefijo. Para previsualizar manualmente la compilación normal, usá `python3 -m http.server --bind 127.0.0.1 --directory dist`.

Editá la composición en `src/pages/index.astro`. Mové las etiquetas para reordenar. Para retirar Preguntas frecuentes, quitá `<Faq … />`, su importación, los datos importados y el enlace correspondiente en `links`. Cambiá los textos y la carta en `src/content/landing.ts` y la identidad en `src/styles/identity.css`. Los componentes generan HTML y reciben sus datos por props.

El PNG es un recurso técnico neutro. La carta, los horarios y el flujo local de reservas son datos de prueba. El layout emite `noindex` para esta simulación. Al reutilizarlo en un sitio público, revisá esa directiva y completá el SEO de producción.

## Versiones y procesamiento de imágenes

Astro 6 se eligió para este ejemplo por sus componentes reutilizables con props, sus rutas por archivo y su salida estática sin adaptador. La versión `6.4.8` está fijada en el manifiesto y el lockfile. Su requisito de Node es `>=22.12.0`. El ejemplo fija el Node `26.13.0` disponible en el entorno y se comprobó con npm `11.20.0`. Node se usa en la instalación y la compilación. El alojamiento solo sirve el contenido de `dist/`. Los cambios de versión se deciden y prueban explícitamente. [Guía de Astro 6](https://docs.astro.build/en/guides/upgrade-to/v6/).

npm 11 puede advertir que el script de instalación de Sharp `0.34.5` no está cubierto por `allowScripts`. La advertencia se refiere a la configuración de scripts del paquete nativo. El hero usa un `<img>` con un PNG de `public/` que Astro copia sin transformar. Por eso la funcionalidad actual no depende de Sharp. Se comprobó también con `npm ci --ignore-scripts` y las pruebas funcionales. Si un proyecto incorpora imágenes procesadas por Astro, debe verificar ese flujo y sus dependencias en su entorno de compilación. [Imágenes en Astro](https://docs.astro.build/en/guides/images/) · [Configuración de npm](https://docs.npmjs.com/cli/v11/using-npm/config/#allowscripts).
