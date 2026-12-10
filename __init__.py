# coding: utf-8
"""
Base para desarrollo de modulos externos.
Para obtener el modulo/Funcion que se esta llamando:
     GetParams("module")

Para obtener las variables enviadas desde formulario/comando Rocketbot:
    var = GetParams(variable)
    Las "variable" se define en forms del archivo package.json

Para modificar la variable de Rocketbot:
    SetVar(Variable_Rocketbot, "dato")

Para obtener una variable de Rocketbot:
    var = GetVar(Variable_Rocketbot)

Para obtener la Opcion seleccionada:
    opcion = GetParams("option")


Para instalar librerias se debe ingresar por terminal a la carpeta "libs"
    
    pip install <package> -t .

"""

import importlib
import os
import sys

base_path = tmp_global_obj["basepath"]
cur_path = os.path.join(base_path,'modules','filestack_')
libs_path = os.path.join(cur_path , 'libs')
if libs_path in sys.path:
    sys.path.remove(libs_path)
sys.path.insert(0, libs_path)
importlib.invalidate_caches()
for _module_name in list(sys.modules):
    if _module_name == "filestack" or _module_name.startswith("filestack."):
        sys.modules.pop(_module_name, None)
from filestack import Client
from filestack import Filelink
from filestack import utils as filestack_utils

import filestack as _filestack_package

_filestack_models = importlib.import_module("filestack.models")
_filestack_models_complete = True
for _filestack_name in ("Filelink", "Client", "Transformation", "Security", "AudioVisual"):
    if not hasattr(_filestack_models, _filestack_name):
        _filestack_models_complete = False
        break
if not _filestack_models_complete:
    _filestack_models = importlib.reload(_filestack_models)
_filestack_package.models = _filestack_models

DEFAULT_CONNECT_TIMEOUT = 30
DEFAULT_READ_TIMEOUT = 300
GET_READ_TIMEOUT = 60


def _timeout_for_method(
    method,
    timeout_opcional=None,
    _defaults=(DEFAULT_CONNECT_TIMEOUT, DEFAULT_READ_TIMEOUT, GET_READ_TIMEOUT),
):
    default_connect_timeout, default_read_timeout, get_read_timeout = _defaults
    if timeout_opcional not in (None, ""):
        timeout = float(timeout_opcional)
        if timeout <= 0:
            raise ValueError("timeout_opcional must be greater than zero.")
        return timeout, timeout
    read_timeout = get_read_timeout if method.upper() == "GET" else default_read_timeout
    return default_connect_timeout, read_timeout


filestack_requests = filestack_utils.requests
if "handle_request" in getattr(filestack_requests, "__dict__", {}):
    del filestack_requests.__dict__["handle_request"]
original_handle_request = filestack_requests.handle_request


def _handle_request_with_timeout(
    method,
    *args,
    _timeout_helper=_timeout_for_method,
    _requests=filestack_requests,
    _original_handle_request=original_handle_request,
    **kwargs
):
    kwargs.setdefault(
        "timeout",
        _timeout_helper(
            method, getattr(_requests, "_timeout_opcional", None)
        )
    )
    return _original_handle_request(method, *args, **kwargs)


filestack_requests.handle_request = _handle_request_with_timeout
filestack_requests._timeout_defaults_applied = True
if not hasattr(filestack_requests, "_timeout_opcional"):
    filestack_requests._timeout_opcional = None

"""
    Obtengo el modulo que fue invocado
"""
module = GetParams("module")
filestack_requests._timeout_opcional = GetParams("timeout_opcional")

if module == "upload_":

    try:
        key_ = GetParams('key_')
        path_ = GetParams('path_')
        var_ = GetParams('id_')

        client = Client(key_)

        params = {'mimetype': 'image/png'}
        new_filelink = client.upload(filepath=path_)
        id = os.path.basename(new_filelink.url)
        SetVar(var_,id)

    except Exception as e:
        PrintException()
        raise Exception(e)

if module == "resize":

    id_ = GetParams('id_')
    width_ = GetParams('width_')
    height_ = GetParams('height_')
    check_ = GetParams('check_')
    var_ = GetParams('var_')

    try:
        filelink = Filelink(id_)

        if check_ == True:
            filelink = (
                # filelink.resize(width=width_, height=height_, fit="clip", align="top")
                filelink.resize(width=width_, height=height_, fit="scale").store()
            )

            id = os.path.basename(filelink.url)
            print(id)

        else:
            filelink = (
                filelink.resize(width=width_, height=height_, fit="clip").store()
            )
            id = os.path.basename(filelink.url)

        SetVar(var_,id)

    except Exception as e:
        PrintException()
        raise Exception(e)

if module == "crop":

    id_ = GetParams('id_')
    x_ = GetParams('x_')
    y_ = GetParams('y_')
    width_ = GetParams('width_')
    height_ = GetParams('height_')
    var_ = GetParams('var_')

    try:
        filelink = Filelink(id_)

        filelink = (
            filelink.crop(dim=[x_, y_, width_, height_]).store()
        )

        id = os.path.basename(filelink.url)

        SetVar(var_, id)
    except Exception as e:
        PrintException()
        raise Exception(e)


if module == "download_":

    id_ = GetParams('id_')
    path_ = GetParams('path_')
    path_ = os.path.normpath(path_)
    name_ = GetParams('name_')

    try:
        file_ = os.path.join(path_,name_)
        print(file_)

        filelink = Filelink(id_)
        save_ = filelink.download(file_)

    except Exception as e:
        PrintException()
        raise Exception(e)

