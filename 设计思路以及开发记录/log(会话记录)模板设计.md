# 会话记录模板设计（最后修改于26.7.11）
会话记录用于记录该会话的各种事件，包括用户的输入和模型的输出，以及记录报错信息等。下面给出会话记录的几种类型以及对应的格式
## 会话记录类型及其格式
首先，一条标准的记录应具有如下结构：[记录类型]、[时间]、[记录内容]；记录类型包括：系统操作、用户输入、模型思考内容、模型调用操作、模型调用操作结果、模型输出
- 系统操作
示例：{"type":"System",time:"20xx.xx.xxTaa:bb:cc",content:"something system done"}
- 用户输入
示例：{"type":"Input",time:"20xx.xx.xxTaa:bb:cc",content:"something user input"}
- 模型思考内容
示例：{"type":"Think",time:"20xx.xx.xxTaa:bb:cc",content:"something model think"}
- 基于模型输出的系统调用代码操作
示例：{"type":"Invoke",time:"20xx.xx.xxTaa:bb:cc",content:"something model invoke"}
- 系统调用操作结果
示例：{"type":"Result",time:"20xx.xx.xxTaa:bb:cc",content:"result model get"}
- 模型输出
示例：{"type":"Output",time:"20xx.xx.xxTaa:bb:cc",content:"something model output"}

最终结构如下：{index:record}

## 对于用户可见的会话记录
仅展示给用户【用户输入】、【模型思考内容】、【模型输出】、【基于模型输出的系统调用代码操作】、【系统调用操作结果】