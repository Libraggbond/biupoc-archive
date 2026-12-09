---
title: rConfig 后台远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: rconfig
product: rConfig
published: '2021-08-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5ZmBgbMbjTCNyJ5dnkbqppFtB9olinoXyVChjZeIgWDSSqj1KiI-TNqQa6ukReFk0m3NxisHnPMtDNrCuy7MH-Q
references:
- https://www.ddpoc.com/DVB-2021-2715.html
---

# rConfig 后台远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5ZmBgbMbjTCNyJ5dnkbqppFtB9olinoXyVChjZeIgWDSSqj1KiI-TNqQa6ukReFk0m3NxisHnPMtDNrCuy7MH-Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：rConfig
- **收录日期**：2021-08-19
- **PoC 状态**：Not yet public

## 描述

rConfig ajaxEditTemplate.php文件中由于对fileName参数进行命令拼接，导致攻击者可以远程命令执行获取服务器权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2715.html
