



# Filestack
  
Módulo para subir, editar y descargar imágenes  

*Read this in other languages: [English](Manual_filestack_.md), [Português](Manual_filestack_.pr.md), [Español](Manual_filestack_.es.md)*
  
![banner](imgs/Banner_filestack_.png o jpg)
## Como instalar este módulo
  
Para instalar el módulo en Rocketbot Studio, se puede hacer de dos formas:
1. Manual: __Descargar__ el archivo .zip y descomprimirlo en la carpeta modules. El nombre de la carpeta debe ser el mismo al del módulo y dentro debe tener los siguientes archivos y carpetas: \__init__.py, package.json, docs, example y libs. Si tiene abierta la aplicación, refresca el navegador para poder utilizar el nuevo modulo.
2. Automática: Al ingresar a Rocketbot Studio sobre el margen derecho encontrara la sección de **Addons**, seleccionar **Install Mods**, buscar el modulo deseado y presionar install.  


## Descripción de los comandos

### Subir Imagen
  
Subir Imagen
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|Api Key||ovx7TZ12QkCKXbDX04u|
|Ruta al archivo||C:/Users/Usuario/Desktop/img.jpg|
|Asignar resultado a variable||Variable|
|Timeout opcional (segundos)|Timeout opcional para cada solicitud en segundos. Vacio usa los valores predeterminados.|segundos|

### Redimensionar
  
Redimensionar Imagen
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|ID Imagen||ovx7TZ12QkCKXbDX04u|
|Ancho||500|
|Alto||500|
|Escalar||500|
|Asignar resultado a variable||Variable|
|Timeout opcional (segundos)|Timeout opcional para cada solicitud en segundos. Vacio usa los valores predeterminados.|segundos|

### Cortar Imagen
  
Cortar Imagen
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|ID Imagen||ovx7TZ12QkCKXbDX04u|
|Posición X||10|
|Posición Y||10|
|Ancho||500|
|Alto||500|
|Asignar resultado a variable||Variable|
|Timeout opcional (segundos)|Timeout opcional para cada solicitud en segundos. Vacio usa los valores predeterminados.|segundos|

### Descargar Imagen
  
Descargar Imagen
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|ID Imagen||ovx7TZ12QkCKXbDX04u|
|Ruta donde descargar||C:/Users/Usuario/Desktop|
|Nombre de archivo||test.jpg|
|Timeout opcional (segundos)|Timeout opcional para cada solicitud en segundos. Vacio usa los valores predeterminados.|segundos|
