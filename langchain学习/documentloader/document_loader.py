from PIL.ImImagePlugin import split
from langchain_community.document_loaders import CSVLoader, TextLoader
from langchain_core.documents import Document

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from multipart import file_path

#
# document = Document(
#     page_content="Hello, world!",
#     metadata={"source": "https://example.com"}
# )

# loader = CSVLoader(
#     file_path ="./data/stu.csv",
#     encoding="utf-8",
#
#     csv_args={
#         "delimiter":",", # 指定分隔符
#         "quotechar":'"', # 指定字符串的引用包裹
#         "fieldnames":["name","age","gender"],  # 字段列表（无表头时使用，有表头勿用会读取首行作为数据）
#     },
# )
#
# documents = loader.load() # 加载出来的是list[document]
#
# for doc in documents:
#     print(doc)


loader = TextLoader(
    file_path='../data/document_loader.txt',
    encoding='utf-8',
)

docs = loader.load()

# 上面读取的内容如果很大，就需要拆分
spliter = RecursiveCharacterTextSplitter(
    chunk_size=500, # 分段的最大字符串
    chunk_overlap=50, # 分段直接允许重叠的字符数，用来保持语义一致性
    # 文本分段依据
    separators=["\n\n","\n",".","!","?","。","！","？"," ",""],
    length_function=len # 字符统计依据（函数）
)

split_docs = spliter.split_documents(docs)

for doc in split_docs:
    print(doc)
    print("-" * 50)
