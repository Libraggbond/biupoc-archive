---
title: Netmizer流量管理系统 terminals.php SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: Netmizer
published: '2025-05-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7dcfOmDj_vL5m0FTlFRP4RndxeNLYYp2QNH3d4PN4_fLzn1MK5d849_1WCKNO34ZO0IgFGwynvehhw3a19guZZb5Pj4KGBlyC9vzo7DBCtdzmrg
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/NetMizer/NetMizer%E6%97%A5%E5%BF%97%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fterminals%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://mrxn.net/jswz/netmizer-data-echart-terminals-device-sqli.html
- https://www.tutusec.com/1833.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://wiki.shikangsi.com/post/5924/
---

# Netmizer流量管理系统 terminals.php SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7dcfOmDj_vL5m0FTlFRP4RndxeNLYYp2QNH3d4PN4_fLzn1MK5d849_1WCKNO34ZO0IgFGwynvehhw3a19guZZb5Pj4KGBlyC9vzo7DBCtdzmrg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Netmizer
- **收录日期**：2025-05-07
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/NetMizer/NetMizer%E6%97%A5%E5%BF%97%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fterminals%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://mrxn.net/jswz/netmizer-data-echart-terminals-device-sqli.html
- https://www.tutusec.com/1833.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://wiki.shikangsi.com/post/5924/
