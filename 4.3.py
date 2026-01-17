grades=[3.0,5.0,2.0,3.5,4.0,4.0,3.5,2.0,4.0,2.0]
gradessans2=list(filter(lambda x:x!=2,grades))
print(format(sum(gradessans2)/len(gradessans2),".2f"))