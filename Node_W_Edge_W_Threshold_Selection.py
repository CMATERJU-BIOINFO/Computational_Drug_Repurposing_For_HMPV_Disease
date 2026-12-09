# -*- coding: utf-8 -*-
"""
Created on Mon Mar 24 19:38:54 2025

@author: Sovan
"""

import statistics
import math

path_set='D:\\hmpv\\Final outputs\\'

file_input1 = open(path_set+'ultmt_score_inclng_node_weight_desc_order.txt', 'r')
prtn_rnkngss = file_input1.readlines()

nodes=[]
count=0

with open(path_set+'Merged1.txt', 'r') as in_file:
    stripped = (line.strip() for line in in_file)
    for line in stripped:
        line1=line.split()
        count=count+1
        if count!=1:
            nodes.append(line1[0])
            nodes.append(line1[1])
        
up_nodes=list(set(nodes))

sub=['Q6WB93','Q6WB94','Q6WB95','Q6WB96','Q6WB97','Q6WB98','Q6WB99','Q6WBA1','Q8B9Q8']

up_nodes= list(set(up_nodes).difference(set(sub)))

file_output1 = open(path_set+'selected_thresholds.txt', 'w')

prtn_rank = []

for line in prtn_rnkngss:
    line=line.strip('\n')
    store = line.split('|')
    prtn_rank.append(float(store[1]))

arthmtc_mean = statistics.mean(prtn_rank)

stndrd_dev = statistics.stdev(prtn_rank)

# k=1
low_thrshld = arthmtc_mean + (1 * stndrd_dev * (1 - (1 / (1 + math.pow(stndrd_dev, 2)))))

file_output1.write('low threshold' + '|' + str(low_thrshld) + '\n')

# k=2
medium_thrshld = arthmtc_mean + (2 * stndrd_dev * (1 - (1 / (1 + math.pow(stndrd_dev, 2)))))

file_output1.write('medium threshold' + '|' + str(medium_thrshld) + '\n')

# k=3
high_thrshld = arthmtc_mean + (3 * stndrd_dev * (1 - (1 / (1 + math.pow(stndrd_dev, 2)))))

file_output1.write('high threshold' + "|" + str(high_thrshld) + '\n')

file_output1.close()

file_output2 = open(path_set+'low_threshold_spreaders.txt', 'w')
file_output3 = open(path_set+'medium_threshold_spreaders.txt', 'w')
file_output4 = open(path_set+'high_threshold_spreaders.txt', 'w')

for line in prtn_rnkngss:
    line=line.strip('\n')
    store = line.split('|')
    if (float(store[1])>low_thrshld):
        file_output2.writelines(line+'\n')
    if (float(store[1])>medium_thrshld):
        file_output3.writelines(line+'\n')
    if (float(store[1])>high_thrshld):
        file_output4.writelines(line+'\n')
        
file_output2.close()
file_output3.close()
file_output4.close()








