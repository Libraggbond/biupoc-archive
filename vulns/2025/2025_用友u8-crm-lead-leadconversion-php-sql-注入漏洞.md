---
title: 用友U8 CRM /lead/leadconversion.php SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 用友
product: 用友U8 CRM
published: '2025-12-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IaBAf3YS5Dqvu9tSk2BMxykLEhsFyWcb9tUViKigcFOa8fOXe0lVGJCMRNg-1i5jsVSZy-bgadQrmFTmwIH304o-33C_-b3PddK5rQ
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8+CRM%E7%B3%BB%E7%BB%9Fleadconversion.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_41904294/article/details/144147217
- https://cn-sec.com/archives/3535757.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9FgetDeptName%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://avd.aliyun.com/detail?id=AVD-2024-1751194
- https://cn-sec.com/archives/tag/leadconversion
- https://blog.csdn.net/xc_214/article/details/144052000
---

# 用友U8 CRM /lead/leadconversion.php SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IaBAf3YS5Dqvu9tSk2BMxykLEhsFyWcb9tUViKigcFOa8fOXe0lVGJCMRNg-1i5jsVSZy-bgadQrmFTmwIH304o-33C_-b3PddK5rQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：用友U8 CRM
- **收录日期**：2025-12-05
- **PoC 状态**：Not yet public

## 描述

用友U8 CRM 是一款企业管理软件，广泛应用于企业的客户关系管理中。该漏洞存在于 /lead/leadconversion.php 文件中，攻击者可以通过构造恶意的SQL语句注入到参数中，从而获取数据库中的敏感信息或执行任意SQL命令，可能导致数据泄露、篡改等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8+CRM%E7%B3%BB%E7%BB%9Fleadconversion.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_41904294/article/details/144147217
- https://cn-sec.com/archives/3535757.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9FgetDeptName%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://avd.aliyun.com/detail?id=AVD-2024-1751194
- https://cn-sec.com/archives/tag/leadconversion
- https://blog.csdn.net/xc_214/article/details/144052000
