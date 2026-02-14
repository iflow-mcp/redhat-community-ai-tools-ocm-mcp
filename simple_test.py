#!/usr/bin/env python3
"""简单的MCP服务器测试"""
import subprocess
import json
import os

# 设置测试环境变量
env = os.environ.copy()
env['OCM_OFFLINE_TOKEN'] = 'test_token_for_local_testing'

# 启动MCP服务器
proc = subprocess.Popen(
    ['/app/auto-mcp-upload/.venv/bin/python', '-m', 'ocm_mcp_server'],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    env=env,
    text=True
)

try:
    # 发送initialize请求
    init_request = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "initialize",
        "params": {
            "protocolVersion": "2024-11-05",
            "capabilities": {},
            "clientInfo": {
                "name": "test-client",
                "version": "1.0.0"
            }
        }
    }
    
    proc.stdin.write(json.dumps(init_request) + "\n")
    proc.stdin.flush()
    
    # 读取响应
    response = proc.stdout.readline()
    print(f"Initialize response: {response}")
    
    # 发送initialized通知
    initialized = {
        "jsonrpc": "2.0",
        "method": "notifications/initialized"
    }
    proc.stdin.write(json.dumps(initialized) + "\n")
    proc.stdin.flush()
    
    # 发送tools/list请求
    tools_request = {
        "jsonrpc": "2.0",
        "id": 2,
        "method": "tools/list"
    }
    
    proc.stdin.write(json.dumps(tools_request) + "\n")
    proc.stdin.flush()
    
    # 读取工具列表响应
    response = proc.stdout.readline()
    print(f"Tools list response: {response}")
    
    # 解析响应
    data = json.loads(response)
    if 'result' in data and 'tools' in data['result']:
        tools = data['result']['tools']
        print(f"\n✅ MCP服务器正常工作！发现 {len(tools)} 个工具:")
        for tool in tools:
            print(f"  - {tool['name']}: {tool.get('description', 'N/A')}")
    else:
        print("❌ 无法获取工具列表")
        
finally:
    proc.terminate()
    proc.wait()
