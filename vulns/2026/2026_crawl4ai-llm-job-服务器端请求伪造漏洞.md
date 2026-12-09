---
title: crawl4ai /llm/job 服务器端请求伪造漏洞
cve: ''
severity: 高危
type: 服务器端请求伪造,信息泄露
vendor: unclecode
product: crawl4ai
published: '2026-07-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ySGOJIO7WIeoO0qeqpueiv_vAvbpxJAJiO6qoBFEDnTYl0PM2_pPOzT4O9FchhEKMKI3KrKyd1EvB3yyjO8EDuMyLty28LGZBLoR
references:
- https://gobysec.net/updates#
---

# crawl4ai /llm/job 服务器端请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ySGOJIO7WIeoO0qeqpueiv_vAvbpxJAJiO6qoBFEDnTYl0PM2_pPOzT4O9FchhEKMKI3KrKyd1EvB3yyjO8EDuMyLty28LGZBLoR) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：服务器端请求伪造,信息泄露
- **影响产品**：crawl4ai
- **收录日期**：2026-07-03
- **PoC 状态**：Not yet public

## 描述

crawl4ai 是一个用于网页内容抓取与处理的Python库，提供智能网页内容提取、AI驱动的内容分析等功能，广泛应用于自动化数据采集、内容监控和AI增强的爬虫场景。该产品内置的Docker API服务器存在服务器端请求伪造漏洞，/llm/job 接口未对用户提供的 base_url 参数进行充分验证，攻击者可构造恶意URL使服务器将LLM提供商API密钥发送至攻击者控制的服务器。成功利用可导致攻击者窃取所有LLM提供商密钥及服务器敏感环境变量。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
