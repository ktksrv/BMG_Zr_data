import STZ
max_alpha = 0.2
max_beta =0.4
total_disp_steps = 349

#for size_of_cluster in [666]:
#    for i in range(17,21):
#        STZ.Normal_Stress_Matrix_p(size_of_cluster,max_alpha,max_beta,total_disp_steps,i,80,10,5)

for size_of_cluster in [851]:
    for i in range(1,3):
        STZ.Normal_Stress_Matrix_p(size_of_cluster,max_alpha,max_beta,total_disp_steps,i,80,10,5)

#for size_of_cluster in [1013]:
#    for i in range(1,7):
#        STZ.Normal_Stress_Matrix_p(size_of_cluster,max_alpha,max_beta,total_disp_steps,i,80,10,5)

#for size_of_cluster in [1499,2228]:
#    for i in range(1,6):
#        STZ.Normal_Stress_Matrix_p(size_of_cluster,max_alpha,max_beta,total_disp_steps,i,80,10,5)

for size_of_cluster in [1985]:
    for i in range(4,5):
        STZ.Normal_Stress_Matrix_p(size_of_cluster,max_alpha,max_beta,total_disp_steps,i,80,10,5)
