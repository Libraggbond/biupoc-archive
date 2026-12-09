---
title: 迈普ISG1000系列网关 /export.php 路径存在未授权访问
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: 迈普ISG1000
published: '2023-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HRAh3IAWBwk90Xzk4llSTD-nOFnlhkceNUA7UuoW2gr8B8Rp5BfrJu3TH9qh_-GHgrO4Of1ygiDRwupdgXtcHWVCgFtI-yf6Wuq_ZwoodlYT-FSGjFi4nKFwPf8
references: []
---

# 迈普ISG1000系列网关 /export.php 路径存在未授权访问

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HRAh3IAWBwk90Xzk4llSTD-nOFnlhkceNUA7UuoW2gr8B8Rp5BfrJu3TH9qh_-GHgrO4Of1ygiDRwupdgXtcHWVCgFtI-yf6Wuq_ZwoodlYT-FSGjFi4nKFwPf8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：迈普ISG1000
- **收录日期**：2023-03-14
- **PoC 状态**：Not yet public

## 描述

迈普ISG1000系列网关/system/maintenance/export.php文件type参数未授权下载配置文件 泄露管理员加密密码和DHCP信息等信息，密码密文格式为：BASE64(3DES(MD5(XXX)，密钥))。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
