---
title: 昂捷商业连锁管理信息系统 cwsapprove.asmx SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 昂捷商业连锁管理信息系统
published: '2025-03-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/J3XVeyC5A7zecic9_esI_MRiKgipXF35vIYJPXeGGrAow8BztUxKPwsOQFBh-uVQuWXqKsHrLnWWj0d1rOBIzwZLDKaqGZnbnN8Ia58o-e5QG5trIorENUcJsUCMdAM
references:
- https://www.secevery.com/toBugInfo?id=1897122486493691905
- https://mrxn.net/jswz/enjoyrmis-ws-approve-cwsapprove-sqli.html
- https://ddpoc.com/DVB-2025-8896.html
- https://cn-sec.com/archives/4063740.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E6%98%82%E6%8D%B7ERP/%E6%98%82%E6%8D%B7ERP%20WebService%E6%8E%A5%E5%8F%A3%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(QVD-2023-45071).md
---

# 昂捷商业连锁管理信息系统 cwsapprove.asmx SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/J3XVeyC5A7zecic9_esI_MRiKgipXF35vIYJPXeGGrAow8BztUxKPwsOQFBh-uVQuWXqKsHrLnWWj0d1rOBIzwZLDKaqGZnbnN8Ia58o-e5QG5trIorENUcJsUCMdAM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：昂捷商业连锁管理信息系统
- **收录日期**：2025-03-05
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1897122486493691905
- https://mrxn.net/jswz/enjoyrmis-ws-approve-cwsapprove-sqli.html
- https://ddpoc.com/DVB-2025-8896.html
- https://cn-sec.com/archives/4063740.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E6%98%82%E6%8D%B7ERP/%E6%98%82%E6%8D%B7ERP%20WebService%E6%8E%A5%E5%8F%A3%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(QVD-2023-45071).md
