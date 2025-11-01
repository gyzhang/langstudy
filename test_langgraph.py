#!/usr/bin/env python3
"""
验证LangGraph与Ollama集成的测试文件
"""

import asyncio
from langchain_ollama import ChatOllama
from langgraph.graph import StateGraph, MessagesState, END
from typing import TypedDict, Annotated
import operator


def test_langgraph_with_ollama():
    """测试LangGraph与Ollama的集成"""
    # 测试LangGraph与Ollama集成
    print("\n=== 测试LangGraph与Ollama集成 ===")
    try:
        # 定义状态
        class State(TypedDict):
            messages: Annotated[list, operator.add]
        
        # 创建图
        workflow = StateGraph(State)
        
        # 添加节点
        def chatbot(state):
            # 使用Ollama模型
            try:
                model = ChatOllama(model="qwen3:8b", base_url="http://localhost:11434")
                response = model.invoke(state["messages"])
                return {"messages": [response]}
            except Exception as e:
                # 如果模型调用失败，返回一个默认响应
                return {"messages": [("assistant", f"模型调用失败: {str(e)}")]}
        
        workflow.add_node("chatbot", chatbot)
        workflow.set_entry_point("chatbot")
        workflow.add_edge("chatbot", END)
        
        # 编译图
        app = workflow.compile()
        
        # 测试运行
        inputs = {"messages": [("user", "你好，介绍一下你自己")]}
        result = app.invoke(inputs)
        
        # 检查模型响应是否成功
        response_content = result['messages'][-1][1] if isinstance(result['messages'][-1], tuple) else result['messages'][-1].content
        if "模型调用失败" in response_content:
            print("❌ LangGraph与Ollama集成失败")
            print(f"错误信息: {response_content}")
            return False
        else:
            print("✅ LangGraph与Ollama集成成功")
            print(f"模型响应: {response_content}")
            return True
        
    except Exception as e:
        print(f"❌ LangGraph测试失败: {str(e)}")
        print("请确保：")
        print("1. Ollama服务正在运行")
        print("2. qwen3:8b模型已下载 (可以使用 'ollama pull qwen3:8b' 命令下载)")
        print("3. 网络连接稳定")
        return False


async def main():
    """主函数"""
    print("开始验证LangGraph与Ollama集成...")
    
    try:
        # 测试LangGraph
        success = test_langgraph_with_ollama()
        
        if success:
            print("\n✅ LangGraph测试通过！LangGraph已成功与Ollama集成。")
        else:
            print("\n❌ LangGraph测试失败！")
        
    except Exception as e:
        print(f"\n❌ 测试失败: {str(e)}")
        print("请确保：")
        print("1. Ollama服务正在运行")
        print("2. qwen3:8b模型已下载 (可以使用 'ollama pull qwen3:8b' 命令下载)")


if __name__ == "__main__":
    asyncio.run(main())