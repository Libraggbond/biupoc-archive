---
title: Discuz admin_db.php SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: Discuz
published: '2024-11-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4lwS9prqx4d9tgyJkwtEpT9t_Aph44cKZkqfEYduuT9F9zvJ4banwj7e0orB9sXHRQ6aao5xu2p35B-P
references:
- https://www.secevery.com/toBugInfo?id=1861317688641241089
- https://github.com/hktalent/MyDocs/blob/main/DiscuzX%203.4%20admincp_setting.php%20%E5%90%8E%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/0nth3way/p/12025287.html
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Discuz/Discuz%21%20X%203.4%20admincp_misc.php%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/
- https://blog.csdn.net/qq_59350385/article/details/124688910
- https://forum.90sec.com/t/topic/632
- https://www.fooying.com/dz7-2-fqp-sql-exp/
---

# Discuz admin_db.php SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4lwS9prqx4d9tgyJkwtEpT9t_Aph44cKZkqfEYduuT9F9zvJ4banwj7e0orB9sXHRQ6aao5xu2p35B-P) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Discuz
- **收录日期**：2024-11-26
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1861317688641241089
- https://github.com/hktalent/MyDocs/blob/main/DiscuzX%203.4%20admincp_setting.php%20%E5%90%8E%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/0nth3way/p/12025287.html
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Discuz/Discuz%21%20X%203.4%20admincp_misc.php%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/
- https://blog.csdn.net/qq_59350385/article/details/124688910
- https://forum.90sec.com/t/topic/632
- https://www.fooying.com/dz7-2-fqp-sql-exp/
