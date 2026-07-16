# metadata_sessions.json的数据结构
作为保存各个会话关键数据的结构，应具有如下键值对关系：
{name_of_session:
{time_of_session:when the last time user open this session,
outline:the first request user send,
index_context:index that indicate the nearest context up to which the latest's make up the maximum window whose tokens below the limit
index_record:index that indicate the record in the context below}}