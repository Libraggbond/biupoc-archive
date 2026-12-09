---
title: 灵当CRM crm_user_id SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 灵当
product: 灵当CRM
published: '2024-09-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0N1mo5aPfe-zjfsnlLheqOU0y5MJ7T-H0LGcBEsRso8t7bY8c1QcZUzoFSzq-tx5kby-5l_Mmb348vM8D0Wgcw
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-21549
- https://github.com/adysec/POC/blob/main/wpoc/%E7%81%B5%E5%BD%93CRM/%E7%81%B5%E5%BD%93CRM%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3getOrderList%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://wiki.shikangsi.com/post/share/4d05b8c3-5464-48f3-bb14-a852b6e70abc
- https://cn-sec.com/archives/3184395.html
- https://blog.csdn.net/user_hs/article/details/144821584
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%81%B5%E5%BD%93CRM/%E7%81%B5%E5%BD%93CRM%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3getMyAmbassador%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3192400.html
- https://www.51mis.com/securitycenter/
- https://blog.csdn.net/m0_66808441/article/details/146780534
- https://www.secevery.com/toBugInfo?id=1862102870885449729
---

# 灵当CRM crm_user_id SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0N1mo5aPfe-zjfsnlLheqOU0y5MJ7T-H0LGcBEsRso8t7bY8c1QcZUzoFSzq-tx5kby-5l_Mmb348vM8D0Wgcw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：灵当CRM
- **收录日期**：2024-09-04
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2025-21549
- https://github.com/adysec/POC/blob/main/wpoc/%E7%81%B5%E5%BD%93CRM/%E7%81%B5%E5%BD%93CRM%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3getOrderList%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://wiki.shikangsi.com/post/share/4d05b8c3-5464-48f3-bb14-a852b6e70abc
- https://cn-sec.com/archives/3184395.html
- https://blog.csdn.net/user_hs/article/details/144821584
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%81%B5%E5%BD%93CRM/%E7%81%B5%E5%BD%93CRM%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3getMyAmbassador%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3192400.html
- https://www.51mis.com/securitycenter/
- https://blog.csdn.net/m0_66808441/article/details/146780534
- https://www.secevery.com/toBugInfo?id=1862102870885449729
