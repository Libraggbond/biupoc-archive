---
title: WordPres Bricks Builder 前台RCE漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: ''
product: WordPres Bricks Builder
published: '2024-02-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/y8otiN89xYJWYu6PTGpL4H3dO1V8fUQuJphVCARyK1hOirQFCJ5mkRSHLlkNR3CUQcrZ9FywVeM8aQm_BAQ
references:
- https://www.ddpoc.com/DVB-2024-6210.html
---

# WordPres Bricks Builder 前台RCE漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/y8otiN89xYJWYu6PTGpL4H3dO1V8fUQuJphVCARyK1hOirQFCJ5mkRSHLlkNR3CUQcrZ9FywVeM8aQm_BAQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：WordPres Bricks Builder
- **收录日期**：2024-02-23
- **PoC 状态**：Not yet public

## 描述

WordPres 默认配置安装的 Brick Builder 主题在低于<= 1.9.6版本中存在远程代码执行漏洞，是由"prepare_query_vars_from_settings "函数中的一个 eval 函数错误调用导致的，未经身份验证的威胁攻击者可利用该函数执行任意PHP 代码，写入后门文件获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6210.html
