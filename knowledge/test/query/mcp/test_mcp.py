
from agents.mcp import MCPServerSse,MCPServerStreamableHttp,MCPServerStreamableHttpParams
import dotenv
dotenv.load_dotenv()
async def test_mcp():
    sse_mcp_client = MCPServerStreamableHttp(
            name="阿里云百炼_联网搜索",
            params=MCPServerStreamableHttpParams(
                    url="https://dashscope.aliyuncs.com/api/v1/mcps/WebSearch/mcp",
                    headers={
                        'Authorization': "sk-293886de80034661bf0599240e586580"
                    },
                ),
            )
    try:
        # 2. 建立mcp连接
        await sse_mcp_client.connect()

        # 3. 执行工具
        execute_tool_result = await sse_mcp_client.call_tool(tool_name="bailian_web_search",arguments={"query": '今日金价？', "count": 3})

        print(execute_tool_result)
    except Exception as e:
       print(f"{e}")




import asyncio
if __name__ == '__main__':
    asyncio.run(test_mcp())



