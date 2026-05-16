#
# Esse arquivo é totalmente de exemplo do uso do Design Pattern Facade
#
#

class CPU:
    def start(self):
        print("CPU inicializada")


class Memoria:

    def load(self):
        print("Memória carregada")


class DiscoRigido:

    def leitura(self):
        print("Leitura do HD concluída")


class PcFacade:
    """ Facade simplificada para gerenciar classes que compõem um PC"""

    def __init__(self):
        """ Inicializando o Facade com as classes para criar a interface unificada """

        self.cpu = CPU()
        self.memoria = Memoria()
        self.hd = DiscoRigido()

    def start_pc(self):
        """ Método que já engloba numa única função os métodos das outras classes """
        self.cpu.start()
        self.memoria.load()
        self.hd.leitura()


# Uso
computer = PcFacade()
computer.start_pc()


# -------------------------------------------------------------------------------------------------------
# Sem o padrão Facade, cada objeto precisaria interagir diretamente com cada componente do computador
# (CPU, Memória e DiscoRigido) individualmente.
# Com o facade, não se precisa saber como o sistema funciona internamente,
# pois ele oferece uma ‘interface’ única e simplificada.
# -------------------------------------------------------------------------------------------------------
#
# Uso SEM Facade
#

cpu = CPU()
memoria = Memoria()
hd = DiscoRigido()

cpu.start()
memoria.load()
hd.leitura()

