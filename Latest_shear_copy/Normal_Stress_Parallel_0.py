import STZ
max_alpha = 0.2
max_beta =0.4
total_disp_steps = 349

for size_of_cluster in [1013]:
    for i in range(1,16):
        STZ.Normal_Stress_Matrix_p(size_of_cluster,max_alpha,max_beta,total_disp_steps,i,1,1,0)