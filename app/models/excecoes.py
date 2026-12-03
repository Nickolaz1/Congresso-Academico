class ErroDeNegocio(Exception):
    pass


class NaoEncontradoError(ErroDeNegocio):
    pass


class ConflitoError(ErroDeNegocio):
    pass


class DadoInvalidoError(ErroDeNegocio):
    pass
