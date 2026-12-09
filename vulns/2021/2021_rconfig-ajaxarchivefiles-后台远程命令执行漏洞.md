---
title: rConfig ajaxArchiveFiles 后台远程命令执行漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: rconfig
product: rConfig
published: '2021-12-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YrOx9jcsIH3zFvy6PTb7tAapBzC9Zbh69wgaU7a8HV8NYgMx7JXP4VqX_RmmSZEFX0h_wqIFbFDC14GjAcSWAcNJxa-FW_gE1wIKJ4dLuA65cg
references:
- https://www.ddpoc.com/DVB-2021-3156.html
---

# rConfig ajaxArchiveFiles 后台远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YrOx9jcsIH3zFvy6PTb7tAapBzC9Zbh69wgaU7a8HV8NYgMx7JXP4VqX_RmmSZEFX0h_wqIFbFDC14GjAcSWAcNJxa-FW_gE1wIKJ4dLuA65cg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：rConfig
- **收录日期**：2021-12-21
- **PoC 状态**：Not yet public

## 描述

rConfig ajaxArchiveFiles.php文件中由于对path参数和ext参数进行命令拼接，导致攻击者可以远程命令执行获取服务器权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-3156.html
