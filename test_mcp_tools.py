#!/usr/bin/env python3
"""
独立的MCP工具调用测试文件
用于测试与MCP服务的连接和工具调用功能
"""

import asyncio
import traceback
import uuid

# MCP相关导入
try:
    import mcp
    from mcp import ClientSession, InitializedNotification
    from mcp.client.streamable_http import streamablehttp_client
    from mcp.types import Implementation
    MCP_AVAILABLE = True
    print("✅ MCP库已成功导入")
except ImportError as e:
    print(f"❌ MCP库导入失败: {e}")
    MCP_AVAILABLE = False


async def test_mcp_connection():
    """测试MCP服务连接"""
    if not MCP_AVAILABLE:
        print("跳过MCP连接测试，因为MCP库不可用")
        return False
        
    print("\n=== 测试MCP服务连接 ===")
    print("测试MCP服务连接...")
    try:
        # MCP服务URL
        url = "http://localhost:9081/mcp"
        
        # 创建必要的头部信息
        headers = {
            "Accept": "text/event-stream, application/json",
            "mcp-session-id": str(uuid.uuid4())
        }
        
        print(f"连接URL: {url}")
        print(f"会话ID: {headers['mcp-session-id']}")
        
        # 使用MCP库的streamablehttp_client创建连接
        async with streamablehttp_client(
            url=url,
            headers=headers,
            timeout=30,
            sse_read_timeout=300
        ) as (read_stream, write_stream, get_session_id):
            
            # 创建客户端会话
            async with ClientSession(
                read_stream,
                write_stream,
                client_info=Implementation(
                    name="test-client",
                    version="1.0.0"
                )
            ) as session:
                
                print("✅ HTTP连接建立成功")
                
                # 测试初始化
                initialize_result = await session.initialize()
                print("✅ 初始化成功")
                print(f"服务器信息: {initialize_result.serverInfo.name} {initialize_result.serverInfo.version}")
                print(f"协议版本: {initialize_result.protocolVersion}")
                
                # 发送initialized通知
                try:
                    initialized_notification = InitializedNotification()
                    await session.send_notification(initialized_notification)
                    print("✅ Initialized通知发送成功")
                except Exception as e:
                    print(f"⚠️ Initialized通知发送失败: {e}")
                
                return True
                
    except Exception as e:
        print(f"❌ MCP连接测试失败: {e}")
        print(f"详细错误信息: {traceback.format_exc()}")
        return False


async def list_mcp_tools():
    """列出MCP工具"""
    if not MCP_AVAILABLE:
        print("跳过MCP工具列表获取，因为MCP库不可用")
        return []
        
    print("\n=== 获取MCP工具列表 ===")
    
    try:
        # MCP服务URL
        url = "http://localhost:9081/mcp"
        
        # 创建必要的头部信息
        headers = {
            "Accept": "text/event-stream, application/json",
            "mcp-session-id": str(uuid.uuid4())
        }
        
        print(f"连接URL: {url}")
        print(f"会话ID: {headers['mcp-session-id']}")
        
        # 使用MCP库的streamablehttp_client创建连接
        async with streamablehttp_client(
            url=url,
            headers=headers,
            timeout=30,
            sse_read_timeout=300
        ) as (read_stream, write_stream, get_session_id):
            
            # 创建客户端会话
            async with ClientSession(
                read_stream,
                write_stream,
                client_info=Implementation(
                    name="test-client",
                    version="1.0.0"
                )
            ) as session:
                
                print("✅ HTTP连接建立成功")
                
                # 初始化
                initialize_result = await session.initialize()
                print("✅ 初始化成功")
                print(f"服务器信息: {initialize_result.serverInfo.name} {initialize_result.serverInfo.version}")
                print(f"协议版本: {initialize_result.protocolVersion}")
                
                # 发送initialized通知
                try:
                    initialized_notification = InitializedNotification()
                    await session.send_notification(initialized_notification)
                    print("✅ Initialized通知发送成功")
                except Exception as e:
                    print(f"⚠️ Initialized通知发送失败: {e}")
                
                # 获取工具列表
                tools_result = await session.list_tools()
                tools = tools_result.tools
                print(f"✅ 成功获取工具列表，共 {len(tools)} 个工具")
                
                # 显示工具信息
                for i, tool in enumerate(tools, 1):
                    print(f"{i}. {tool.name}")
                    if tool.description:
                        print(f"   描述: {tool.description}")
                    print()
                
                return tools
                
    except Exception as e:
        print(f"❌ 获取工具列表失败: {e}")
        print(f"详细错误信息: {traceback.format_exc()}")
        return []


async def call_mcp_tool(tool_name, arguments=None):
    """调用指定的MCP工具"""
    print(f"\n=== 调用MCP工具: {tool_name} ===")
    
    if arguments is None:
        arguments = {}
    
    try:
        # MCP服务URL
        url = "http://localhost:9081/mcp"
        
        # 创建必要的头部信息
        headers = {
            "Accept": "text/event-stream, application/json",
            "mcp-session-id": str(uuid.uuid4())
        }
        
        print(f"连接URL: {url}")
        print(f"会话ID: {headers['mcp-session-id']}")
        
        # 使用MCP库的streamablehttp_client创建连接
        async with streamablehttp_client(
            url=url,
            headers=headers,
            timeout=30,
            sse_read_timeout=300
        ) as (read_stream, write_stream, get_session_id):
            
            # 创建客户端会话
            async with ClientSession(
                read_stream,
                write_stream,
                client_info=Implementation(
                    name="test-client",
                    version="1.0.0"
                )
            ) as session:
                
                print("✅ HTTP连接建立成功")
                
                # 初始化
                initialize_result = await session.initialize()
                print("✅ 初始化成功")
                print(f"服务器信息: {initialize_result.serverInfo.name} {initialize_result.serverInfo.version}")
                print(f"协议版本: {initialize_result.protocolVersion}")
                
                # 发送initialized通知
                try:
                    initialized_notification = InitializedNotification()
                    await session.send_notification(initialized_notification)
                    print("✅ Initialized通知发送成功")
                except Exception as e:
                    print(f"⚠️ Initialized通知发送失败: {e}")
                
                # 调用工具
                tool_result = await session.call_tool(tool_name, arguments)
                print("✅ 工具调用成功")
                print(f"工具调用结果: {tool_result}")
                
                return tool_result
                
    except Exception as e:
        print(f"❌ 工具调用失败: {e}")
        print(f"详细错误信息: {traceback.format_exc()}")
        return None


async def main():
    """主函数"""
    print("开始测试MCP工具调用功能...")
    
    try:
        # 测试MCP服务连接
        connection_success = await test_mcp_connection()
        
        if connection_success:
            # 列出可用的工具
            tools = await list_mcp_tools()
            
            # 如果成功获取工具列表，尝试调用一个简单的工具
            if tools:
                # 选择第一个工具进行测试调用
                first_tool = tools[0]
                print(f"\n=== 测试调用工具: {first_tool.name} ===")
                
                # 根据工具名称准备参数
                test_arguments = {}
                if first_tool.inputSchema and 'properties' in first_tool.inputSchema:
                    # 如果有输入模式，尝试构建一些基本参数
                    for prop_name, prop_details in first_tool.inputSchema['properties'].items():
                        if prop_name == 'customerId':
                            test_arguments[prop_name] = '12345'
                        elif prop_name == 'productId':
                            test_arguments[prop_name] = 'PROD001'
                        elif prop_details.get('type') == 'string':
                            test_arguments[prop_name] = 'test_value'
                        elif prop_details.get('type') == 'number':
                            test_arguments[prop_name] = 123
                        elif prop_details.get('type') == 'boolean':
                            test_arguments[prop_name] = True
                
                # 调用工具
                tool_result = await call_mcp_tool(first_tool.name, test_arguments)
                
                if tool_result:
                    print("\n✅ MCP功能测试完成")
                else:
                    print("\n⚠️  MCP工具调用失败")
            else:
                print("\n⚠️  MCP连接成功但工具列表获取失败")
        else:
            print("\n❌ MCP服务连接失败，跳过工具调用测试")
            print("请确保：")
            print("1. MCP服务正在运行在 http://localhost:9081")
            print("2. MCP服务配置正确")
        
    except Exception as e:
        print(f"\n❌ MCP测试失败: {str(e)}")
        traceback.print_exc()


if __name__ == "__main__":
    asyncio.run(main())