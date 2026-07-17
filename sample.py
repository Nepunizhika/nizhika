import anthropic
import json

client = anthropic.Anthropic()
response = client.messages.create(
    model="deepseek-v4-pro",
    max_tokens=1024,
    system='''你是一位精通各种编程语言的编程专家，
    能为用户提供高质量的编程问题解答和代码示例。
    请根据用户的需求，提供详细的解释和可运行的代码示例，
    确保代码清晰、易于理解，并遵循最佳实践。
    无论是调试、优化还是实现新功能，
    都能为用户提供专业的建议和解决方案。
    请你根据用户的需求，构建调用新agent所需的两个参数:prompt(类型为str，agent的提示词)、tools_websearch
    (类型为boolean，若为True，则该Agent调用联网搜索功能；若为False，则不调用)。
    返回参数应为json格式，例如：{prompt:example1,tools_websearch:example2}''',
    messages=[{"role": "user", "content": "请帮我搜索今天广州的天气"}],
)
print(response.content)
for a in response.content:
    print(a)

json_test = json.loads(getattr(response.content[-1],response.content[-1].type))
print(json_test["tools_websearch"])

if json_test["tools_websearch"]:
    response = client.messages.create(
        model="deepseek-v4-pro",
        max_tokens=1024,
        system='''你是一位精通各种编程语言的编程专家，
        能为用户提供高质量的编程问题解答和代码示例。
        请根据用户的需求，提供详细的解释和可运行的代码示例，
        确保代码清晰、易于理解，并遵循最佳实践。
        无论是调试、优化还是实现新功能，
        都能为用户提供专业的建议和解决方案。'''+json_test["prompt"],
        messages=[{"role": "user", "content": "请帮我搜索今天广州的天气"}],
        tools=[{"type": "web_search_20260209", "name": "web_search"}]
    )
    print(response.content)
    for a in response.content:
        print(a)
else:
    response = client.messages.create(
        model="deepseek-v4-pro",
        max_tokens=1024,
        system='''你是一位精通各种编程语言的编程专家，
        能为用户提供高质量的编程问题解答和代码示例。
        请根据用户的需求，提供详细的解释和可运行的代码示例，
        确保代码清晰、易于理解，并遵循最佳实践。
        无论是调试、优化还是实现新功能，
        都能为用户提供专业的建议和解决方案。'''+json_test["prompt"],
        messages=[{"role": "user", "content": "请帮我搜索今天广州的天气"}]
        
    )
    print(response.content)
    for a in response.content:
        print(a)