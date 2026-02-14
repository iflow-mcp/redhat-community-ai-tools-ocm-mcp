#!/usr/bin/env python3
import asyncio
import sys
import os

# 添加项目路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ocm_mcp_server import mcp

async def test_tools():
    """测试列出所有工具"""
    print("Available tools:")
    # FastMCP的tools列表
    if hasattr(mcp, '_tools'):
        for name, tool in mcp._tools.items():
            print(f"  - {name}: {tool.description}")
    elif hasattr(mcp, 'mcp_tools'):
        for tool in mcp.mcp_tools:
            print(f"  - {tool.name}: {tool.description}")
    else:
        print("  (无法访问工具列表)")
        # 尝试通过其他方式获取
        print(f"  mcp attributes: {[attr for attr in dir(mcp) if not attr.startswith('_')]}")

if __name__ == "__main__":
    asyncio.run(test_tools())