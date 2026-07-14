# metadata_commands.json的数据结构
作为保存各个会话关键数据的结构，应具有如下键值对关系：
{name_of_command:
{description:something the command will do,
arguments:arguments that command need}}

对于arguments，若command无需参数，则为None；若command存在参数，则为json对象{"argument_1":x,...}