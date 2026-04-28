conjunto_a = {1,2,3,4}
conjunto_b = {3,4,5,6}

# UNIÃO (Juntar os dois conjuntos)
uniao = conjunto_a | conjunto_b
print(uniao)

# INTERSECÇÃO - junta elementos em comum
inter = conjunto_a & conjunto_b
print(inter)

# DIFERENCA - estao no A mas nao estao no B 
difer = conjunto_a - conjunto_b
print(difer)

# diferenca simetrica 
difer_sim = conjunto_a ^ conjunto_b
print(difer_sim)