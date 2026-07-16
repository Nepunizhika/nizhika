为方便调用接口，选择将上下文内容提取出来进行保存，同时为了方便管理，选择将单个context的大小限制在1MB以内
json应具有以下结构：
{"index":
{"role":user/assistant,"content":something,"count_tokens":included this record,tokens of content in this context that summed up}
}