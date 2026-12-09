---
title: 'vscode-mcp-json: Visual Studio Code MCP Configuration ("mcp.json") Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Visual Studio Code
published: '2026-01-16'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/vscode-mcp-json.yaml
biupoc_url: https://poc.biu.life/ti/NmiN6WCrrPLmgn3XQzFH_IJjstjN6-Zz3dAG2x0_XsNOyFAw-yIyjbA3Vd5XbZ5Qmcmwae9A9ppK3qEItSSL68sowF9ly5ZCEkbc2W_0iTtaNXFIRt6Vpe1dIsYJ
references:
- https://pentest-tools.com/vulnerabilities-exploits/visual-studio-code-mcp-configuration-mcpjson-exposure_28608
- https://code.visualstudio.com/docs/copilot/reference/mcp-configuration
- https://code.visualstudio.com/api/extension-guides/ai/mcp
- https://code.visualstudio.com/docs/copilot/chat/mcp-servers
- https://m-ruminer.medium.com/building-an-example-mcp-server-in-vs-code-879e00c1952d
- https://www.kenmuse.com/blog/adding-mcp-server-to-vs-code-extension/
- https://snyk.io/articles/how-to-add-a-new-mcp-server-to-vs-code/
- https://modelcontextprotocol.io/
- https://github.blog/security/vulnerability-research/safeguarding-vs-code-against-prompt-injections/
- https://www.zerodayinitiative.com/advisories/ZDI-26-253/
---

# vscode-mcp-json: Visual Studio Code MCP Configuration ("mcp.json") Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NmiN6WCrrPLmgn3XQzFH_IJjstjN6-Zz3dAG2x0_XsNOyFAw-yIyjbA3Vd5XbZ5Qmcmwae9A9ppK3qEItSSL68sowF9ly5ZCEkbc2W_0iTtaNXFIRt6Vpe1dIsYJ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Visual Studio Code
- **收录日期**：2026-01-16
- **PoC 状态**：Public

## 描述

Detected exposed VS Code MCP (Model Context Protocol) configuration files (mcp.json) which may contain sensitive information including API keys, server endpoints, authentication tokens, and tool configurations for AI assistants and language models.

## PoC

```yaml
id: vscode-mcp-json

info:
  name: Visual Studio Code MCP Configuration ("mcp.json") Exposure
  author: DhiyaneshDk
  severity: low
  description: |
    Detected exposed VS Code MCP (Model Context Protocol) configuration files (mcp.json) which may contain sensitive information including API keys, server endpoints, authentication tokens, and tool configurations for AI assistants and language models.
  reference:
    - https://code.visualstudio.com/docs/copilot/chat/mcp-servers
    - https://code.visualstudio.com/docs/copilot/reference/mcp-configuration
    - https://modelcontextprotocol.io/
  metadata:
    verified: true
    max-request: 3
    shodan-query: html:"mcp.json"
  tags: exposure,vscode,config,mcp,ai,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.vscode/mcp.json"
      - "{{BaseURL}}/mcp.json"
      - "{{BaseURL}}/.mcp.json"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: regex
        part: body
        regex:
          - '"(?:mcpServers|servers)"\s*:\s*\{'

      - type: regex
        part: body
        regex:
          - '"(?:command|args)"\s*:'
          - '"type"\s*:\s*"(?:stdio|http|sse)"'
        condition: or

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100fd72fe13c550d40c88dcbfd94c7985e24ac3aa9cc6f790d0d397bbdfad38c85802210091c38a2dc70460a7b29101543ed7765805f34b330fddf70d977b93daed607dac:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_vscode-mcp-json-visual-studio-code-mcp-configuration-mcp-json-exposure.yaml`](../../pocs/2026/2026_vscode-mcp-json-visual-studio-code-mcp-configuration-mcp-json-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/vscode-mcp-json.yaml
- https://pentest-tools.com/vulnerabilities-exploits/visual-studio-code-mcp-configuration-mcpjson-exposure_28608
- https://code.visualstudio.com/docs/copilot/reference/mcp-configuration
- https://code.visualstudio.com/api/extension-guides/ai/mcp
- https://code.visualstudio.com/docs/copilot/chat/mcp-servers
- https://m-ruminer.medium.com/building-an-example-mcp-server-in-vs-code-879e00c1952d
- https://www.kenmuse.com/blog/adding-mcp-server-to-vs-code-extension/
- https://snyk.io/articles/how-to-add-a-new-mcp-server-to-vs-code/
- https://modelcontextprotocol.io/
- https://github.blog/security/vulnerability-research/safeguarding-vs-code-against-prompt-injections/
- https://www.zerodayinitiative.com/advisories/ZDI-26-253/
