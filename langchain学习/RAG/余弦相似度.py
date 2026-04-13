"""
    计算两个向量的余弦相似度（只考虑方向相似度，不考虑长度）
    参数：
        vec_a(np.array): 向量A
        vec_b(np.array): 向量B
    返回：
        float：余弦相似度结果，范围[-1,1]，越接近1方向越一致
    公式：
        余弦相似度 = AB向量的点积 / (A向量的模 * B向量的模)
        cos_sim = (vec_a · vec_b) / (||vec_a|| * ||vec_b||)
        拆解：
        1.点积：vec_a · vec_b = vec_a[0] * vec_b[0] + vec_a[1] * vec_b[1] + ... + vec_a[N] * vec_b[N] 这里之所以到N，是因为向量可以有N个维度
        2.模长：||vec_a|| = √(vec_a[0]² + vec_a[1]² + ... + vec_a[N]²)
        3.模长：||vec_b|| = √(vec_b[0] + vec_b[1]²) + ... + vec_b[N]²)

    参考向量：
        A[0.5,0.5]
        B[0.7,0.7]
        C[0.7,0.5]
        D[-0.6,-0.5]

"""
import math

import numpy as np


def get_doc(vec_a, vec_b):
     """计算两个向量的点积"""
     if len(vec_a) != len(vec_b):
         raise ValueError("两个向量必须维度一致")

     dot_sum = 0
     for a, b in zip(vec_a, vec_b):
         dot_sum += (a * b)

     return dot_sum


def get_norm(vec):
    """计算单个向量的模长"""
    square_sum = 0
    for i in vec:
        square_sum += i**2 #求单个元素的平方然后汇总

    return math.sqrt(square_sum) # 开平方根


def cosine_similarity(vec_a, vec_b):
    """计算余弦相似度
        余弦相似度 = AB向量的点积 / (A向量的模 * B向量的模)
        cos_sim = (vec_a · vec_b) / (||vec_a|| * ||vec_b||)
    """
    result = get_doc(vec_a, vec_b) / (get_norm(vec_a) * get_norm(vec_b))
    return result

if __name__ == '__main__':
    # np就是python里面的NumPy ，全称是 N 维数组对象
    vec_a = np.array([0.5,0.5])
    vec_b = np.array([0.7,0.7])
    vec_c = np.array([0.7,0.5])

    # print("ab:",cosine_similarity(vec_a, vec_b))
    # print("ac:",cosine_similarity(vec_a, vec_c))
    # print("bc",cosine_similarity(vec_b, vec_c))

    print(f"ab = {cosine_similarity(vec_a, vec_b)}")
    print(f"ac = {cosine_similarity(vec_a, vec_c)}")
    print(f"bc = {cosine_similarity(vec_b, vec_c)}")