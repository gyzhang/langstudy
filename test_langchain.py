#!/usr/bin/env python3
"""
验证LangChain与Ollama集成的测试文件
"""

import asyncio
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage


async def test_langchain_ollama():
    """测试LangChain与Ollama的基本集成"""
    print("=== 测试LangChain与Ollama集成 ===")
    
    # 初始化Ollama模型 (请确保你已经运行了ollama并且有qwen3:8b模型)
    model = ChatOllama(model="qwen3:8b", temperature=0.7, base_url="http://localhost:11434")
    
    # 创建一个简单的对话
    messages = [
        SystemMessage(content="你是一个有用的AI助手。"),
        HumanMessage(content="你好，介绍一下你自己。")
    ]
    
    # 调用模型
    response = await model.ainvoke(messages)
    print(f"模型响应: {response.content}")
    return response.content


async def main():
    """主函数"""
    print("开始验证LangChain与Ollama集成...")
    
    try:
        # 测试LangChain
        await test_langchain_ollama()
        
        print("\n✅ LangChain测试通过！LangChain已成功与Ollama集成。")
        
    except Exception as e:
        print(f"\n❌ 测试失败: {str(e)}")
        print("请确保：")
        print("1. Ollama服务正在运行")
        print("2. qwen3:8b模型已下载 (可以使用 'ollama pull qwen3:8b' 命令下载)")


if __name__ == "__main__":
    asyncio.run(main())