
semanticTypes = ['Static', 'Group', 'String', 'Bit Field', 'Bytes']
semantic_Functions = ['Command', 'Length', 'Delim', 'CheckSum', 'Aligned', 'Filename']

tftp_Syntax_Groundtruth = {}
#(k,v)存储语法groundtruth，k代表command type field的值，v代表本type cluster的字段边界的offset
 

#Groundtruth: user need fill it based on protocol specifications + Wireshark

tftp_Semantic_Groundtruth = {}

tftp_Semantic_Functions_Groundtruth = {}



# no length field
tftp_lengthOffset = '' 

tftp_commandOffset = '0,1'

'''Semantic-Type'''

tftp_Semantic_Groundtruth[0] = {
    '0,1':semanticTypes[1],
    '2,3,4,5,6,7,8,9,10,11':semanticTypes[2],
    '12,13,14,15,16,17':semanticTypes[0],
    }
tftp_Semantic_Groundtruth[1] = {
    '0,1':semanticTypes[1],
    '2,3,4,5,6,7,8,9,10':semanticTypes[2],
    '11,12,13,14,15,16':semanticTypes[0],
    }
tftp_Semantic_Groundtruth[2] = {
    '0,1':semanticTypes[1],
    '2,3,4':semanticTypes[2],
    '5,6,7,8,9,10':semanticTypes[0],
    }

'''Semantic-Func'''

tftp_Semantic_Functions_Groundtruth[0] = {
    '0,1':semantic_Functions[0],
    '2,3,4,5,6,7,8,9,10,11':semantic_Functions[5],
}

tftp_Semantic_Functions_Groundtruth[1] = {
    '0,1':semantic_Functions[0],
    '2,3,4,5,6,7,8,9,10':semantic_Functions[5],
}

tftp_Semantic_Functions_Groundtruth[1] = {
    '0,1':semantic_Functions[0],
    '2,3,4':semantic_Functions[5],
}

for i in list(range(2)): 
    tftp_Syntax_Groundtruth[i] = [-1,1,11,17]
    tftp_Semantic_Groundtruth[i] = tftp_Semantic_Groundtruth[0]
    tftp_Semantic_Functions_Groundtruth[i] = tftp_Semantic_Functions_Groundtruth[0]

for i in list(range(2, 4)): 
    tftp_Syntax_Groundtruth[i] = [-1,1,10,16]
    tftp_Semantic_Groundtruth[i] = tftp_Semantic_Groundtruth[1]
    tftp_Semantic_Functions_Groundtruth[i] = tftp_Semantic_Functions_Groundtruth[1]

tftp_Syntax_Groundtruth[4] = [-1,1,4,10]
tftp_Semantic_Groundtruth[4] = tftp_Semantic_Groundtruth[3]
tftp_Semantic_Functions_Groundtruth[4] = tftp_Semantic_Functions_Groundtruth[3]
