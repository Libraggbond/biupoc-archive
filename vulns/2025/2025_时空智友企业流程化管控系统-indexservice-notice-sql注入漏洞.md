---
title: 时空智友企业流程化管控系统 indexService.notice SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 时空智友
product: 时空智友企业流程化管控系统
published: '2025-03-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qhuwdJeI8sTFnGN_GQTGoeNuLn2U-FhEIlREfYxAR_HfJo549rWvLS-tnBBlUO3IybmQE6D6hD0GxHXxix_TbJffMUVzu2JtisAFN7bSplZcef3BjrzOD_rY-yaUPf10wnbUE8mb
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%97%B6%E7%A9%BA%E6%99%BA%E5%8F%8B/%E6%97%B6%E7%A9%BA%E6%99%BA%E5%8F%8B%E4%BC%81%E4%B8%9A%E6%B5%81%E7%A8%8B%E5%8C%96%E7%AE%A1%E6%8E%A7%E7%B3%BB%E7%BB%9FindexService.notice%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/jd_cx/article/details/148114724
- https://mrxn.net/jswz/yonyou-ksoa-formservice-indexService-notice-id-sqli.html
- https://ddpoc.com/DVB-2025-9116.html
- https://cn-sec.com/archives/4000418.html
- https://wiki.shikangsi.com/post/5794/
---

# 时空智友企业流程化管控系统 indexService.notice SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qhuwdJeI8sTFnGN_GQTGoeNuLn2U-FhEIlREfYxAR_HfJo549rWvLS-tnBBlUO3IybmQE6D6hD0GxHXxix_TbJffMUVzu2JtisAFN7bSplZcef3BjrzOD_rY-yaUPf10wnbUE8mb) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：时空智友企业流程化管控系统
- **收录日期**：2025-03-31
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%97%B6%E7%A9%BA%E6%99%BA%E5%8F%8B/%E6%97%B6%E7%A9%BA%E6%99%BA%E5%8F%8B%E4%BC%81%E4%B8%9A%E6%B5%81%E7%A8%8B%E5%8C%96%E7%AE%A1%E6%8E%A7%E7%B3%BB%E7%BB%9FindexService.notice%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/jd_cx/article/details/148114724
- https://mrxn.net/jswz/yonyou-ksoa-formservice-indexService-notice-id-sqli.html
- https://ddpoc.com/DVB-2025-9116.html
- https://cn-sec.com/archives/4000418.html
- https://wiki.shikangsi.com/post/5794/
