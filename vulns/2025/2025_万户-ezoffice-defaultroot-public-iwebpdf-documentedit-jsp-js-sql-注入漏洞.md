---
title: 万户 ezOFFICE /defaultroot/public/iWebPDF/DocumentEdit.jsp;.js SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,AI
vendor: 万户
product: 万户ezOFFICE
published: '2025-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gZtCe0bQMnVUAlD6lO1vEtarhU6KbHu-Ml4XzYSsXzO5lYVZ_6OK48u3iKu8XYpoeDV0QEw_l870F9nDIXn2mqII55p8LcW0XbVaKY25UuIZA9cKa_1FbyeFomJF7Y-aPEuuaP4Ch-Ly
references:
- https://github.com/0day404/HV-2024-POC/blob/main/%E4%B8%87%E6%88%B7%20ezOFFICE%20DocumentEdit.jsp%20SQL%E6%B3%A8%E5%85%A5.md
- https://github.com/J1ezds/Vulnerability-Wiki-page/blob/main/oa/%E4%B8%87%E6%88%B7OA-DocumentEdit.jsp-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_33608000/article/details/136642212
- https://mrxn.net/jswz/defaultroot-ezOFFICE-selectPopTable-sqli.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7%20ezOFFICE%20DocumentHistory.jsp%20SQL%E6%B3%A8%E5%85%A5.md
---

# 万户 ezOFFICE /defaultroot/public/iWebPDF/DocumentEdit.jsp;.js SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gZtCe0bQMnVUAlD6lO1vEtarhU6KbHu-Ml4XzYSsXzO5lYVZ_6OK48u3iKu8XYpoeDV0QEw_l870F9nDIXn2mqII55p8LcW0XbVaKY25UuIZA9cKa_1FbyeFomJF7Y-aPEuuaP4Ch-Ly) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,AI
- **影响产品**：万户ezOFFICE
- **收录日期**：2025-02-08
- **PoC 状态**：Not yet public

## 描述

万户OA ezoffice 是万户网络推出的一款中高端市场的 OA 协同办公软件产品，提供统一的基础管理平台，实现用户数据统一管理、权限分配和身份认证。该漏洞存在于 /defaultroot/public/iWebPDF/DocumentEdit.jsp;.js 接口中，未授权的攻击者可以通过 SQL 注入获取数据库权限，进一步利用可能获取服务器权限，导致敏感信息泄露和系统被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/0day404/HV-2024-POC/blob/main/%E4%B8%87%E6%88%B7%20ezOFFICE%20DocumentEdit.jsp%20SQL%E6%B3%A8%E5%85%A5.md
- https://github.com/J1ezds/Vulnerability-Wiki-page/blob/main/oa/%E4%B8%87%E6%88%B7OA-DocumentEdit.jsp-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_33608000/article/details/136642212
- https://mrxn.net/jswz/defaultroot-ezOFFICE-selectPopTable-sqli.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7%20ezOFFICE%20DocumentHistory.jsp%20SQL%E6%B3%A8%E5%85%A5.md
