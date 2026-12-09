---
title: 亿赛通电子文档安全管理系统 policyajax sql注入
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 亿赛通电子文档安全管理系统
published: '2024-01-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2ku72Ye1Iw9O_8Axfyfs0b3oRBVeBkex7aThz2XChfzpbOnE0k1rlg-jnfxFuk4OuS55EYPbjl90teN3ltdV684q6gx-1buobfSG6BsmhgS16xY2fzCv
references:
- https://www.ddpoc.com/DVB-2024-6058.html
---

# 亿赛通电子文档安全管理系统 policyajax sql注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2ku72Ye1Iw9O_8Axfyfs0b3oRBVeBkex7aThz2XChfzpbOnE0k1rlg-jnfxFuk4OuS55EYPbjl90teN3ltdV684q6gx-1buobfSG6BsmhgS16xY2fzCv) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：亿赛通电子文档安全管理系统
- **收录日期**：2024-01-30
- **PoC 状态**：Not yet public

## 描述

Web程序中对于用户提交的参数未做过滤直接拼接到SQL语句中执行，导致参数中的特殊字符破坏了SQL语句原有逻辑，攻击者可以利用该漏洞执行任意SQL语句，如查询数据、下载数据、写入webshell、执行系统命令以及绕过登录限制等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6058.html
