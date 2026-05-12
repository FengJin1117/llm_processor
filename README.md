# 🛠️LLM Processor🤓 （Pacakage）

功能：
- 文本清洗：利用LLM来处理文本，传统正则表达式的“智能版”。
- 文本问答：

核心形式：**text => LLM => text**。只要满足这个形式，都可以接入到这个包中来。

目前主要支持API调用支持，目前包括：
- ✅DeepSeek
- TODO: ChatGPT

# 测试
测试命令：python -m tests.test_deepseek

外部包调用：pip install -e /data2/fwh/llm_processor

## NOTICES!
- Package化的项目，因此请保持项目干净，调用代码和处理数据请不要放在这里。