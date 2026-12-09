---
title: 华天动力OA /OAapp/bfapp/buffalo/renameService SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 华天动力
product: 华天动力OA
published: '2025-11-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PzbcAtgwzKpSm8N9rP-vSnSbmbSaDHx7q0KoJ5fDartJBnYclgsZwjSpqu9UVojVydF1MBnfguToq6ZAWAG0z8bkGhydFiHKdqdhmpsDmSkydTlk5biZar8
references:
- https://stack.chaitin.com/vuldb/detail/367edaa1-af7e-4e3d-92bf-c3509b2fc1d8
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E5%8D%8E%E5%A4%A9%E5%8A%A8%E5%8A%9BOA-8000%E7%89%88-workFlowService-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://yaklang.com/Yaklab/wiki/DetectionPlug-in/HTDLOA/
- https://cn-sec.com/archives/3601585.html
- https://cloud.tencent.com/developer/article/2324286
- https://www.anquan114.com/archives/953
- https://github.com/zan8in/pocwiki/blob/main/%E5%8D%8E%E5%A4%A9%E5%8A%A8%E5%8A%9BOA%E6%BC%8F%E6%B4%9E.md
- https://download.xray.cool/vul/453vul.pdf
- https://cn-sec.com/archives/3965114.html
- https://github.com/ibaiw/2023Hvv/blob/main/%E5%8D%8E%E5%A4%A9%E5%8A%A8%E5%8A%9Boa%20SQL%E6%B3%A8%E5%85%A5.md
- http://zhousa.com/archives/76602.html
---

# 华天动力OA /OAapp/bfapp/buffalo/renameService SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PzbcAtgwzKpSm8N9rP-vSnSbmbSaDHx7q0KoJ5fDartJBnYclgsZwjSpqu9UVojVydF1MBnfguToq6ZAWAG0z8bkGhydFiHKdqdhmpsDmSkydTlk5biZar8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：华天动力OA
- **收录日期**：2025-11-28
- **PoC 状态**：Not yet public

## 描述

华天动力OA系统是一个以技术领先著称的协同软件产品，具有极为突出的实用性、易用性和高性价比，实施简便，使用灵便。该系统renameService接口中的传参可以导致HQL语句闭合造成SQL注入，恶意攻击者可以通过该漏洞获取数据库敏感信息或获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/367edaa1-af7e-4e3d-92bf-c3509b2fc1d8
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E5%8D%8E%E5%A4%A9%E5%8A%A8%E5%8A%9BOA-8000%E7%89%88-workFlowService-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://yaklang.com/Yaklab/wiki/DetectionPlug-in/HTDLOA/
- https://cn-sec.com/archives/3601585.html
- https://cloud.tencent.com/developer/article/2324286
- https://www.anquan114.com/archives/953
- https://github.com/zan8in/pocwiki/blob/main/%E5%8D%8E%E5%A4%A9%E5%8A%A8%E5%8A%9BOA%E6%BC%8F%E6%B4%9E.md
- https://download.xray.cool/vul/453vul.pdf
- https://cn-sec.com/archives/3965114.html
- https://github.com/ibaiw/2023Hvv/blob/main/%E5%8D%8E%E5%A4%A9%E5%8A%A8%E5%8A%9Boa%20SQL%E6%B3%A8%E5%85%A5.md
- http://zhousa.com/archives/76602.html
