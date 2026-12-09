---
title: 泛微E-cology10 dubboApi 存在远程代码执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: 泛微
product: 泛微e-cology10
published: '2026-03-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nZlu-JvQfFSGUsELvVZTZO6HV9topr_LpGmz1qqU8VceMt63uxyR6GRJo-uRCr87RlQoZTqJLOi0KEPuAm9PKGdJLGWLlwxsDK66a0WBnn8QFMc
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AE%20E-Cology10%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/janepeak/p/18376077
- https://github.com/DarkZ8854/ppp2/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-cology-v10%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.vulncheck.com/advisories/weaver-e-cology-unauthenticated-rce-via-dubboapi-debug-endpoint
- https://qkl.seebug.org/vuldb/ssvid-99871
- https://blog.vega.io/posts/cve-2026-22679-weaver-ecology-exploitation/
- https://cn-sec.com/archives/3084271.html
- https://www.secevery.com/toBugInfo?id=1825717811528507394
- https://h4cker.zip/
- https://x.com/akaclandestine/status/2041084909683356057
---

# 泛微E-cology10 dubboApi 存在远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nZlu-JvQfFSGUsELvVZTZO6HV9topr_LpGmz1qqU8VceMt63uxyR6GRJo-uRCr87RlQoZTqJLOi0KEPuAm9PKGdJLGWLlwxsDK66a0WBnn8QFMc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：泛微e-cology10
- **收录日期**：2026-03-20
- **PoC 状态**：Not yet public

## 描述

泛微E-cology10 存在远程代码执行漏洞未经身份验证的远程攻击者可利用该漏洞向特定接口发送恶意请求，在目标服务器上执行任意代码，进而获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AE%20E-Cology10%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/janepeak/p/18376077
- https://github.com/DarkZ8854/ppp2/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-cology-v10%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.vulncheck.com/advisories/weaver-e-cology-unauthenticated-rce-via-dubboapi-debug-endpoint
- https://qkl.seebug.org/vuldb/ssvid-99871
- https://blog.vega.io/posts/cve-2026-22679-weaver-ecology-exploitation/
- https://cn-sec.com/archives/3084271.html
- https://www.secevery.com/toBugInfo?id=1825717811528507394
- https://h4cker.zip/
- https://x.com/akaclandestine/status/2041084909683356057
