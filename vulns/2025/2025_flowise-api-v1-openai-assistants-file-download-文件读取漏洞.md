---
title: Flowise /api/v1/openai-assistants-file/download 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: flowiseai
product: Flowise
published: '2025-09-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7Nl1KCDPYVO5jKwNjrwiNaUdW7mPsdQ-OG9wKXSYfIZk4YUDtd8q3GfQ9jwwOIQh4UzvFaSas2oGo1qiJj5MT8arsVpNLFuiQoAwsLMnk3zqPkTLgRcLdKZQicBm
references:
- https://github.com/FlowiseAI/Flowise/security/advisories/GHSA-99pg-hqvx-r4gf
- https://www.secrss.com/articles/83128
- https://bbs.kanxue.com/thread-288530.htm
- https://www.secevery.com/toBugInfo?id=1967783575010680834
- https://www.ctfiot.com/270943.html
- https://cn-sec.com/archives/4532500.html
- https://adg.csdn.net/696f4e41437a6b403369f8fd.html
- https://www.buaq.net/go-363992.html
---

# Flowise /api/v1/openai-assistants-file/download 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7Nl1KCDPYVO5jKwNjrwiNaUdW7mPsdQ-OG9wKXSYfIZk4YUDtd8q3GfQ9jwwOIQh4UzvFaSas2oGo1qiJj5MT8arsVpNLFuiQoAwsLMnk3zqPkTLgRcLdKZQicBm) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：Flowise
- **收录日期**：2025-09-19
- **PoC 状态**：Not yet public

## 描述

Flowise 是一个用于构建自定义大型语言模型(LLM)应用的开源可视化工具。该工具的/api/v1/get-upload-file和/api/v1/openai-assistants-file/download端点存在路径穿越漏洞，攻击者可通过chatId参数读取系统任意文件，包括数据库配置文件。该漏洞利用后可导致AI应用的核心数据泄露，包括API密钥等敏感信息，建议企业立即更新至3.0.6及以上版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/FlowiseAI/Flowise/security/advisories/GHSA-99pg-hqvx-r4gf
- https://www.secrss.com/articles/83128
- https://bbs.kanxue.com/thread-288530.htm
- https://www.secevery.com/toBugInfo?id=1967783575010680834
- https://www.ctfiot.com/270943.html
- https://cn-sec.com/archives/4532500.html
- https://adg.csdn.net/696f4e41437a6b403369f8fd.html
- https://www.buaq.net/go-363992.html
