---
title: vBulletin index.php/ajax/api/reputation/vote SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: vbulletin
product: vBulletin
published: '2013-05-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PLMKacj_e-o7oYBXWwUwp0UkgDhk0sRvWhr3fhKXjmsT43VHChEyI00vigZ8hOR3j2HTfeYcT2C1US5e34nxr20GkCNr97bkAgZUU84IbMBnZdWToQ
references: []
---

# vBulletin index.php/ajax/api/reputation/vote SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PLMKacj_e-o7oYBXWwUwp0UkgDhk0sRvWhr3fhKXjmsT43VHChEyI00vigZ8hOR3j2HTfeYcT2C1US5e34nxr20GkCNr97bkAgZUU84IbMBnZdWToQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：vBulletin
- **收录日期**：2013-05-11
- **PoC 状态**：Not yet public

## 描述

vBulletin是美国Internet Brands和vBulletin Solutions公司共同开发的一款开源的商业Web论坛程序。 vBulletin 5.0.0 Beta 11和5.0.0 Beta 28及之前的版本中的index.php/ajax/api/reputation/vote中存在SQL注入漏洞。远程经过授权的攻击者可通过‘nodeid’参数利用该漏洞执行任意SQL命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
