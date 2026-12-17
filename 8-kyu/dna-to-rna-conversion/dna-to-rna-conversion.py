def dna_to_rna(dna):
    
    output = ''
​
    for item in dna:
        if item is 'T':
            output += 'U'
        else:
            output += item
​
    return output