---
title: 万户 ezOFFICE /defaultroot/platform/custom/custom_database/dropdownselect/selectCommentField.jsp;.js SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,AI
vendor: 万户
product: 万户ezOFFICE
published: '2025-03-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/93bM597hNLczhSdW6zUncuRYP7N8sHQvM_6gVi20slkxquj_E9ThlfFxOp-Wv0EiDORX4p9JVin-UjfozVZL0IiHlqKRVMYdsEQnZNPz87i3F3pqqmCzK5KF7plAkeJuqYzgLWuWuEwg-iqFLJ9eOCnqFVpkZdKHxODUQXjmuF00FPYj
references:
- https://mrxn.net/jswz/defaultroot-ezOFFICE-selectCommentField-tableId-sqli.html
- https://ddpoc.com/DVB-2025-8941.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7%20ezOFFICE%20selectAmountField.jsp%20SQL%E6%B3%A8%E5%85%A5.md
- https://mrxn.net/jswz/defaultroot-ezOFFICE-selectAmountField-sqli.html
- https://cn-sec.com/archives/3835228.html
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
---

# 万户 ezOFFICE /defaultroot/platform/custom/custom_database/dropdownselect/selectCommentField.jsp;.js SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/93bM597hNLczhSdW6zUncuRYP7N8sHQvM_6gVi20slkxquj_E9ThlfFxOp-Wv0EiDORX4p9JVin-UjfozVZL0IiHlqKRVMYdsEQnZNPz87i3F3pqqmCzK5KF7plAkeJuqYzgLWuWuEwg-iqFLJ9eOCnqFVpkZdKHxODUQXjmuF00FPYj) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,AI
- **影响产品**：万户ezOFFICE
- **收录日期**：2025-03-07
- **PoC 状态**：Not yet public

## 描述

万户OA ezoffice是一款中高端市场的OA协同办公软件产品，提供统一的基础管理平台。该漏洞存在于万户 ezOFFICE 的 /defaultroot/platform/custom/custom_database/dropdownselect/selectCommentField.jsp;.js 文件中，攻击者可以通过SQL注入获取数据库权限，进一步利用可获取服务器权限，可能导致敏感信息泄露和系统被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/defaultroot-ezOFFICE-selectCommentField-tableId-sqli.html
- https://ddpoc.com/DVB-2025-8941.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7%20ezOFFICE%20selectAmountField.jsp%20SQL%E6%B3%A8%E5%85%A5.md
- https://mrxn.net/jswz/defaultroot-ezOFFICE-selectAmountField-sqli.html
- https://cn-sec.com/archives/3835228.html
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
