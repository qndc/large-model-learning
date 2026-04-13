
# md5
md5_path = "./md5.txt"

# Chroma
collection_name = "shop-rag"
persist_directory = "./chroma_db"

# Txt spliter
chunk_size = 1000
chunk_overlap = 10
separators = ["\n\n", "\n", ".", "!", "?", "。", "！", "？", " ", ""]
max_split_char_number = 1000 # 文本分割阈值

# 相似度检索返回的匹配文档数
similarity_threshold = 2

# 模型配置
embedding_model_name = "text-embedding-v4"
chat_model_name = "qwen3-max"

# 历史消息保存路径
chat_history_storage_path = "./chat_history"

# session配置
session_config = {"configurable": {"session_id": "user_001"}}