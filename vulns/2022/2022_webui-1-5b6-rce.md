---
title: WebUI 1.5b6 RCE
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: WebUI 1.5b6
published: '2022-01-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hqjuLhU6YjvW0TbQHG-eCBxGQ2nAlgIFz_vMtUzDXDwA1pqjP2u7
references:
- https://www.ddpoc.com/DVB-2022-3216.html
---

# WebUI 1.5b6 RCE

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hqjuLhU6YjvW0TbQHG-eCBxGQ2nAlgIFz_vMtUzDXDwA1pqjP2u7) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：WebUI 1.5b6
- **收录日期**：2022-01-05
- **PoC 状态**：Not yet public

## 描述

WebUI的"main.php"端点包含一个漏洞，使得远程攻击者能够通过“Logon”参数使其执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2022-3216.html
