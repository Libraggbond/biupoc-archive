---
title: XXL-JOB默认accessToken身份绕过RCE漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: xuxueli
product: XXL-JOB
published: '2023-11-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/913cmttRSeh-nXnA64NcgqADMBVAh9QtD2gp_jZ3PjDBUAH5QuC9OQ1fmTYs64mAXjaN4RdHr-mogqHoh7g7cNywI0OzjKPf
references:
- https://www.ddpoc.com/DVB-2023-5401.html
---

# XXL-JOB默认accessToken身份绕过RCE漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/913cmttRSeh-nXnA64NcgqADMBVAh9QtD2gp_jZ3PjDBUAH5QuC9OQ1fmTYs64mAXjaN4RdHr-mogqHoh7g7cNywI0OzjKPf) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：XXL-JOB
- **收录日期**：2023-11-03
- **PoC 状态**：Not yet public

## 描述

XXL-JOB 是一款开源的分布式任务调度平台，用于实现大规模任务的调度和执行。XXL-JOB 默认配置下，用于调度通讯的 accessToken不是随机生成的，而是使用 application.properties 配置文件中的默认值。在实际使用中如果没有修改默认值，攻击者可利用此绕过认证调用executor，执行任意代码，从而获取服务器权限。经分析和研判，该漏洞利用难度低，可导致远程代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5401.html
