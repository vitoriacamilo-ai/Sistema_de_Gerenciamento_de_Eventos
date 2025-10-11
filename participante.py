class Participante:
    def _init_(self, nome, email, evento_inscrito):
        self.__nome = nome
        self.__email = email
        self.__evento_inscrito = evento_inscrito 
        
    #propriedades para acessar os atributos privados
    
    @property
    def nome(self):
        return self.__nome
    
    @property
    def email(self):
        return self.__email
    
    @property
    def presente (self):
        return self.__evento_inscrito
    #listar evento 
    

        
