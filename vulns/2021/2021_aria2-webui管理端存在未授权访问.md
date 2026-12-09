---
title: Aria2 webui管理端存在未授权访问
cve: ''
severity: 高危
type: 认证绕过/未认证
vendor: ''
product: Aria2
published: '2021-08-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/J3PXlSf7gDdp7GozEMpouwSCHdUH33uGy2nRSix_2CScOSJ5wheoN0dnw_MlGa8i7vySvRHDfhOlckwjQjwtGKhVrTE
references:
- https://www.ddpoc.com/DVB-2021-2705.html
---

# Aria2 webui管理端存在未授权访问

> 数据来源：[BiuPoC](https://poc.biu.life/ti/J3PXlSf7gDdp7GozEMpouwSCHdUH33uGy2nRSix_2CScOSJ5wheoN0dnw_MlGa8i7vySvRHDfhOlckwjQjwtGKhVrTE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：Aria2
- **收录日期**：2021-08-16
- **PoC 状态**：Not yet public

## 描述

Aria2 webui是ARIA2下载工具的web管理端，存在未授权访问。攻击者可利用此漏洞新增下载文件到定时任务目录反弹shell，实现控制主机

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2705.html
