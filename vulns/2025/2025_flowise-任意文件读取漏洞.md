---
title: Flowise 任意文件读取漏洞
cve: ''
severity: 高危
type: 任意文件读取
vendor: flowiseai
product: Flowise
published: '2025-09-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/h9AOBF6N-oJMwD3YJQ_f39l5WmKoONJR7ELhMlYxSOjJDt7OzoTYi7sHJ0F0nED9gUsxq-C__k9afX0
references:
- https://github.com/FlowiseAI/Flowise/security/advisories/GHSA-99pg-hqvx-r4gf
- https://github.com/FlowiseAI/Flowise/security/advisories/GHSA-j44m-5v8f-gc9c
- https://cloud.tencent.com/developer/article/2579672
- https://adg.csdn.net/69524b835b9f5f31781b68fd.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-61913
- https://zhuanlan.zhihu.com/p/1888633779427443826
- https://blog.csdn.net/m0_54342116/article/details/152740281
- https://synscan.net/vuln/flowise-has-an-arbitrary-file-read
---

# Flowise 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/h9AOBF6N-oJMwD3YJQ_f39l5WmKoONJR7ELhMlYxSOjJDt7OzoTYi7sHJ0F0nED9gUsxq-C__k9afX0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：Flowise
- **收录日期**：2025-09-17
- **PoC 状态**：Not yet public

## 描述

攻击者可构造恶意 chatId 参数（如 ../../）绕过路径校验机制，读取服务器本地任意文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/FlowiseAI/Flowise/security/advisories/GHSA-99pg-hqvx-r4gf
- https://github.com/FlowiseAI/Flowise/security/advisories/GHSA-j44m-5v8f-gc9c
- https://cloud.tencent.com/developer/article/2579672
- https://adg.csdn.net/69524b835b9f5f31781b68fd.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-61913
- https://zhuanlan.zhihu.com/p/1888633779427443826
- https://blog.csdn.net/m0_54342116/article/details/152740281
- https://synscan.net/vuln/flowise-has-an-arbitrary-file-read
