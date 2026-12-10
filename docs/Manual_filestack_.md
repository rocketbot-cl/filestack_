



# Filestack
  
Upload, edit and download images  

*Read this in other languages: [English](Manual_filestack_.md), [Português](Manual_filestack_.pr.md), [Español](Manual_filestack_.es.md)*
  
![banner](imgs/Banner_filestack_.png o jpg)
## How to install this module
  
To install the module in Rocketbot Studio, it can be done in two ways:
1. Manual: __Download__ the .zip file and unzip it in the modules folder. The folder name must be the same as the module and inside it must have the following files and folders: \__init__.py, package.json, docs, example and libs. If you have the application open, refresh your browser to be able to use the new module.
2. Automatic: When entering Rocketbot Studio on the right margin you will find the **Addons** section, select **Install Mods**, search for the desired module and press install.  


## Description of the commands

### Upload Image
  
Upload Image
|Parameters|Description|example|
| --- | --- | --- |
|Api Key||ovx7TZ12QkCKXbDX04u|
|Path to file||C:/Users/Usuario/Desktop/img.jpg|
|Assign result to a variable||Variable|
|Optional timeout (seconds)|Optional timeout for each request. Leave blank to use the default values.|seconds|

### Resize Image
  
Resize Image
|Parameters|Description|example|
| --- | --- | --- |
|Image ID||ovx7TZ12QkCKXbDX04u|
|Width||500|
|Height||500|
|Scale||500|
|Assign result to a variable||Variable|
|Optional timeout (seconds)|Optional timeout for each request. Leave blank to use the default values.|seconds|

### Crop Image
  
Crop Image
|Parameters|Description|example|
| --- | --- | --- |
|Image ID||ovx7TZ12QkCKXbDX04u|
|Position X||10|
|Position Y||10|
|Width||500|
|Height||500|
|Assign result to a variable||Variable|
|Optional timeout (seconds)|Optional timeout for each request. Leave blank to use the default values.|seconds|

### Download Image
  
Download Image
|Parameters|Description|example|
| --- | --- | --- |
|Image ID||ovx7TZ12QkCKXbDX04u|
|Path to save it||C:/Users/Usuario/Desktop|
|File name||test.jpg|
|Optional timeout (seconds)|Optional timeout for each request. Leave blank to use the default values.|seconds|
