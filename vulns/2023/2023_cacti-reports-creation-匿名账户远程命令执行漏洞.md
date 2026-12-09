---
title: Cacti Reports Creation 匿名账户远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: cacti
product: Cacti
published: '2023-08-30 11:18:08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Ny7i58yE-kNxQ5wW6e9mIl03wH_qDx5IqsINHaJ93juD8Nu1Wz3To6X26uIrrM2TMscypg0hf-1GitWiFGTlorKzo2yQvnJz64hf_jN_hd12ycEXqxw
references:
- https://www.redteam.wang/static/downloads/2023hvvday%20POC%E9%9B%86%E5%90%88.pdf
- https://www.cnblogs.com/dxmao/articles/17674294.html
- https://github.com/Threekiii/Awesome-POC
- https://avd.aliyun.com/detail?id=AVD-2022-46169
- https://www.secrss.com/articles/49767
- https://www.sonarsource.com/blog/cacti-unauthenticated-remote-code-execution
- https://github.com/Cacti/cacti/security/advisories/GHSA-fxrq-fr7h-9rqq
---

# Cacti Reports Creation 匿名账户远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ny7i58yE-kNxQ5wW6e9mIl03wH_qDx5IqsINHaJ93juD8Nu1Wz3To6X26uIrrM2TMscypg0hf-1GitWiFGTlorKzo2yQvnJz64hf_jN_hd12ycEXqxw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：Cacti
- **收录日期**：2023-08-30 11:18:08
- **PoC 状态**：Not yet public

## 描述

Cacti 存在 Reports Creation 匿名账户远程命令执行漏洞，影响版本为：version <= 1.2.24，利用条件为启用匿名访问、且匿名账户具备 ReportsCreation 权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.redteam.wang/static/downloads/2023hvvday%20POC%E9%9B%86%E5%90%88.pdf
- https://www.cnblogs.com/dxmao/articles/17674294.html
- https://github.com/Threekiii/Awesome-POC
- https://avd.aliyun.com/detail?id=AVD-2022-46169
- https://www.secrss.com/articles/49767
- https://www.sonarsource.com/blog/cacti-unauthenticated-remote-code-execution
- https://github.com/Cacti/cacti/security/advisories/GHSA-fxrq-fr7h-9rqq
