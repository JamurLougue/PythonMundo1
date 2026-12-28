arquivo = open('ArquivoTexto.txt', 'w')

arquivo.write('Curso Python')
arquivo.write(' Ultima aula pratica')
arquivo.close()


leitura = open('ArquivoTexto.txt', 'r')
print(leitura.read())
leitura.close()