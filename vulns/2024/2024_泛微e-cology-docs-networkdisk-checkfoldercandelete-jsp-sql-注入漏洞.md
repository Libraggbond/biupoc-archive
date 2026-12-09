---
title: 泛微e-cology /docs/networkdisk/checkFolderCanDelete.jsp SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,两高一弱
vendor: 泛微
product: 泛微e-cology
published: '2024-12-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QD3gADOD1P0YR9NUi0xql0ZJe6afmxzVbcO3rGebF1zpZAC022cLdwCAc1uHz9m5zgc7whFiwsWtJpYa-XASASXkUl932ur7tPsK1LAnjlrWmGhSkFz2362Q96lw-ev17ht4_Rs
references:
- https://disk.scan.cm/All_wiki/Some-PoC-oR-ExP-master/%E6%B3%9B%E5%BE%AEOA/%E6%9F%A5%E8%AF%A2%E6%B8%85%E5%8D%95.txt?hash=6b2qz0V8
- https://github.com/DSO-Lab/pocscan
- https://bdziyi.com/6175/
---

# 泛微e-cology /docs/networkdisk/checkFolderCanDelete.jsp SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QD3gADOD1P0YR9NUi0xql0ZJe6afmxzVbcO3rGebF1zpZAC022cLdwCAc1uHz9m5zgc7whFiwsWtJpYa-XASASXkUl932ur7tPsK1LAnjlrWmGhSkFz2362Q96lw-ev17ht4_Rs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,两高一弱
- **影响产品**：泛微e-cology
- **收录日期**：2024-12-27
- **PoC 状态**：Not yet public

## 描述

泛微e-cology OA系统存在SQL注入漏洞，攻击者可以通过构造恶意的SQL语句，未经授权地访问数据库中的敏感信息，甚至可能对数据库进行修改或删除操作，导致数据泄露和系统完整性受损。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://disk.scan.cm/All_wiki/Some-PoC-oR-ExP-master/%E6%B3%9B%E5%BE%AEOA/%E6%9F%A5%E8%AF%A2%E6%B8%85%E5%8D%95.txt?hash=6b2qz0V8
- https://github.com/DSO-Lab/pocscan
- https://bdziyi.com/6175/
